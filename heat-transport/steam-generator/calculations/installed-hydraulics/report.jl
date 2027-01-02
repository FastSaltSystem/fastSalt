using Printf, JSON3
cd(@__DIR__)
include("test.jl")
x = JSON3.read(read("outputs/results.json"))
v, h, g = x.inventory, x.hydraulic, x.geometry
p, old, fillcase = g.parts, v.reference, v.nominal
ref, now = h.original, h.current
a, b, coast = x.circulation.reference, x.circulation.installed, x.coastdown
fmt(v,n=3) = @sprintf("%.*f",n,v)
row(items...) = "| "*join(items," | ")*" |"
rows(f,list) = join(map(f,list),"\n")
comparison(list) = rows(list) do (label,before,after,n)
    row(label,fmt(before,n),fmt(after,n),fmt(after-before,n))
end
storage = Installed.record("coolant-storage")
tank = storage["equipment"]["TK-401"]
cap = storage["capacity_screen"]
fields = Dict(
    "diameter"=>string(tank["bare_diameter_m"]), "height"=>string(tank["bare_height_m"]),
    "freeboard"=>fmt(100*cap["freeboard_fraction"],0), "heel"=>fmt(100*cap["heel_fraction"],0),
    "reserve"=>fmt(100*cap["inventory_uncertainty_fraction"],0),
    "volume"=>comparison([
        ("Tubes through both sheets",p.tubes,p.tubes,3),
        ("Stepped headers",p.headers,p.headers,3),
        ("Half-round chambers",p.shells,p.shells,3),
        ("Cover openings",0,p.covers,3),
        ("Upper crossovers",old.crossovers_m3,p.crossovers,3),
        ("Lower connections",old.drops_m3,p.drops,3),
        ("**One generator**",old.bank_m3,v.bank_m3,3)]),
    "tank"=>comparison([
        ("Six generators",old.generators_m3,v.generators_m3,2),
        ("Entire circuit at fill",old.loop_m3,v.loop_m3,2),
        ("Normal expansion to tank",old.expansion_m3,fillcase.expansion_m3,2),
        ("Full hot drain",old.hot_m3,fillcase.hot_m3,2),
        ("With inventory allowance",old.target_m3,fillcase.target_m3,2),
        ("**Working margin**",old.margin_m3,fillcase.margin_m3,2)]),
    "loss"=>comparison([
        ("Upper crossover (kPa)",ref.crossover_kPa,now.crossover_kPa,3),
        ("Both lower connections (kPa)",ref.drops_kPa,now.drops_kPa,3),
        ("All four chambers (kPa)",ref.chambers_kPa,now.chambers_kPa,3),
        ("Generator path (kPa)",ref.generator_kPa,now.generator_kPa,3),
        ("Mean pump rise (kPa)",ref.rise_kPa,now.rise_kPa,2),
        ("Mean head (m)",ref.head_m,now.head_m,2),
        ("Three drives (MW)",ref.electric_MW,now.electric_MW,3)]),
    "natural"=>comparison([
        ("Salt (kg/s)",a.salt,b.salt,2),("Air (kg/s)",a.air,b.air,3),
        ("Heat to air (MW)",a.heat,b.heat,3),
        ("Time to half flow (s)",coast.reference_s,coast.installed_s,3)]),
    "temperatures"=>rows(r->row(fmt(r.fill_K,2),fmt(r.charge_kg/1000,1),fmt(r.hot_m3,2),fmt(r.margin_m3,2)),v.temperatures),
    "pump"=>rows(r->row(r.pair,fmt(r.rise_kPa,2),fmt(r.head_m,2),fmt(r.shaft_kW,1),fmt(r.electric_kW,1)),now.rows),
    "stations"=>rows(k->row(k,[fmt(r.pressures_bar_g[k]) for r in now.rows]...),
        ["SGOut","Suction","Discharge","ReactorIn","Bottom","ReactorOut","SGIn"]),
    "sensitivity"=>rows([(0.5,h.half_k),(1,now),(2,h.double_k)]) do (f,r)
        row(f*g.cross_k,f*g.drop_k,fmt(r.generator_kPa,2),fmt(r.rise_kPa,2),fmt(r.electric_MW))
    end,
    "path"=>rows(i->row(fmt(g.bores_m[i]),fmt(g.drop_paths_m[i]),fmt(g.drop_wet_m[i])),eachindex(g.bores_m)),
    "margin"=>fmt(fillcase.margin_m3,2), "allow"=>fmt(fillcase.available_percent,2),
    "working"=>fmt(v.working_m3,2), "top"=>fmt(g.top_m), "static"=>fmt(h.static_kPa),
    "cross"=>fmt(g.installed.cross_m), "wet"=>fmt(g.cross_wet_m), "lower"=>fmt(g.installed.drop_m),
    "power"=>fmt(now.electric_MW), "restricted"=>fmt(h.restricted.electric_MW),
    "upperarea"=>fmt(g.installed.upper.area_m2,5), "lowerarea"=>fmt(g.installed.lower.area_m2,5),
    "charge"=>fmt(fillcase.charge_kg/1000,1), "massflux"=>fmt(h.flow_kg_s,0),
    "increment"=>fmt((fillcase.charge_kg-old.charge_kg)/6000,2))
md = replace(read("report.qmd",String),r"@@[a-z]+@@"=>m->fields[m[3:end-2]])
@assert !occursin("@@",md)
write("outputs/index.qmd",md)
quarto = get(ENV,"QUARTO",something(Sys.which("quarto"),joinpath(@__DIR__,"../../../../local/quarto-1.11.10/bin/quarto")))
run(Cmd([quarto,"render","outputs/index.qmd","--to","html"]))
