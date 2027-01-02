---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Three manifolds with shared partitions

¢` format = "h3" `

Each steam generator has one feedwater bank and one steam bank. Within each bank
two vertical partitions separate the three flow passages. A quarter circle
closes each outer passage against a flat center floor. Both banks retain the
original combined flow area per service. No ribs are included.

## Geometry and flow area

Use the openings in the [previous depth study][1] and the 4, 5, 4 tube columns
in the [split sheet study][2]. All dimensions are internal unless marked
otherwise. The outer opening sets the inside bend radius. The center passage is
rectangular.

¢` Original = 534 mm `

¢` Radius = 156 mm `

¢` Center = 198 mm `

¢` Web = 40 mm `

¢` Trial = 40 mm `

¢` Rows = 365 `

¢` Pitch = 49.2 mm `

¢` Hole = 24.7 mm `

¢` Density = 7850 kg/m3 `

¢` Pressure = 30 'MPa' `

¢` WaterLimit = 120 'MPa' `

¢` SteamLimit = 80 'MPa' `

¢%%` Length = Rows * Pitch = 〔18〕 m `

¢%%` Goal = pi * Original^2 / 8 = 〔0.112〕 m2 `

¢%%` Clear = 2 * Radius + Center = 〔510〕 mm `

¢%%` ArcOnly = pi * Radius^2 / 2 + Center * Radius = 〔0.0691〕 m2 `

¢%%` Coverage = ArcOnly / Goal = 〔0.617〕 `

¢%%` Straight = (Goal - ArcOnly) / Clear = 〔84.1〕 mm `

¢%%` Depth = Radius + Straight = 〔240〕 mm `

¢%%` SideArea = Radius * Straight + pi * Radius^2 / 4 = 〔0.0322〕 m2 `

¢%%` MiddleArea = Center * Depth = 〔0.0475〕 m2 `

¢%%` TotalArea = 2 * SideArea + MiddleArea = 〔0.112〕 m2 `

¢%%` SideShare = SideArea / TotalArea = 〔0.288〕 `

¢%%` MiddleShare = MiddleArea / TotalArea = 〔0.424〕 `

¢%%` WideRadius = (sqrt(Center^2 + 2 * pi * Goal) - Center) / pi = 〔211〕 mm `

The compact option adds a straight section under the sheet. The wider option
starts the quarter circles at the sheet. Matching total area alone does not
ensure equal flow per tube. For equal flow per tube the two outside channels
each carry 4/13 and the center carries 5/13 of bank flow.

## What changes at a common trial thickness

Reconstruct the three independent shells at equal internal depth. The shared
envelope includes two webs down to the inside floor and a flat bottom under the
center passage and both webs. The mass includes both services on one generator.
End closures, transitions, piping, welds, supports and insulation are excluded.

¢%%` OldDepth = (Goal + (4 - pi) * (2 * Radius^2 + Center^2) / 8) / Clear =
〔238〕 mm `

¢%%` OldWidth = Clear + 6 * Trial = 〔750〕 mm `

¢%%` Width = Clear + 2 * (Web + Trial) = 〔670〕 mm `

¢%%` WideWidth = 2 * (WideRadius + Web + Trial) + Center = 〔781〕 mm `

¢%%` OldSection = 2 * Trial * (3 * OldDepth - Clear / 2) + pi * Trial * (Clear +
3 * Trial) / 2 = 〔76,318〕 mm2 `

¢%%` FloorWidth = Center + 2 * Web = 〔278〕 mm `

¢%%` Section = 2 * Trial * Straight + pi * Trial * (Radius + Trial / 2) +
Trial * FloorWidth + 2 * Web * Depth = 〔59,165〕 mm2 `

¢%%` WideSection = pi * Trial * (WideRadius + Trial / 2) + Trial * FloorWidth +
2 * Web * WideRadius = 〔57,093〕 mm2 `

¢%%` OldShells = 2 * OldSection * Length * Density = 〔21,517〕 kg `

¢%%` Shells = 2 * Section * Length * Density = 〔16,681〕 kg `

¢%%` WideShells = 2 * WideSection * Length * Density = 〔16,097〕 kg `

## Separate pressure checks

Use the previous trial stresses for comparison. Equal pressure cancels the
lateral pressure across each partition. The partitions still tie the tube sheet
to the floor. For a long section without intermediate external reactions, the
total separating load per unit length is pressure times total clear width. The
average across four wall cuts immediately below the sheet is a lower bound on
peak normal stress. Unequal passage pressures also bend the webs.

¢%%` MeanTie = Pressure * Clear / (2 * (Web + Trial)) = 〔95.6〕 MPa `

¢%%` WebBendingRatio = (Depth / Web)^2 / 2 = 〔18〕 `

¢%%` WaterDifference = WaterLimit / WebBendingRatio = 〔6.66〕 MPa `

¢%%` SteamDifference = SteamLimit / WebBendingRatio = 〔4.44〕 MPa `

¢%%` WaterWeb = Depth * sqrt(Pressure / (2 * WaterLimit)) = 〔84.9〕 mm `

