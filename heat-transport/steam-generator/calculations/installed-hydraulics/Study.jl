module Installed
using Unitful, TOML, JSON3
const root = normpath(joinpath(@__DIR__, "../../../.."))
include(joinpath(root, "heat-transport/coolant-pump/calculations/modular-pump/julia-trial/PumpPower.jl"))
function record(name)
    folder = name == "coolant-system" ? "coolant-circuit" : name
    path = folder in ("coolant-circuit", "coolant-storage", "steam-generator") ?
        joinpath(root, "heat-transport", folder, "parameters.toml") :
        joinpath(root, "design/engineering", name * ".toml")
    TOML.parsefile(path)
end
mm(v) = v/1000 * u"m"
area(d) = π*d^2/4
si(q) = ustrip(upreferred(q))
kpa(q) = ustrip(u"kPa", q)

# Average length inside a barrel of radius R, over a radial port of radius r.
# Integrate strips of the circular port at x = r sin(θ).
function intrusion(r, R; n=256)
    @assert 0u"m" < r <= R
    θ = ((1:n) .- 0.5) .* (π/(2*n))
    2/n * sum(cos(t)^2 * sqrt(R^2-(r*sin(t))^2) for t in θ)
end

function section(r, width, lift, n, span)
    @assert width >= 2r
    a = π*r^2/2 + width*lift
    # Include the two narrow shoulders at the lower shell transition.
    perimeter = π*r + width + 2lift + (width-2r)
    (; n, area_m2=si(a), dh_m=si(4a/perimeter), path_m=si(span/(6n)))
end

function geometry(sg, sys, profile)
    @assert sg["revision"] == "D-096"
    b,f,s,c,h,g,ref = (sg[k] for k in ("bundle","cover","salt","crossover","header","gallery","reference"))
    modules = b["modules"]
    bridges = modules*c["per_module"]
    rows = b["salt_rows_per_side"]
    bay = 2mm(sg["tube"]["pitch_mm"])*(rows+1)*b["sections_per_module"]
    span = bay*modules
    ro = mm(s["shell_od_mm"])/2
    ru, rl = ro-mm(s["upper_wall_mm"]), ro-mm(s["lower_wall_mm"])
    lift = mm(f["neck_mm"]+f["rim_mm"]+f["thickness_mm"])
    # Both rims use opening() from build_sg_removable.py, including the
    # 4 mm plan corner radii. The lower shell itself has the smaller bore.
    opening = 2ru*bay - (4-π)*mm(4)^2
    throats = 4modules*opening*lift
    shells = π*span*(ru^2+rl^2)
    cross = mm(c["bore_mm"])
    rc, straight = mm(c["bend_radius_mm"]), mm(c["straight_mm"])
    spacing = 2mm(s["upper_axis_mm"])
    crown = spacing-2rc+π*rc
    @assert spacing > 2rc > cross
    axis = mm(s["upper_sheet_z_mm"])+lift+ro+straight+rc
    top = axis + (g["bank_z_m"]-g["grade_z_m"])*u"m"
    cross_path = crown + 2*(ro+straight-ru)
    cross_wet = crown + 2*(ro+straight-intrusion(cross/2,ru))

    drop, re = mm(h["drop_id_mm"]), mm(h["elbow_radius_mm"])
    bores = mm.([sys["gallery"]["branch_bore_mm"]; h["reduced_bores_mm"]])
    per = h["drops_per_size"]
    @assert per*length(bores) == modules
    reach = mm(h["axis_x_mm"]-s["lower_sheet_x_mm"])
    rise = mm(h["axis_z_mm"]-s["lower_axis_z_mm"])
    @assert reach-lift-re >= ro && re > drop/2 && rise-re > maximum(bores)/2
    bent = reach-lift+rise+(π/2-2)*re
    paths = [bent-rl-d/2 for d in bores]
    wet = [bent-intrusion(drop/2,rl)-intrusion(drop/2,d/2) for d in bores]
    # A uniform flow split makes the mean wall-to-wall length exact for friction.
    meanpath = sum(paths)/length(paths)
    pitch, reducer = mm(b["module_pitch_mm"]), mm(h["reducer_mm"])
    stations = [(i-modules/2)*pitch for i in per:per:modules-per]
    half = mm(h["length_mm"])/2
    lengths = diff([-half; stations; half])
    headers = sum(area.(bores).*lengths)
    for (a,d) in zip(bores,bores[2:end])
        headers += reducer*(π*(a^2+a*d+d^2)/12-(area(a)+area(d))/2)
    end
    legs = 2modules*b["sections_per_module"]*rows*b["salt_per_row"]
    parts = (; tubes=legs*profile.leg_m3, shells=si(shells), covers=si(throats),
             crossovers=si(bridges*area(cross)*cross_wet), headers=si(2headers),
             drops=si(2per*area(drop)*sum(wet)))
    @assert si(axis) ≈ profile.axis_m && si(bay) ≈ profile.module_m
    @assert parts.covers ≈ profile.covers_m3
    @assert parts.crossovers ≈ profile.bridges_m3 && parts.drops ≈ profile.drops_m3
    @assert si.(wet .* area(drop)) ≈ profile.drop_volumes_m3
    # The historic pump model ran to the header axis and used sharp tees.
    base = (; cross_m=si(spacing+2*(ref["tee_axis_z_m"]*u"m"-mm(s["upper_sheet_z_mm"])-ru)),
            drop_m=si(reach+rise-rl), lower=section(rl,2rl,0u"m",modules,span),
            upper=section(ru,2ru,0u"m",bridges,span))
    installed = (; cross_m=si(cross_path), drop_m=si(meanpath),
                 lower=section(rl,2ru,lift,modules,span), upper=section(ru,2ru,lift,bridges,span))
    (; parts, installed, base, top_m=si(top), lift_m=si(lift), bores_m=si.(bores),
       drop_paths_m=si.(paths), drop_wet_m=si.(wet), cross_wet_m=si(cross_wet),
       cross_bore_m=si(cross), drop_bore_m=si(drop), bridges, modules,
       cross_k=ref["crossover_k"], drop_k=ref["drop_k"])
