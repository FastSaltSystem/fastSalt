module PumpPower

using Unitful, JSON3, TOML, SHA, Printf

export readstudy, solve, compare, cases, shown, val, mw, kw, kpa, metres, pct

const cases = ("Half", "Nominal", "Double")
const root = normpath(joinpath(@__DIR__, "../../../../.."))

"""Read the adopted balance or the original tee baseline for the passage study."""
function readstudy(; tee=false)
    doc = TOML.parsefile(joinpath(root, "heat-transport/coolant-circuit/parameters.toml"))
    src = doc["sources"][tee ? "tee_reference" : "gallery_results"]
    raw = read(joinpath(root, src["path"]))
    bytes2hex(sha256(raw)) == src["sha256"] || error("Pressure file differs from the shared design record")
    ref = JSON3.read(raw)
    ref.revision == (tee ? "D-091" : "D-103") || error("Review new pressure model before using this trial")
    normal = doc["cases"]["normal"]
    function param(k, unit)
        normal[k]["unit"] == unit || error("Unexpected units for $k")
        normal[k]["value"]
    end
    gallery = doc["gallery"]
    circuits = sort(collect(gallery["circuits"]), by=first)
    @assert [v["pair"] for (_,v) in circuits] == ["A","B","C"]
    @assert all(length(v["units"]) == 2 for (_,v) in circuits)
    (; ref, circuits, hash=src["sha256"], mass=param("total_mass_flow","kg/s")*u"kg/s",
       cold=param("cold_density","kg/m3")*u"kg/m^3", hot=ref.hot_density_kg_m3*u"kg/m^3",
       g=gallery["gravity_m_s2"]*u"m/s^2", dz=(ref.elevations_m.CoolingZ-ref.elevations_m.HeatingZ)*u"m",
       pump=param("pump_efficiency","1"), motor=param("motor_efficiency","1"))
end

"""Fixed flow. Import loss terms only, then calculate loop duty and drive input."""
function solve(s, case="Nominal"; pump=s.pump, motor=s.motor)
    case in cases || throw(ArgumentError("Unknown loss case"))
    all(η -> 0 < η <= 1, (pump,motor)) || throw(DomainError((pump,motor), "Efficiency must be in (0,1]"))
    c = s.ref.cases[case]
    Q = uconvert(u"m^3/s", s.mass / length(s.circuits) / s.cold)
    buoyancy = uconvert(u"kPa", s.g * (s.cold - s.hot) * s.dz)
    generator = (c.cold_sg_kPa + c.hot_sg_kPa)*u"kPa"
    core = c.core_kPa*u"kPa"
    nozzles = c.nozzles_kPa*u"kPa"
    rows = map(s.circuits) do (id, circuit)
        pair = circuit["pair"]
        losses = c.circuits[pair].losses_kPa
        piping = (losses.SuctionLoss + losses.ReturnLoss + losses.HotLoss)*u"kPa"
        rise = generator + core + nozzles + piping - buoyancy
        head = uconvert(u"m", rise / (s.cold * s.g))
        hydraulic = uconvert(u"kW", Q * rise)
        shaft = hydraulic / pump
        electric = shaft / motor
        (; tag="P-"*id, pair, piping, rise, head, hydraulic, shaft, electric)
    end
    avg(f) = sum(f, rows) / length(rows)
    total(f) = uconvert(u"MW", sum(f, rows))
    (; case, pump, motor, Q, buoyancy, generator, core, nozzles, rows,
       piping=avg(r->r.piping), rise=avg(r->r.rise), head=avg(r->r.head),
       hydraulic=total(r->r.hydraulic), shaft=total(r->r.shaft), electric=total(r->r.electric))
end

"""Compare outputs only after the balance has been solved."""
function compare(s)
    errors = Float64[]
    function check(a,b)
        discrepancy = abs(ustrip(uconvert(Unitful.NoUnits, (a-b)/b)))
        push!(errors, discrepancy)
        discrepancy < 1e-9 || error("Reference mismatch for $a against $b")
    end
    for case in cases
        r = solve(s, case)
        ref = s.ref.cases[case]
        check(r.Q, s.ref.flow_m3_s*u"m^3/s")
        check(r.buoyancy, s.ref.buoyancy_kPa*u"kPa")
        check(r.electric, ref.total_electrical_MW*u"MW")
        for (p,(_,c)) in zip(r.rows,s.circuits)
            t = ref.circuits[p.pair]
            check(p.rise, t.rise_kPa*u"kPa")
            check(p.head, t.head_m*u"m")
            check(p.shaft, t.shaft_kW*u"kW")
            check(p.electric, t.electrical_kW*u"kW")
            case == "Nominal" && s.ref.revision == "D-103" && check(p.rise,c["pump_rise_Pa"]*u"Pa")
        end
    end
    (; count=length(errors), worst=maximum(errors))
end

val(q,u) = ustrip(u, q)
shown(q,u,digits=2) = Printf.format(Printf.Format("%.$(digits)f"), val(q,u))
mw(q) = shown(q,u"MW")*" MW"
kw(q) = shown(q,u"kW",1)*" kW"
kpa(q) = shown(q,u"kPa",1)*" kPa"
metres(q) = shown(q,u"m",1)*" m"
pct(x) = string(round(Int,100x),"%")
end