¢%%` SteamWeb = Depth * sqrt(Pressure / (2 * SteamLimit)) = 〔104〕 mm `

¢%%` SideBend = Pressure * (Straight / Trial)^2 / 2 = 〔66.2〕 MPa `

¢%%` FloorBend = Pressure * (Center / Trial)^2 / 2 = 〔368〕 MPa `

¢%%` ArcReference = Pressure * ((Radius + Trial)^2 + Radius^2) / ((Radius +
Trial)^2 - Radius^2) = 〔134〕 MPa `

For bending use a [fixed end strip][3] with uniform pressure, unit axial length
and section modulus equal to thickness squared divided by six. Multiply the web
bending ratio by differential pressure for a separate bending estimate. Use the
clear center opening as the floor span. For the arc use the bore hoop stress of
a [complete thick cylinder][4] as a reference. It omits bending and changes in
force at the ends of the quarter circle.

WaterDifference and SteamDifference are the pressure differences that use up the
entire trial stress in web bending alone. WaterWeb and SteamWeb show the
thickness from bending alone if one passage sees the full trial pressure while
the neighboring passage is depressurized. That case is a sensitivity only.
Identify the credible differential pressures and include tie forces before
selecting a partition thickness. The mass comparison below keeps the same 40 mm
partitions throughout.

## Thickness and mass sensitivity

For each service try one thickness around the compact outer shell and floor,
keeping the webs at the trial thickness. Use the greater of the two isolated
thickness estimates. The short straight has a smaller span than the floor. This
exercise excludes combined membrane and bending loads, joint flexibility, end
effects, thermal stress, creep and fatigue. A coupled analysis is needed for
pressure sizing.

¢` Spacing = 654.4 mm `

¢` Envelope = 1492 mm `

¢` Lift = 500 mm `

¢%%` Ligament = (Pitch - Hole) / Pitch = 〔0.498〕 `

¢%%` SideNet = (Radius + Trial + Web / 2) * Length - 4 * Rows * pi * Hole^2 / 4
= 〔3.18〕 m2 `

¢%%` CenterNet = (Center + Web) * Length - 5 * Rows * pi * Hole^2 / 4 = 〔3.4〕 m2 `

Use the same simply supported drilled strip approximation as before for stepped
sheet stock, with spans between wall midlines. Divide each shared land at its
center. Thickness changes at the lands and the change in tube pitch there
require further detailing.

### Feedwater

¢%%` WaterArc = Radius * (sqrt((WaterLimit + Pressure) / (WaterLimit -
Pressure)) - 1) = 〔45.4〕 mm `

¢%%` WaterFloor = Center * sqrt(Pressure / (2 * WaterLimit)) = 〔70〕 mm `

¢%%` WaterSkin = max(WaterArc, WaterFloor) = 〔70〕 mm `

¢%%` WaterWidth = Clear + 2 * (Web + WaterSkin) = 〔730〕 mm `

¢%%` WaterSection = WaterSkin * (2 * Straight + pi * (Radius + WaterSkin / 2) +
FloorWidth) + 2 * Web * Depth = 〔92,438〕 mm2 `

¢%%` WaterMass = WaterSection * Length * Density = 〔13,031〕 kg `

¢%%` WaterScale = sqrt(3 * Pressure / (4 * WaterLimit * Ligament)) = 〔0.614〕 `

¢%%` WaterOuter = (Radius + (Trial + Web) / 2) * WaterScale = 〔120〕 mm `

¢%%` WaterInner = (Center + Web) * WaterScale = 〔146〕 mm `

¢%%` WaterSheet = (2 * WaterOuter * SideNet + WaterInner * CenterNet) * Density
= 〔9,901〕 kg `

¢%%` WaterNewOuter = (Radius + (WaterSkin + Web) / 2) * WaterScale = 〔129〕 mm `

¢%%` WaterNewSheet = (2 * WaterNewOuter * (SideNet + (WaterSkin - Trial) *
Length) + WaterInner * CenterNet) * Density = 〔11,455〕 kg `

¢%%` WaterGap = Lift - max(WaterNewOuter, WaterInner) - Depth - WaterSkin =
〔43.9〕 mm `

### Steam

¢%%` SteamArc = Radius * (sqrt((SteamLimit + Pressure) / (SteamLimit -
Pressure)) - 1) = 〔75.4〕 mm `

¢%%` SteamFloor = Center * sqrt(Pressure / (2 * SteamLimit)) = 〔85.7〕 mm `

¢%%` SteamSkin = max(SteamArc, SteamFloor) = 〔85.7〕 mm `

¢%%` SteamWidth = Clear + 2 * (Web + SteamSkin) = 〔761〕 mm `

¢%%` SteamSection = SteamSkin * (2 * Straight + pi * (Radius + SteamSkin / 2) +
FloorWidth) + 2 * Web * Depth = 〔111,016〕 mm2 `

¢%%` SteamMass = SteamSection * Length * Density = 〔15,650〕 kg `