end

function density(sys,T)
    h = sys["hydraulics"]
    (h["density_intercept"]-h["density_slope"]*ustrip(u"K",T))*u"kg/m^3"
end

function inventory(s, sys, store, geom)
    old = JSON3.read(read(joinpath(root,"heat-transport/coolant-storage/calculations/coolant-inventory-results.json")))
    a = old.hurmet_checks
    p = geom.parts
    @assert p.tubes ≈ a.TubeBank && p.shells ≈ a.Chambers && p.headers ≈ old.inputs.HeaderPair.value
    n = sum(length(v["units"]) for (_,v) in s.circuits)
    @assert n == a.Generators && geom.bridges == a.CrossCount
    bank = sum(values(p))*u"m^3"
    total = (a.ReactorVolume+a.PipeVolume+a.PumpVolume+old.inputs.ServiceVolume.value)*u"m^3" + n*bank
    @assert total ≈ a.LoopVolume*u"m^3" + n*(bank-a.SGVolumeEach*u"m^3")
    tank, cap = store["equipment"]["TK-401"], store["capacity_screen"]
    id = (tank["bare_diameter_m"]-2cap["radial_wall_allowance_m"])*u"m"
    clear = (tank["bare_height_m"]-cap["total_end_height_allowance_m"])*u"m"
    working = area(id)*clear*(1-cap["freeboard_fraction"]-cap["heel_fraction"])
    allowance = 1+cap["inventory_uncertainty_fraction"]
    normal = (a.HotGroup*s.hot+a.ColdGroup*s.cold)*u"m^3" +
             (a.ChannelVolume*u"m^3"+n*bank)*(s.hot+s.cold)/2
    function charge(T)
        rho = density(sys,T*u"K")
        mass = total*rho
        hot = mass/s.hot
        target = hot*allowance
        (; fill_K=T, charge_kg=si(mass), expansion_m3=si((mass-normal)/rho),
           hot_m3=si(hot), target_m3=si(target), margin_m3=si(working-target),
           available_percent=100*(si(working/hot)-1))
    end
    nominal = charge(store["temperatures"]["fill_and_storage_K"])
    (; bank_m3=si(bank), generators_m3=si(n*bank), loop_m3=si(total),
       working_m3=si(working), normal_kg=si(normal), nominal,
       reference=(;bank_m3=a.SGVolumeEach, generators_m3=a.SGVolume, loop_m3=a.LoopVolume,
         charge_kg=a.ChargeMass, expansion_m3=a.NormalExpansionVolume, hot_m3=a.FullDrainHot,
         target_m3=a.RequiredWorking, margin_m3=a.WorkingSurplus,
         crossovers_m3=a.Crossovers, drops_m3=a.DropBank),
       temperatures=[charge(row.fill_temperature_K) for row in old.fill_temperature_sensitivity])
end

