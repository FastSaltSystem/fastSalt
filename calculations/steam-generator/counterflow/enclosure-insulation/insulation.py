"""Independent SI balance for the dry SG panels. See the companion worksheet for sources."""
from pathlib import Path
import json
from math import pi, isclose
from scipy.optimize import brentq

here = Path(__file__).resolve().parent
hot, room, target = 890., 313.15, 333.15
sigma = 5.670374419e-8
# ProRox SL 980 catalogue, EN 12667. Approximate k(T) for a sensitivity check.
curve = [(50,.040),(100,.044),(150,.049),(200,.055),(250,.062),(300,.069),
         (350,.077),(400,.086),(500,.106),(600,.130),(700,.158)]


def integrated(surface):
    """Integrate the piecewise linear conductivity curve, W/m."""
    total = 0.
    for (a, ka), (b, kb) in zip(curve, curve[1:]):
        lo, hi = max(surface - 273.15, a), min(hot - 273.15, b)
        if hi > lo:
            total += (hi-lo) * (ka + ((hi+lo)/2-a)*(kb-ka)/(b-a))
    return total


def case(k, h=4., e=.2, t=.4):
    def external(s):
        return h*(s-room) + e*sigma*(s**4-room**4)

    def conduct(s):
        return k*(hot-s) if k else integrated(s)

    s = brentq(lambda x: conduct(x)/t-external(x), room, hot)
    minimum = brentq(lambda x: conduct(target)/x-external(target), .001, 3.)
    assert abs(external(s) - conduct(s)/t) < 1e-8
    return minimum*1000, s-273.15, external(s)


# Outer surfaces from build_sg_wool_panels.py. Count each face once.
length, wide, narrow = 22.34, 5.20, 2.48
low, high = 3.83, 11.37
sides = 2*length*(low+high)
shoulders = length*(wide-narrow)
ends = 2*(wide*low+narrow*high)
# The end of the fork extension replaces the same area on the main end.
extension = (14.41-11.57)*(2*2.67+3.40)
holes = pi*sum(r*r for r in (.965,.915,.69,.45)) + .144*.235
area = sides+shoulders+ends+extension-holes
d, s, q = case(.080)
di, si, qi = case(None)
assert isclose(di,d,rel_tol=.01) and abs(si-s)<.3
assert case(.1)[0] > d and case(.08,h=3)[0] > d and case(.08,t=.45)[1] < s
refs = dict(AtLimit=.080*(hot-target)/(d/1000), Minimum=d, SurfaceC=s, Flux=q,
            Sides=sides, Ledges=shoulders, Ends=ends, Extension=extension, Ports=holes,
            Area=area, UnitHeat=area*q/1000, GalleryHeat=6*area*q/1000,
            ThickerC=case(.08,t=.45)[1], HigherK=case(.10)[0],
            LowerFilm=case(.08,h=3)[0], PanelMass=2.234*1.76*.4*145)
(here/'refs.json').write_text(json.dumps(refs,indent=2))
print(refs)
print('Curve minimum mm, jacket °C and flux W/m²',di,si,qi)
print('Curve effective k at target',integrated(target)/(hot-target))
(here/'checks.txt').write_text(
    f'Piecewise curve at target gives {di:.2f} mm. At 400 mm, {si:.3f} °C and {qi:.3f} W/m².\n'
    'Balance residual, thickness, conductivity and convection checks passed.\n')

rows = []
for label, k, h, depth in [
    ("Model allowance", .080, 4., .4),
    ("Catalogue curve", None, 4., .4),
    ("Thicker panel", .080, 4., .45),
    ("Higher conductivity", .100, 4., .4),
    ("Lower convection", .080, 3., .4),
]:
    required, skin, flux = case(k, h, t=depth)
    rows.append(f"<tr><td>{label}</td><td>{depth*1000:.0f}</td><td>{required:.1f}</td>"
                f"<td>{skin:.2f}</td><td>{flux:.1f}</td><td>{area*flux/1000:.1f}</td></tr>")
(here/'index.html').write_text(f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Steam generator enclosure insulation</title>
<style>
body{{max-width:940px;margin:3rem auto;padding:0 5%;color:#18364b;font:17px/1.55 system-ui,sans-serif}}
h1,h2{{line-height:1.15}}h2{{margin-top:1.6em}}a{{color:#00665e}}
div{{overflow:auto}}table{{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}}
th,td{{padding:10px;text-align:right;border-bottom:1px solid #cbd7df}}
th{{background:#18465a;color:white}}td:first-child,th:first-child{{text-align:left}}
tr:nth-child(odd){{background:#eef5f6}}
</style><main><small>FAST SALT SYSTEM &nbsp; / &nbsp; COUNTERFLOW STEAM GENERATOR</small>
<h1>Removable mineral wool panels</h1>
<p>The 400 mm layout sits close to the 60 °C comparison target. A dry flat panel at 0.080 W/(m K)
gives <b>{s:.2f} °C</b> at the outer face. Integrating the catalogue curve gives
<b>{si:.2f} °C</b>. Neither result provides appreciable margin for seams or hot spots.</p>
<p><a href="worksheet.html">Hurmet preview</a> · <a href="Enclosure%20insulation%20-%20Hurmet.md">Editable worksheet</a> ·
<a href="insulation.py">Independent calculation</a> · <a href="checks.txt">Checks</a></p>
<h2>What changes the result?</h2>
<p>Hold the inner face at the 890 K salt inlet temperature over the whole enclosure. Use 40 °C room air
and radiant surroundings, jacket emissivity 0.20 and external convection 4 W/(m² K).
The last two cases separately change conductivity to 0.100 W/(m K) and convection to 3 W/(m² K).</p>
<div><table><thead><tr><th>Case</th><th>Tested<br>mm</th><th>For 60 °C<br>mm</th>
<th>Surface<br>°C</th><th>Flux<br>W/m²</th><th>One unit<br>kW</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div>
<h2>Where the heat goes</h2>
<p>The stepped jacket has about {area:.0f} m² per generator after deducting pipe penetrations.
The model allowance gives {refs['UnitHeat']:.1f} kW per generator and {refs['GalleryHeat']:.0f} kW
across six. This comparison keeps the area fixed. The air passages, deck, collector, ducts and
pipe jackets are separate. Actual panel temperatures, thermal bridges and radiation between units
can change the gallery heat load.</p>
<p>A 2.234 × 1.76 m panel contains about {refs['PanelMass']:.0f} kg of wool at an assumed 145 kg/m³.
Allow for mechanical handling and additional skin and frame mass.</p>
<h2>Basis</h2>
<p>Conduction through the panel balances convection and radiation to the room. The
<a href="https://cdn1.npcdn.net/userfiles/19090/attachment/946935/20160511_af470fec52f39d5c5320b4fe73d61e1f/product_catalogue_sa.pdf#page=12">ProRox SL 980 catalogue</a>
lists conductivity by mean temperature. Using that curve as a local property is an approximation.
Confirm material grade, temperature range and installed performance. The surface target alone does
not establish touch safety.</p></main></html>""")
