### A Pluto.jl notebook ###
# v1.0.4

using Markdown
using InteractiveUtils

# ╔═╡ c338c6a0-92be-440f-b0fd-9ba8d01a2b2f
begin
    import Pkg
    Pkg.activate(@__DIR__; io=devnull)
    using PlutoUI, Unitful, HypertextLiteral
    include(joinpath(@__DIR__, "PumpPower.jl"))
    using .PumpPower
end;

# ╔═╡ 481caefb-216a-4f68-9451-61618bd9d2ad
begin
    study = readstudy()
    reference = solve(study)
    verification = compare(study)
end;

# ╔═╡ 8768dbad-f78f-43f3-832a-f8ba14e012e6
@htl("""
<div class="powertrial">
<style>
.powertrial{font:16px/1.5 -apple-system,BlinkMacSystemFont,sans-serif; color:var(--pluto-output-color);font-variant-numeric:tabular-nums}
.powertrial .label{font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#148e88}
.powertrial .hero{font-size:clamp(29px,5vw,39px);font-weight:750;letter-spacing:-.04em;line-height:1.2;margin:8px 0 9px}
.powertrial .control{display:flex;gap:12px;align-items:center;flex-wrap:wrap;border-bottom:1px solid #8795a442;padding:9px 0}
.powertrial .control b{min-width:165px}
.powertrial input{accent-color:#10847b}
.powertrial .entries{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:3px 16px}
.powertrial .power{font-size:36px;letter-spacing:-.035em;font-weight:720}
.powertrial .legend{display:flex;gap:10px 22px;flex-wrap:wrap;margin:12px 0;font-size:15px}
.powertrial .sm{font-size:14px;opacity:.83}
.powertrial table{width:100%;font-size:15px}
.powertrial td,.powertrial th{text-align:right;padding:6px 4px;border-bottom:1px solid #8299a955}
.powertrial td:first-child,.powertrial th:first-child{text-align:left}
</style>
<div class="label">Fast Salt System · D-103 &nbsp; / &nbsp; Pluto</div>
<div class="hero">Coolant pump power</div>
Three pumps supply six steam generators. Change one assumption at a time and watch the electrical demand below. Each pump delivers <b>$(shown(reference.Q,u"m^3/s")) m³/s</b> in every case.
</div>""")

# ╔═╡ 7dfbb298-f068-40e3-a249-2435f6d73a71
@htl("""<div class="powertrial">
<div class="control"><b>Local losses</b> $(@bind loss Select(["Nominal" => "Nominal", "Half" => "Half", "Double" => "Double"])) <span class="sm">Crossover and lower elbow coefficients</span></div>
<div class="control"><b>Pump efficiency</b> $(@bind pump_pct Slider(60:95,default=round(Int,100 * study.pump),show_value=true)) %</div>
<div class="control"><b>Motor efficiency</b> $(@bind motor_pct Slider(85:100,default=round(Int,100 * study.motor),show_value=true)) %</div>
<div class="sm" style="margin-top:8px">Reference settings &nbsp; Nominal · $(pct(study.pump)) pump · $(pct(study.motor)) motor</div>
</div>""")

# ╔═╡ d6753b96-6ad4-44f9-89be-15f065b4b351
trial = solve(study, loss; pump=pump_pct/100, motor=motor_pct/100);

# ╔═╡ 128289d4-2d01-4b28-be5b-f2852a6579ce
let r=trial
    delta = r.electric-reference.electric
    note = abs(val(delta,u"kW")) < .05 ? "Matches nominal input" :
           kw(abs(delta)) * (delta > zero(delta) ? " above" : " below") * " nominal"
    parts = [("Hydraulic power", r.hydraulic,"#127e79"),("Pump losses",r.shaft-r.hydraulic,"#d39231"),("Motor losses",r.electric-r.shaft,"#667c9f")]
    @htl("""<div class="powertrial">
    <div class="label">Electrical input · three motors</div>
    <div class="entries"><span class="power">$(mw(r.electric))</span><b>$(note)</b></div>
    <div style="display:flex;height:23px;margin:7px 0 10px">
    $([@htl("<div style=\"width:$(100 * p/r.electric)%;background:$(color)\"></div>") for (_,p,color) in parts])
    </div>
    <div class="legend">$([@htl("<div><span style=\"color:$(color)\">■</span> $(label)<br><b>$(kw(p))</b></div>") for (label,p,color) in parts])</div>
    <div class="sm">Total shaft power <b>$(mw(r.shaft))</b> &nbsp; · &nbsp; Mean rise <b>$(kpa(r.rise))</b> &nbsp; · &nbsp; Mean head <b>$(metres(r.head))</b></div>
    </div>""")
end

# ╔═╡ 53f9b70a-086c-461b-bf0e-19e203d1580f
let r=trial
    @htl("""<div class="powertrial">
    <div class="label">Individual pump duties</div>
    <table><thead><tr><th>Pump</th><th>Rise</th><th>Head</th><th>Shaft</th><th>Electrical</th></tr></thead>
    <tbody>$([@htl("<tr><td>$(p.tag)</td><td>$(kpa(p.rise))</td><td>$(shown(p.head,u"m")) m</td><td>$(kw(p.shaft))</td><td>$(kw(p.electric))</td></tr>") for p in r.rows])</tbody></table>
    </div>""")
end

# ╔═╡ 6ba0c54e-98d3-4179-a8e3-762a04c169c9
md"""
### What changes the result?

Try changing pump efficiency from **80% to 85%** at nominal losses. The pressure rise stays fixed. The pump needs less shaft power to deliver the same hydraulic power.

``P_\mathrm{electric} = \frac{\sum_i Q_i\,\Delta p_i}{\eta_\mathrm{pump}\,\eta_\mathrm{motor}}``

The pressure balance adds the generator, core, nozzle and piping losses along one path and subtracts the buoyancy credit. Two parallel generators share each pump's flow. Changing the loss case selects a stored set of losses at that flow. A new flow or geometry would require new loss calculations.

**Reference check** · All $(verification.count) comparisons passed for the adopted D-103 cases at the recorded efficiencies. This checks the calculation against the project records. The upstream loss estimates are shared.
"""

# ╔═╡ Cell order:
# ╟─c338c6a0-92be-440f-b0fd-9ba8d01a2b2f
# ╟─481caefb-216a-4f68-9451-61618bd9d2ad
# ╟─8768dbad-f78f-43f3-832a-f8ba14e012e6
# ╟─7dfbb298-f068-40e3-a249-2435f6d73a71
# ╟─d6753b96-6ad4-44f9-89be-15f065b4b351
# ╟─128289d4-2d01-4b28-be5b-f2852a6579ce
# ╟─53f9b70a-086c-461b-bf0e-19e203d1580f
# ╟─6ba0c54e-98d3-4179-a8e3-762a04c169c9