function hydraulic(s, sys, sg, geom, profile)
    normal, th = sys["cases"]["normal"], sg["thermal"]
    hot, cold = (normal[k*"_temperature"]["value"]*u"K" for k in ("hot","cold"))
    cross = profile.cross_K*u"K"
    @assert density(sys,hot) ≈ s.hot && density(sys,cold) ≈ s.cold
    @assert cold < cross < hot && 0 < profile.cold_fraction < 1
    m = s.mass/sum(length(v["units"]) for (_,v) in s.circuits)
    function loss(flow,T,d,L,K,A=area(d))
        flux = flow/A
        μ = th["viscosity_factor_Pa_s"]*u"Pa*s"*exp(th["viscosity_exponent_K"]*u"K"/T)
        Re = si(flux*d/μ)
        f = Re < 2300 ? 64/Re : (0.79log(Re)-1.64)^-2
        uconvert(u"kPa", (K+f*L/d)*flux^2/(2density(sys,T)))
    end
    chamber(q,T) = loss(m/(2q.n),T,q.dh_m*u"m",q.path_m*u"m",1,q.area_m2*u"m^2")
    function losses(path, scale)
        bridge = loss(m/geom.bridges,cross,geom.cross_bore_m*u"m",path.cross_m*u"m",geom.cross_k*scale)
        drop(t) = loss(m/geom.modules,t,geom.drop_bore_m*u"m",path.drop_m*u"m",geom.drop_k*scale)
        chambers(t) = chamber(path.upper,cross)+chamber(path.lower,t)
        leg(t) = bridge/2+drop(t)+chambers(t)
        (; bridge, drops=drop(hot)+drop(cold), chambers=chambers(hot)+chambers(cold),
           hot=leg(hot), cold=leg(cold))
    end
    base = PumpPower.solve(s)
    prev = losses(geom.base,1)
    ref = s.ref.cases.Nominal
    # Raise the fixed gas reference. Use the normalized cold-leg thermal
    # integral from coolant_pressure_profile.py. Static shifts cancel in a loop.
    dz = (geom.top_m-s.ref.elevations_m.TopZ)*u"m"
    static = uconvert(u"kPa", s.g*dz*(s.cold-(s.cold-s.hot)*profile.cold_fraction))
    function case(path, scale=1; shift=static)
        x = losses(path,scale)
        dc, dh = x.cold-prev.cold, x.hot-prev.hot
        rows = map(base.rows) do r
            rise = r.rise + dc + dh
            shaft = uconvert(u"kW",rise*base.Q/s.pump)
            old = ref.circuits[r.pair].pressures_bar_g
            pressures = Dict(String(k)=>v+kpa(shift+(String(k) in ("Suction","SGOut") ? -dc : dh))/100
                             for (k,v) in pairs(old))
            check = (pressures["Discharge"]-pressures["Suction"])*u"bar" +
                    s.cold*s.g*(s.ref.elevations_m.DischargeZ-s.ref.elevations_m.SuctionZ)*u"m"
            @assert check ≈ rise
            (; pair=r.pair, rise_kPa=kpa(rise), head_m=si(rise/(s.cold*s.g)),
               shaft_kW=ustrip(shaft), electric_kW=ustrip(shaft/s.motor), pressures_bar_g=pressures)
        end
        (; crossover_kPa=kpa(x.bridge), drops_kPa=kpa(x.drops), chambers_kPa=kpa(x.chambers),
           cold_kPa=ref.cold_sg_kPa+kpa(dc), hot_kPa=ref.hot_sg_kPa+kpa(dh),
           generator_kPa=kpa(base.generator+dc+dh), rise_kPa=kpa(base.rise+dc+dh),
           head_m=si((base.rise+dc+dh)/(s.cold*s.g)), electric_MW=sum(r.electric_kW for r in rows)/1000,
           rows)
    end
    original = case(geom.base; shift=zero(static))
    current = case(geom.installed)
    small = merge(geom.installed,(;lower=geom.base.lower, upper=geom.base.upper))
    (; original, current, half_k=case(geom.installed,0.5), double_k=case(geom.installed,2),
       restricted=case(small), static_kPa=kpa(static), gas_kPa_g=s.ref.top_pressure_kPa_g,
       flow_kg_s=si(s.mass), cross_K=si(cross))
end

function evaluate()
    s = PumpPower.readstudy(; tee=true)
    @assert PumpPower.compare(s).count == 45
    sys, sg, store = record.(("coolant-system","steam-generator","coolant-storage"))
    profile = JSON3.read(read(joinpath(@__DIR__,"outputs/profile.json")))
    g = geometry(sg,sys,profile)
    (; geometry=g, inventory=inventory(s,sys,store,g), hydraulic=hydraulic(s,sys,sg,g,profile))
end
end
