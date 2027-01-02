# Run Julia once, then let Quarto typeset the evaluated Markdown.
using Unitful, Printf
include("PumpPower.jl")
using .PumpPower
cd(@__DIR__)
mkpath("outputs")
study = readstudy()
checks = compare(study)
n = solve(study)
variants = [solve(study,c) for c in cases]
bar(x) = @sprintf("%.5f%%", 100x)
power(x) = shown(x,u"MW",3)
flow = shown(n.Q,u"m^3/s")
terms = [("Hydraulic power", n.hydraulic, "water"),
         ("Pump losses", n.shaft-n.hydraulic, "pump"),
         ("Motor losses", n.electric-n.shaft, "motor")]
stripbar = join(["""<span class="$cls" style="width:$(bar(p/n.electric))"></span>""" for (_,p,cls) in terms])
legend = join(["""<div><i class="$cls"></i>$label <strong>$(kw(p))</strong></div>""" for (label,p,cls) in terms])
detail = join(["| $(p.tag) · $(p.pair) | $(shown(p.rise,u"kPa")) | $(shown(p.head,u"m")) | $(shown(p.hydraulic,u"kW",1)) | $(shown(p.shaft,u"kW",1)) | $(shown(p.electric,u"kW",1)) |" for p in n.rows],"\n")
scenario = join(["""<div class="scenario"><b>$(r.case)</b><div class="track"><div style="width:$(bar(r.electric/variants[end].electric))"></div></div><strong>$(mw(r.electric))</strong></div>""" for r in variants])
losses = [("Generator path",n.generator),("Core",n.core),("Nozzles",n.nozzles),("Piping and branches",n.piping),("Buoyancy credit",-n.buoyancy)]
budget = join(["""<div><span>$label</span><b>$(shown(v,u"kPa")) kPa</b></div>""" for (label,v) in losses])
fields = Dict(
 "stripbar"=>stripbar, "legend"=>legend, "detail"=>detail, "scenario"=>scenario, "budget"=>budget,
 "power"=>mw(n.electric), "shaft"=>mw(n.shaft), "hydraulic"=>mw(n.hydraulic),
 "eff"=>@sprintf("%.1f%%",100n.pump*n.motor), "pump"=>pct(n.pump),"motor"=>pct(n.motor),
 "rise"=>shown(n.rise,u"kPa"),"head"=>metres(n.head), "flow"=>flow,
 "mass"=>@sprintf("%.0f",ustrip(u"kg/s",study.mass)), "rho"=>shown(study.cold,u"kg/m^3",3),
 "gain"=>kw(n.electric-solve(study;pump=.85).electric),
 "total"=>power(n.electric),"count"=>string(checks.count), "worst"=>@sprintf("%.2g",checks.worst),
 "julia"=>string(VERSION),"unitful"=>string(pkgversion(Unitful)), "revision"=>string(study.ref.revision))
md = replace(read("report.qmd",String), r"@@[a-z]+@@" => m -> fields[m[3:end-2]])
write("outputs/pump-power.qmd",md)
quarto = get(ENV,"QUARTO",something(Sys.which("quarto"), joinpath(@__DIR__,"../../../../../local/quarto-1.11.10/bin/quarto")))
run(`$quarto render outputs/pump-power.qmd --to html`)
println("Report saved in ", abspath("outputs/pump-power.html"))
