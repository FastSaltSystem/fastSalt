"""Compare the shared input projection with records without running solvers or Blender."""
import ast
import hashlib
import json
import math
import re
import tomllib
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "design/engineering"))
from fast_salt_engineering.circulation import from_record
from fast_salt_engineering import steam_generator

BASIS = "heat-transport/coolant-circuit/parameters.toml"
STORAGE = "heat-transport/coolant-storage/parameters.toml"
INSTALLED = "heat-transport/steam-generator/calculations/installed-hydraulics/results.json"
CORE = "reactor/core/calculations/core-coolant-loss-results.json"
PUMP = "heat-transport/coolant-pump/calculations/modular-pump"


def constants(path):
    """Top-level literal assignments only, including tuple unpacking."""
    values = {}
    for node in ast.parse(path.read_text(), filename=str(path)).body:
        if not isinstance(node, ast.Assign):
            continue
        try:
            val = ast.literal_eval(node.value)
        except (ValueError, TypeError):
            continue
        for target in node.targets:
            if isinstance(target, ast.Name):
                values[target.id] = val
            elif isinstance(target, ast.Tuple) and isinstance(val, tuple):
                values.update((t.id, v) for t, v in zip(target.elts, val) if isinstance(t, ast.Name))
    return values


def worksheet(path):
    values = re.findall(r"^¢` (\w+) = ([0-9.eE+-]+)(?: ([^ `]+))? `$", path.read_text(), re.M)
    return {"__name__": path.name, **{key: (float(value), unit) for key, value, unit in values}}


def compare(hub, models, local=False):
    """Report missing fields or changed source formats as review items."""
    try:
        return compare_files(hub, models, local)
    except (ValueError, KeyError, TypeError, OSError, SyntaxError, IndexError, StopIteration, ZeroDivisionError) as exc:
        return [("Coolant audit incomplete", "Resolve the unreadable input and rerun the comparison.",
                 [f"{type(exc).__name__} {exc}"])]


