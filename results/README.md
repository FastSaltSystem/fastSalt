# Viewable results

[Project starting page](../README.md) · [Current model views](2027-01-02/README.md#views-of-the-installed-model) · [Calculation sources](../calculations/README.md)

Selected drawings and previews are preserved here so they can be read on GitHub without running a builder. Open a PDF to use GitHub's preview, or download it if the preview is unavailable. The SVG sheet links provide individual scalable drawings.

## WISTR design review v0.2 - 2 January 2027

[One-page overview](2027-01-02/WISTR-review.pdf) · [Review guide](2027-01-02/README.md) · [Offline review ZIP](WISTR-review-v0.2.zip) · [Blender files](https://github.com/FastSaltSystem/fastSalt/releases/download/v0.2/FirstLook.zip) · [Worksheet register](2027-01-02/worksheets.md)

The D-096 review covers revised manifold access, storage and pump duty. Extract the review ZIP and open **index.html** for the drawings, current engineering reports and open findings. The separate Blender archive includes a [scene index](2027-01-02/Scenes.txt). Send comments with the [blank form](2027-01-02/review-comments.csv) and follow them in the [review log](../collaboration/review-log-v0.2.md).

## WISTR design review v0.1 - 30 December 2026

[One-page overview](2026-12-30/WISTR-review.pdf) · [Review guide](2026-12-30/README.md) · [Offline review ZIP](WISTR-review-v0.1.zip) · [Worksheet register](2026-12-30/worksheets.md)

The [December review](2026-12-30/README.md#questions-for-independent-review) asks reviewers to check tube support, coolant inventory and which university analyses apply to this geometry. The [calculation comparison](../calculations/geometry-reconciliation.md) explains the changes through D-093.

The [16 drawing sheets](2026-12-30/README.md#drawings-in-this-review) cover coolant, absorbers and fuel maintenance. [Fuel Sheet 2](2026-12-30/fuel-revision.md) records the vessel-mounted tanks and their vertical air tubes. The October drawings remain available below.

On GitHub, choose **Download raw file** on the ZIP page. Extract all files and open **index.html** to browse six views, the drawings and 71 worksheet previews offline. Send comments by email or fill in a copy of [review-comments.csv](2026-12-30/review-comments.csv). Follow responses and changes in the [v0.1 review log](../collaboration/review-log-v0.1.md).

## Auxiliary Brayton cooling study - 19 October 2026

**RS-008, Revision A:** [Five-page PDF](2026-10-19/auxiliary-brayton-rev-a/report.pdf) · [Browser report](2026-10-19/auxiliary-brayton-rev-a/report.html) · [Editable report and archived sources](2026-10-19/auxiliary-brayton-rev-a/README.md) · [Study record](../research/auxiliary-brayton-cooling/README.md).

Compares the saved steam, nitrogen, open-air and supercritical CO₂ auxiliary cooling cases at 30 MW per train, with their power margins, size tradeoffs and limitations. Preserves the historical pump allowance and source hashes. Preliminary study; technical review pending. HTML can be downloaded and opened in a browser; GitHub displays its source unless hosted separately.

## P&ID review snapshot — 15 October 2026

| System | Read the drawing | Revision and scope | Editable source |
| --- | --- | --- | --- |
| Coolant | [Six-sheet PDF](2026-10-15/coolant-system/WISTR-coolant-PID.pdf) · [individual sheets](2026-10-15/README.md#coolant) | B-working, 14 October; coolant circulation, storage, gas and nitrogen interfaces | [TOML and builder](../design/pids/coolant-system/README.md) |
| Absorber | [Four-sheet PDF](2026-10-15/absorber-system/WISTR-absorber-PID.pdf) · [individual sheets](2026-10-15/README.md#absorber) | Existing 15 October draft; separate gas charging and treatment-return connections | [TOML and builder](../reactor/absorber/design/pid/README.md) |
| Fuel maintenance | [Three-sheet PDF](2026-10-15/fuel-maintenance/WISTR-fuel-maintenance-PID.pdf) · [individual sheets](2026-10-15/README.md#fuel-maintenance) | B3-draft; shared gas units, region-pair transfer and operator-selected storage venting | [TOML and builder](../reactor/fuel-maintenance/design/pid/README.md) |

![Fuel-maintenance P&ID: representative sector with paired core and storage circuits](2026-10-15/fuel-maintenance/FS-FM-001.svg)

The sheets retain their own preliminary status and unresolved items. Publication preserves an existing drawing; it does not establish equipment qualification or an operating procedure. [File hashes and provenance](2026-10-15/manifest.json).

## Steam power cycle — 11 October 2026

![Rankine cycle with motor-driven boiler-feed pumps](../presentations/rankine-cycle-2026-10-11/Fast-Salt-Rankine-cycle-motor-BFP-2026-10-11.png)

The motor-driven boiler-feed-pump alternative, with temperatures, pressures and heater connections. [Full-size image](../presentations/rankine-cycle-2026-10-11/Fast-Salt-Rankine-cycle-motor-BFP-2026-10-11.png) · [Editable PowerPoint](../presentations/rankine-cycle-2026-10-11/Fast-Salt-Rankine-cycle-motor-BFP-2026-10-11.pptx) · [Source and calculation notes](../presentations/rankine-cycle-2026-10-11/README.md).

## Read the calculations

The [December register](2026-12-30/worksheets.md) links to the editable Hurmet Markdown. Use Hurmet to recalculate the studies. Selected source worksheets follow.

- [Core coolant pressure loss](../reactor/core/calculations/Core%20coolant%20pressure%20loss%20-%20Hurmet.md)
- [Itemized coolant pump estimate](../heat-transport/coolant-pump/calculations/Itemized%20coolant%20pump%20estimate%20-%20Hurmet.md)
- [Normal coolant pressure profile](../heat-transport/coolant-circuit/calculations/Normal%20coolant%20pressure%20profile%20-%20Hurmet.md)
- [Boiler-feed-pump drive comparison](../power-plant/calculations/power-cycle/BFP%20drive%20comparison%20-%20Hurmet.md)

The December ZIP includes 67 worksheet previews and four archived revisions. The register identifies older assumptions. The university publication index also contains local reference paths; those documents have not been republished in this results collection.

## Refreshing published results

Keep routine builds in ignored `outputs/`. For a review milestone, copy selected documents into a new dated directory, record the source commit and hashes, inspect the drawings, and update this index in a pull request. Preserve previous snapshots. Reports in each snapshot record the checks actually performed, with their original scope and limitations.
