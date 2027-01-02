# Absorber system calculations

Read the [capacity worksheet](Absorber%20capacity%20and%20gas%20modules%20-%20Hurmet.md) with the [saved results](absorber-capacity-results.json) and [tank measurements](absorber-tanks-audit.json) and [plenum equipment audit](absorber-plenum-audit.json). Follow the [reproduction instructions](../design/pid/README.md#sources-and-generation) for the worksheet and drawing. The timing section is reserved for the Michigan team.

## Chamber volume comparison

[D-121](../../../decisions/index.md#d-121--absorber-tanks-and-reflectors) sets the tank ends at radii 60 and 1,900 mm. Each tank spans the 3,400 mm active height. The top 250 mm and radial 300 mm of the former envelope now contain solid reflector pieces. The gas tubes pass through the top strip.

| Clear dimensions | Primary A | Secondary B |
| --- | ---: | ---: |
| Radial length | 817.5 mm | 1,017.5 mm |
| Inside width | 57.15 mm | 57.15 mm |
| Inside height | 3,396 mm | 3,396 mm |
| Per chamber | 158.662 L | 197.478 L |
| Six chambers | 951.97 L | 1,184.87 L |
| Michigan W10 / W11 total | 955 L | 1,183 L |
| Difference | −0.32% | +0.16% |

The [mesh audit](absorber-tanks-audit.json) measures the distance between opposite inner faces in each cavity. The [independent calculation](absorber_capacity.py) subtracts both 2 mm radial end walls, the 1 mm divider at 880 mm, and 2 mm each for the roof and floor. Together the twelve cavities hold 2,136.84 L before fittings or operating allowances. The Michigan papers report 2,138 L of salt. This agreement concerns geometry only.

The earlier injection document uses 158.9 and 193.8 L per circuit. The primary cavity is 0.24 L smaller than that charge and the secondary is 3.68 L larger. The worksheet keeps those historical charges in the gas balance for comparison. The earlier upper gas case assumed 250 mm of free space above the core. That space is now reflector. Usable charge, residual gas, line inventory and injection performance need separate review.

### Source trail

- The original worksheets `Absorber sizing.calca` and `Absorber sizing 2.calca` in the owner's WISTR/Calc folder give Ab1W and Ab2W on lines 12–18. The common dimensions AbH and AbT are 3.4 m and 5.7 cm. The study gives a span, without specifying an absolute outer radius.
- In `AbsorberSaltInjectionTime.xlsx`, both sheets use Q40, Q42 and Q44 for height and the two volumes. The saved external references point to `PoisonSalts.xlsx`, sheet `Tanks_abs`, cells C71, C74 and C76. The cached values reproduce the Calca numbers. The linked workbook itself was unavailable. The Word study rounds the primary charge to 158.9 L.
- [W10 Table 33](../../../publications/index.md#w10) and [W11 Table 1](../../../publications/index.md#w11) report 955 L and 1,183 L across six primary and six secondary chambers, or 159.17 L and 197.17 L each. These are a separate comparison. The report's Fig. 81 supplies the approximate divider position. It does not establish the installed end wall or nozzle positions.
- [D-120](../../../decisions/index.md#d-120--absorber-tank-inner-radius) used the outer reflector radius as the tank end. This accounts for the former 255.85 L secondary result. [INC-026](../../../systems/inconsistencies.md#inc-026) records its resolution.

[Verification](../verification/README.md) · [Overview](../README.md)