¢%%` SteamScale = sqrt(3 * Pressure / (4 * SteamLimit * Ligament)) = 〔0.752〕 `

¢%%` SteamOuter = (Radius + (Trial + Web) / 2) * SteamScale = 〔147〕 mm `

¢%%` SteamInner = (Center + Web) * SteamScale = 〔179〕 mm `

¢%%` SteamSheet = (2 * SteamOuter * SideNet + SteamInner * CenterNet) * Density
= 〔12,126〕 kg `

¢%%` SteamNewOuter = (Radius + (SteamSkin + Web) / 2) * SteamScale = 〔164〕 mm `

¢%%` SteamNewSheet = (2 * SteamNewOuter * (SideNet + (SteamSkin - Trial) *
Length) + SteamInner * CenterNet) * Density = 〔15,105〕 kg `

¢%%` SteamGap = Lift - max(SteamNewOuter, SteamInner) - Depth - SteamSkin =
〔-4.65〕 mm `

## Thickening the floor locally

As a weight sensitivity use the cylinder reference thickness on the sides and
the strip thickness under the flat floor only. The outer floor step falls at
the outer face of each web. The mass omits the material for blending these
steps. The joint stresses are unknown. The floor clearance at the center stays
the same.

¢%%` WaterStepWidth = Clear + 2 * (Web + WaterArc) = 〔681〕 mm `

¢%%` WaterStepShell = (WaterArc * (2 * Straight + pi * (Radius + WaterArc /
2)) + FloorWidth * WaterFloor + 2 * Web * Depth) * Length * Density = 〔10,119〕 kg `

¢%%` WaterStepOuter = (Radius + (WaterArc + Web) / 2) * WaterScale = 〔122〕 mm `

¢%%` WaterStepSheet = (2 * WaterStepOuter * (SideNet + (WaterArc - Trial) *
Length) + WaterInner * CenterNet) * Density = 〔10,169〕 kg `

¢%%` SteamStepWidth = Clear + 2 * (Web + SteamArc) = 〔741〕 mm `

¢%%` SteamStepShell = (SteamArc * (2 * Straight + pi * (Radius + SteamArc /
2)) + FloorWidth * SteamFloor + 2 * Web * Depth) * Length * Density = 〔14,320〕 kg `

¢%%` SteamStepOuter = (Radius + (SteamArc + Web) / 2) * SteamScale = 〔161〕 mm `

¢%%` SteamStepSheet = (2 * SteamStepOuter * (SideNet + (SteamArc - Trial) *
Length) + SteamInner * CenterNet) * Density = 〔14,392〕 kg `

¢%%` StepShells = WaterStepShell + SteamStepShell = 〔24,439〕 kg `

¢%%` StepTotal = StepShells + WaterStepSheet + SteamStepSheet = 〔49,000〕 kg `

¢%%` StepGap = Spacing - (WaterStepWidth + SteamStepWidth) / 2 = 〔-56.4〕 mm `

¢%%` StepSpace = Envelope - WaterStepWidth - SteamStepWidth = 〔70.4〕 mm `

## Per generator totals and fit

For the separate shells the sheet stock spans each full shell width. Retain the
previous trial wall thickness on both faces of each opening.

¢%%` OldSideNet = (Radius + 2 * Trial) * Length - 4 * Rows * pi * Hole^2 / 4 =
〔3.54〕 m2 `

¢%%` OldCenterNet = (Center + 2 * Trial) * Length - 5 * Rows * pi * Hole^2 / 4 =
〔4.12〕 m2 `

¢%%` OldSheets = (WaterScale + SteamScale) * (2 * (Radius + Trial) *
OldSideNet + (Center + Trial) * OldCenterNet) * Density = 〔25,367〕 kg `

¢%%` OldTotal = OldShells + OldSheets = 〔46,884〕 kg `

¢%%` TrialTotal = Shells + WaterSheet + SteamSheet = 〔38,707〕 kg `

¢%%` NewShells = WaterMass + SteamMass = 〔28,681〕 kg `

¢%%` NewTotal = NewShells + WaterNewSheet + SteamNewSheet = 〔55,241〕 kg `

¢%%` TrialGap = Spacing - Width = 〔-15.6〕 mm `

¢%%` NewGap = Spacing - (WaterWidth + SteamWidth) / 2 = 〔-91.3〕 mm `

¢%%` SpaceLeft = Envelope - WaterWidth - SteamWidth = 〔0.52〕 mm `

A negative bank gap means overlap at the existing centers. Space left measures
the total spare width between salt sheets if the banks can move. Floor
clearance is measured from the trial deck before insulation or supports. The
baseline and shared 40 mm sections both fail isolated pressure checks. These
masses compare geometry only.

[1]: Manifold%20depth%20-%20Hurmet.md

[2]: Three%20manifolds%20-%20Hurmet.md

[3]: https://engineeringlibrary.org/reference/beam-forces-moments-air-force-stress-manual

[4]: https://engineeringlibrary.org/reference/thick-pressure-vessels-air-force-stress-manual
