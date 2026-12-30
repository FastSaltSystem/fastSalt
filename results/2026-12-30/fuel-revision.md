# Fuel maintenance drawing revision D-working

30 December 2026 · [Four-sheet drawing](drawings/WISTR-fuel-maintenance-PID.pdf) · [WISTR v0.1 review guide](README.md)

The C-working drawing dated 26 December showed separate inlet and exhaust connections on Sheet 2. The 27 December working copy removed them. D-working distinguishes the current drawing from both earlier copies. Sheet 1 points to the cooling note on Sheet 2. The model shows twelve vertical air tubes per tank, four per compartment. The separate tank ducts no longer appear. Airflow control, freeze protection and stored-fuel heat removal remain review items. Sheets 3 and 4 retain the operating modes and indications.

The [source patch](fuel-drawing.patch) records the changes to the drawing builder, input and tests relative to fastSalt f03fe54. The v0.1 checkout already includes these changes. Only when reproducing the drawing from a clean checkout of f03fe54, apply the patch with `git apply /path/to/fuel-drawing.patch`. Run `python3 design/pids/fuel-maintenance/build.py` using Python 3.12 with ReportLab 4.4.10. The PDF appears in the local outputs/current folder for that drawing.