def compare_files(hub, models, local):
    """Return (group, description, differences) for the current working files."""
    results = []
    folder = hub / PUMP
    circuit = hub / "heat-transport/coolant-circuit/calculations"
    storage_dir = hub / "heat-transport/coolant-storage/calculations"
    model = hub / "heat-transport/coolant-pump/geometry"
    basis = tomllib.loads((hub / BASIS).read_text())
    gallery = basis["gallery"]
    normal = basis["cases"]["normal"]
    pressure = json.loads((circuit / "coolant-pressure-results.json").read_text())
    nominal = pressure["cases"]["Nominal"]
    passages = json.loads((hub / INSTALLED).read_text())
    inventory = json.loads((storage_dir / "coolant-inventory-results.json").read_text())
    dims = inventory["inputs"]
    routes = json.loads((folder / "routes.json").read_text())
    duty = worksheet(folder.parent / "Modular coolant pumps - Hurmet.md")
    profile = worksheet(circuit / "Normal coolant pressure profile - Hurmet.md")
    branches = worksheet(hub / "heat-transport/steam-generator-gallery/calculations/Gallery branches - Hurmet.md")
    inputs = from_record(basis)

    def group(title, description):
        nonlocal issues
        issues = []
        results.append((title, description, issues))

    def check(label, expected, actual, unit=""):
        if isinstance(expected, (float, int)) and isinstance(actual, (float, int)):
            if math.isclose(expected, actual, rel_tol=1e-10, abs_tol=1e-9):
                return
        elif expected == actual:
            return
        issues.append(f"{label} expected {expected}, found {actual} {unit}".rstrip())

    def quantity(record, key, unit):
        check(key + " unit", unit, record[key]["unit"])
        return record[key]["value"]

    def sheet(record, key, unit, expected):
        value, saved_unit = record[key]
        label = f"{record['__name__']} {key}"
        check(label + " unit", unit, saved_unit)
        check(label, expected, value, unit)

    issues = []
    group("Shared source revisions", "Coolant TOML source hashes and the pressure study’s input hashes.")
    check("Circulation inputs", inputs.fingerprint(), pressure["circulation_inputs_sha256"])
    for source, references in (("Shared record", {r["path"]: r["sha256"] for r in basis["sources"].values()}),
                               ("Pressure results", pressure["sources"])):
        for path, expected in references.items():
            file = (hub / path).resolve()
            if not file.is_relative_to(hub.resolve()) or not file.is_file():
                issues.append(f"{source} needs a local source for {path}")
            elif hashlib.sha256(file.read_bytes()).hexdigest() != expected:
                issues.append(f"{source} has an earlier hash for {path}")

    gen = steam_generator.load(hub / "heat-transport/steam-generator/parameters.toml")
    group("Steam generator", "Shared dimensions versus the saved tee-based inventory and pressure case.")
    for name, expected, unit in (
            ("UnitsPerLoop",gen.per_loop,""), ("ModuleCount",gen.bundle.modules,""),
            ("ActiveSpan",gen.bundle.module_m,"m"), ("LegsPerModule",gen.bundle.legs_per_module,""),
            ("BridgesPerModule",gen.crossover.per_module,""), ("CrossBore",gen.crossover.bore_m,"m"),
            ("CrossSpan",gen.crossover.span_m,"m"), ("UpperRadius",gen.salt.upper_m/2,"m"),
            ("LowerChamberRadius",gen.salt.lower_m/2,"m"), ("DropBore",gen.header.drop_m,"m"),
            ("DropRise",gen.header.rise_m,"m"), ("CrossRise",gen.reference.rise_m,"m"),
            ("PlugReach",gen.reference.blind_reach_m,"m"),
            ("DropAllowance",gen.reference.inventory_drop_allowance_m,"m")):
        check(name, expected, quantity(dims,name,unit), unit)
    check("Active leg", gen.bundle.active_leg_m, inventory["geometry_notes"]["nominal_leg_height_m"], "m")
    check("Installed crossover reference", gen.gallery.bank_z_m + gen.crossover.axis_mm/1000 - gen.gallery.grade_z_m,
          pressure["elevations_m"]["TopZ"], "m")
    sheet(duty,"CrossCount","",gen.crossover.count)
    sheet(duty,"CrossLength","m",gen.reference.cross_m)
    sheet(duty,"DropLength","m",gen.reference.drop_m)

    group("Operating inputs", f'{normal["total_mass_flow"]["value"]:,} kg/s, '
          f'{normal["hot_temperature"]["value"]:g} and {normal["cold_temperature"]["value"]:g} K. '
          'Also checks density, gravity, efficiencies and loop allocation.')
    for field, key, unit in (
        ("total_mass_flow", "PlantFlow", "kg/s"),
        ("pump_efficiency", "PumpEfficiency", ""),
        ("motor_efficiency", "MotorEfficiency", ""),
        ("cold_density", "ColdDensity", "kg/m3"),
        ("hot_temperature", "HotTemp", "K"),
        ("cold_temperature", "ColdTemp", "K"),
    ):
        value = quantity(normal, field, unit or "1")
        sheet(duty, key, unit, value)
        if key in ("PumpEfficiency", "MotorEfficiency", "ColdDensity"):
            sheet(profile, key, unit, value)
        if field.endswith("_efficiency"):
            check(field + " pressure results", value, pressure[field])
        if unit == "K":
            sheet(branches, key, unit, value)
            check(key + " inventory", value, quantity(dims, field.title().replace("_", ""), unit), unit)
    gravity = gallery["gravity_m_s2"]
    for side, temperature in (("cold", inputs.cold), ("hot", inputs.hot)):
        density = inputs.density(temperature)
        check(side + " density", density, pressure[side + "_density_kg_m3"], "kg/m3")
        sheet(duty, side.title() + "Density", "kg/m3", density)
    check("Adopted cold density", inputs.density(inputs.cold), normal["cold_density"]["value"])
    check("Density intercept", inputs.density_intercept, dims["DensityIntercept"]["value"])
    check("Density slope", inputs.density_slope, dims["DensitySlope"]["value"])
    check("Pressure gravity", gravity, pressure["gravity_m_s2"], "m/s²")
    for record in (duty, profile):
        sheet(record, "Gravity", "m/s2", gravity)
    sheet(branches, "Plant", "kg/s", inputs.total_flow)
    circuits = gallery["circuits"]
    sheet(branches, "Circuits", "", len(circuits))
    check("Flow per pump", inputs.flow / pressure["cold_density_kg_m3"], pressure["flow_m3_s"], "m³/s")

    group("Pipe sizes", f'Mains {dims["MainBore"]["value"] * 1000:,.0f} mm, '
          f'branches {gallery["branch_bore_mm"]:,} mm. Includes wall, insulation and pump port dimensions.')
    main = inputs.main
    branch = inputs.branch
    for key, expected in (("MainBore", main), ("BranchBore", branch),
                          ("InletLength", inputs.inlet_length_m), ("OutletReach", inputs.outlet_reach_m)):
        check(key + " in inventory", expected, quantity(dims, key, "m"), "m")
    sheet(branches, "Main", "mm", 1000 * main)
    sheet(branches, "Wall", "mm", 1000 * inputs.wall)
    for side, cover in (("Hot", inputs.hot_cover), ("Cold", inputs.cold_cover)):
        sheet(branches, side + "Cover", "mm", 1000 * cover)

    group("Pressure references", "Gauge pressure, port elevations, core loss and individual pump results for A, B and C.")
    drawing = tomllib.loads((hub / "design/pids/coolant-system/coolant-gallery.toml").read_text())
    pid = drawing["gas_pressure_control"]
    top = quantity(normal, "gas_top_pressure", "Pa_g")
    check("P&ID reference", "gauge", pid["bias_pressure_reference"])
    check("P&ID bias", top, pid["bias_pressure_Pa"], "Pa(g)")
    check("Pressure results bias", top, pressure["top_pressure_kPa_g"] * 1000, "Pa(g)")
    sheet(profile, "TopPressure", "bar", top / 100000)
    duty_now = passages["hydraulic"]["current"]
    check("Installed pump input", duty_now["electric_MW"], nominal["total_electrical_MW"], "MW")
    check("Installed pump rise", duty_now["rise_kPa"], pressure["hurmet_checks"]["MeanRise"], "kPa")
    check("Bottom plenum", quantity(normal, "reactor_bottom_pressure", "Pa_g"),
          pressure["hurmet_checks"]["MeanBottom"] * 100000, "Pa(g)")
    check("Core pressure loss", quantity(normal, "core_pressure_drop", "Pa"), nominal["core_kPa"] * 1000, "Pa")
    for port in ("suction", "discharge"):
        z = gallery[port + "_z_m"]
        key = port.title() + "Z"
        check(key, z, pressure["elevations_m"][key], "m")
        sheet(profile, key, "m", z)
    check("Circuit count from inventory", len(circuits), dims["Legs"]["value"])
    check("Circuit IDs", ["101", "102", "103"], sorted(circuits))
    check("Loop tags", ["A", "B", "C"], sorted(row["pair"] for row in circuits.values()))
    for tag, row in circuits.items():
        check(tag + " loop", {"101": "A", "102": "B", "103": "C"}[tag], row["pair"])
        result = nominal["circuits"][row["pair"]]
        check(tag + " pressure rise", row["pump_rise_Pa"], result["rise_kPa"] * 1000, "Pa")
        for port in ("suction", "discharge"):
            check(tag + " " + port, row[port + "_pressure_bar_g"], result["pressures_bar_g"][port.title()], "bar(g)")
        check(tag + " units", len(row["units"]), dims["UnitsPerLoop"]["value"])

    group("Routes and pump row", "Saved lengths, endpoints and bores for 27 routes, plus pump row coordinates and port offsets.")
    row = constants(model / "pump_row.py")
    pad = constants(models / "models/wistr_site.py")["PAD_Z"]
    expected_routes = sorted(k + s for k in "ABC" for s in (
        " cold", " hot supply", " suction", " hot collector", " cold collector",
        "1 hot tie", "2 hot tie", "1 cold tie", "2 cold tie"))
    check("Route names", expected_routes, sorted(routes))
    check("Inventory route names", sorted(routes), sorted(inventory["routes"]))
    for name, route in routes.items():
        if name not in inventory["routes"]:
            continue
        rec = inventory["routes"][name]
        check(name + " length", route["length"], rec["length_m"], "m")
        check(name + " endpoints", route["ends"], [rec["start_m"], rec["end_m"]], "m")
        check(name + " bore", branch if name.endswith(" tie") else main, rec["bore_m"], "m")
    for index, loop in enumerate("ABC"):
        for port, suffix, dx in (("suction", " suction", 0), ("discharge", " cold", inputs.outlet_reach_m)):
            if loop + suffix not in routes:
                continue
            end = routes[loop + suffix]["ends"][1]
            expected = (row["PUMP_X"] + dx, row["PUMP_PITCH"] * (1 - index), pad + gallery[port + "_z_m"])
            for axis, a, b in zip("XYZ", expected, end, strict=True):
                check(loop + " " + port + " " + axis, a, b, "m")

    shaft = worksheet(folder / "Coolant pump shaft - Hurmet.md")
    group("Shaft and speed", f"{inputs.shaft_od_mm:g} mm OD, {inputs.shaft_id_mm:g} mm bore, "
          f"{inputs.speed_rpm:g} rpm. Compare shaft, bearing and coastdown worksheets.")
    bearing = worksheet(folder / "Coolant pump bearing cooling - Hurmet.md")
    coast = worksheet(folder / "Coolant pump coastdown - Hurmet.md")
    for record in (shaft, bearing, coast):
        sheet(record, "Speed", "rpm", inputs.speed_rpm)
    for dim, key, name in ((inputs.shaft_id_mm, "Bore", "ShaftID"), (inputs.shaft_od_mm, "Outside", "ShaftOD")):
        sheet(shaft, key, "mm", dim)
        sheet(bearing, name, "mm", dim)

    pedestal = worksheet(folder / "Coolant pump pedestal - Hurmet.md")
    group("Pedestal spacers", f"{inputs.spacer_count} spacers, {inputs.spacer_height_mm:g} mm high. "
          "Check spacer and stud dimensions against the pedestal worksheet.")
    sheet(pedestal, "Count", "", inputs.spacer_count)
    sheet(pedestal, "Height", "mm", inputs.spacer_height_mm)
    sheet(pedestal, "PadID", "mm", inputs.spacer_id_mm)
    sheet(pedestal, "PadOD", "mm", inputs.spacer_od_mm)
    sheet(pedestal, "Stud", "mm", inputs.stud_mm)

    group("Coolant inventory", "Core channels, reflectors and cold charge conditions in the saved inventory.")
    core = json.loads((hub / CORE).read_text())["inputs"]
    area = quantity(core, "TubeCount", "") * math.pi * quantity(core, "TubeBore", "m")**2 / 4
    check("Core channel area", area, quantity(dims, "CoreFlowArea", "m2"), "m²")
    for src, dest in (("CoreLength", "CoreHeight"), ("BottomReflector", "LowerReflector"),
                      ("TopReflector", "UpperReflector")):
        check(dest, quantity(core, src, "m"), quantity(dims, dest, "m"), "m")
    storage = tomllib.loads((hub / STORAGE).read_text())
    for field in ("FillTemperature", "StoreTemperature"):
        check(field, storage["temperatures"]["fill_and_storage_K"], quantity(dims, field, "K"), "K")

    tank = storage["equipment"]["TK-401"]
    cap = storage["capacity_screen"]
    saved = inventory["hurmet_checks"]
    installed = passages["inventory"]
    charge = installed["nominal"]
    group("TK-401 storage", f'D-096 installed inventory with the D-102 tank. Working volume {installed["working_m3"]:,.2f} m³, '
          f'target {charge["target_m3"]:,.2f} m³, surplus {charge["margin_m3"]:,.2f} m³. '
          f'D-092 tee reference with the same tank gives {saved["WorkingSurplus"]:,.2f} m³ surplus.')
    symbol = drawing["equipment"]["TK-401"]
    if symbol.get("shared_insulation") is not True or "radial_insulation_mm" in symbol:
        issues.append("The P&ID must import TK-401 insulation from the storage record.")
    jacket = tank["radial_insulation_m"] + tank["cladding_m"]
    for key, value in (("TankOD", tank["bare_diameter_m"]), ("TankHeight", tank["bare_height_m"]),
                       ("Jacket", jacket), ("TankWall", cap["radial_wall_allowance_m"]),
                       ("TankEndAllowance", cap["total_end_height_allowance_m"])):
        check(key, value, quantity(dims, key, "m"), "m")
    for key, source in (("FreeboardFraction", "freeboard_fraction"), ("HeelFraction", "heel_fraction"),
                        ("InventoryMargin", "inventory_uncertainty_fraction")):
        check(key, cap[source], quantity(dims, key, ""))
    check("Clad diameter", tank["bare_diameter_m"] + 2 * jacket, saved["OutsideDiameter"], "m")
    diameter = tank["bare_diameter_m"] - 2 * cap["radial_wall_allowance_m"]
    height = tank["bare_height_m"] - cap["total_end_height_allowance_m"]
    check("TankID", diameter, saved["TankID"], "m")
    working = math.pi * diameter**2 * height / 4 * (1 - cap["freeboard_fraction"] - cap["heel_fraction"])
    required = saved["FullDrainHot"] * (1 + cap["inventory_uncertainty_fraction"])
    check("Working volume", working, saved["TankWorking"], "m³")
    check("Required volume", required, saved["RequiredWorking"], "m³")
    check("Surplus", working - required, saved["WorkingSurplus"], "m³")
    target = charge["hot_m3"] * (1 + cap["inventory_uncertainty_fraction"])
    check("D-096 working capacity", working, installed["working_m3"], "m³")
    check("D-096 target", target, charge["target_m3"], "m³")
    check("D-096 surplus", working - target, charge["margin_m3"], "m³")
    check("D-096 fill temperature", dims["FillTemperature"]["value"], charge["fill_K"], "K")
    check("D-096 reference circuit", saved["LoopVolume"], installed["reference"]["loop_m3"], "m³")
    if working < target:
        issues.append("Working volume is below the requirement for the installed hot drain.")

    layout = models / "outputs/coolant-storage-standalone/layout.json"
    if local and layout.is_file():
        group("Local TK-401 export", "Standalone Blender dimensions and volumes against the installed salt balance.")
        data = json.loads(layout.read_text())
        for key, expected in (("bare_diameter_m", tank["bare_diameter_m"]),
                              ("bare_height_m", tank["bare_height_m"]),
                              ("insulated_od_m", saved["OutsideDiameter"]),
                              ("working_m3", working), ("hot_charge_m3", charge["hot_m3"]),
                              ("target_m3", target), ("surplus_m3", working-target)):
            check(key, expected, data.get(key))

    report = models / "outputs/coolant-circulation/checks.json"
    if local and report.is_file():
        group("Local circulation export", "Optional Blender report. Compare its source hash and both endpoints of nine main runs with the saved route snapshot.")
        data = json.loads(report.read_text())
        check("Shared TOML hash", hashlib.sha256((hub / BASIS).read_bytes()).hexdigest(), data["source"])
        for side, cover in (("hot", inputs.hot_cover), ("cold", inputs.cold_cover)):
            exported = data["specifications"][side]
            check(side + " main bore", main, exported["bore"], "m")
            check(side + " jacket OD", main + 2*(inputs.wall + cover), exported["jacket_od"], "m")
        for k in "ABC":
            for part, suffix in (("hot", " hot supply"), ("cold", " cold"), ("suction", " suction")):
                path = data["waypoints"][k][part]
                for point, ref in zip((path[0], path[-1]), routes[k+suffix]["ends"]):
                    if math.dist(point, ref) > 1e-5:
                        issues.append(f"{k} {part} endpoint {point} differs from {ref} m")
    return results
