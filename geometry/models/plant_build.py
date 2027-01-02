"""Build dependencies for the D-096 plant. Paths are relative to outputs/.
Each step owns its products. The core, gas services, the vessel cooling system, sector caps, fuel maintenance system, absorber system, covers, vessel and well, building, site buildings, reactor site, circulation, turbine, storage, module, bank, gallery and plant targets each have a viewing model.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Step:
    subsystem: str
    script: str  # Relative to the repository root.
    needs: tuple[str, ...]
    products: tuple[str, ...]
    args: tuple[str, ...]


STEPS = {}


def step(name, script, model, needs="", args="", reports=""):
    if name in STEPS:
        raise ValueError(f"Duplicate build step {name}")
    directory = model.rsplit("/", 1)[0]
    products = (model, *(directory + "/" + f for f in reports.split()))
    # Unqualified script names belong to the shared geometry tree.
    if "/" not in script:
        script = "geometry/scripts/" + script
    STEPS[name] = Step(group, script + ".py", tuple(needs.split()), products, tuple(args.split()))


group = "Reactor"
step("cover", "reactor/vessel/insulated-covers/geometry/build_tgrid_cover", "reactor-tgrid-cover/wistr-tgrid-cover.blend",
     args="--build-only", reports="tgrid-cover-report.json")
step("cassette", "reactor/vessel/insulated-covers/geometry/prepare_reactor_cover", "reactor-tgrid-cover/cassette-asset.blend",
     "cover", reports="cassette-asset.json")
step("reactor", "reactor/core/geometry/build_reactor", "reactor-study/wistr-reactor-study.blend",
     "cassette", "--build-only", "manifest.json reactor-study-report.json")

group = "Buildings and turbine plant"
step("installation", "site/reactor-building/geometry/build_wistr", "installation-under-cover-bundles/wistr-installation-full.blend",
     "reactor", "--build-only --output outputs/installation-under-cover-bundles --detail full",
     "wistr-model-report.json")
step("turbine", "power-plant/geometry/build_site", "site-45-bends/fast-salt-site-full.blend",
     "installation", "--build-only --with-piping --output outputs/site-45-bends --detail full",
     "site-report.json turbine-piping.json")
step("tank-bay", "heat-transport/coolant-storage/geometry/build_tank_bay_draft", "site-tank-bay-draft/fast-salt-tank-bay.blend",
     "turbine", "--build-only", "tank-bay-report.json")
step("services", "site/service-buildings/geometry/build_attached_services_draft", "site-attached-services/fast-salt-attached-services.blend",
     "tank-bay", "--build-only")
step("compact-services", "site/service-buildings/geometry/build_compact_services_draft", "site-compact-services/fast-salt-compact-services.blend",
     "services", "--build-only")
step("coolant-layout", "heat-transport/coolant-circuit/geometry/build_coolant_pid_draft", "site-coolant-pid/fast-salt-coolant-pid.blend",
     "compact-services", "--build-only")
step("site", "site/service-buildings/geometry/build_control_annex", "site-control-annex/fast-salt-control-annex.blend",
     "coolant-layout", "--build-only")

group = "Absorbers and gas services"
step("absorber-layout", "reactor/absorber/geometry/build_absorber_review", "absorber-review/fast-salt-absorber-review.blend", "site")
step("absorbers", "reactor/absorber/geometry/build_plenum_reservoirs", "absorber-reservoir-maintenance/WISTR-reservoir-maintenance.blend",
     "absorber-layout", "--maintenance-ports")
step("coolant-gas", "site/gas-services/geometry/build_coolant_gas_return", "site-coolant-pid/WISTR-coolant-gas-return.blend", "absorbers")

group = "Fuel maintenance and catwalk"
step("fuel", "reactor/fuel-maintenance/geometry/build_fuel_maintenance", "fuel-maintenance-pid/WISTR-fuel-maintenance.blend",
     "coolant-gas", "--build-only", "review.json")
step("storage", "reactor/fuel-maintenance/geometry/build_curved_storage", "vessel-storage/WISTR-vessel-storage.blend",
     "fuel", "--build-only", "study.json")
step("well", "reactor/vessel-cooling/geometry/build_storage_well", "storage-well/WISTR-storage-well.blend", "fuel storage", "--build-only")
step("pressure", "reactor/fuel-maintenance/geometry/build_catwalk_pressure", "catwalk-pressure/WISTR-catwalk-pressure.blend",
     "well fuel storage", "--build-only")
step("catwalk", "site/gas-services/geometry/build_catwalk_gas", "catwalk-gas-channel/WISTR-catwalk-gas-channel.blend",
     "pressure fuel storage", "--build-only")
step("absorber-gas", "reactor/absorber/geometry/build_absorber_gas", "absorber-gas/WISTR-absorber-gas.blend", "catwalk", "--build-only")
step("fuel-pairs", "reactor/fuel-maintenance/geometry/build_fuel_pairs", "fuel-pairs/WISTR-fuel-pairs.blend",
     "absorber-gas storage", "--build-only", "routes.json")
step("tanks", "reactor/fuel-maintenance/geometry/build_tank_air", "tall-tanks/WISTR-tall-tanks.blend",
     "fuel-pairs storage", "--tall --build-only")

group = "Vessel cooling and insulation"
step("baffle", "reactor/vessel-cooling/geometry/render_tall_well", "plenum-baffle/WISTR-plenum-baffle.blend", "tanks fuel-pairs", "--plenum")
step("air-path", "reactor/vessel-cooling/geometry/render_vessel_air_path", "vessel-air-path/WISTR-vessel-air-path.blend", "baffle")
step("collector", "reactor/vessel-cooling/geometry/build_rim_collector", "covered-rim/WISTR-covered-rim.blend", "air-path installation")
step("compact-well", "reactor/vessel-cooling/geometry/build_compact_well", "compact-well/WISTR-compact-well.blend", "collector fuel-pairs")
step("passages", "reactor/vessel-cooling/geometry/build_second_baffle", "wide-turn/WISTR-wide-turn.blend", "compact-well fuel-pairs", "--wide")
step("fins", "reactor/vessel-cooling/geometry/build_vessel_fins", "double-fins/WISTR-double-fins.blend", "passages", "--double")
step("covers", "reactor/vessel/insulated-covers/geometry/build_removable_covers", "removable-covers/WISTR-removable-covers.blend", "fins")
step("clearances", "site/reactor-building/structure/geometry/build_support_clearances", "support-clearances/WISTR-support-clearances.blend", "covers")
step("insulated-covers", "reactor/vessel/insulated-covers/geometry/build_removable_covers", "insulated-covers/WISTR-removable-covers-full.blend",
     args="--insulated --build-only", reports="fit.json")

group = "Steam generator tube bundles"
step("tube-layout", "heat-transport/steam-generator/geometry/build_sg_detail", "sg-detail/sg-detail.blend", args="--build-only", reports="checks.json")
step("tube-bends", "heat-transport/steam-generator/geometry/build_sg_cs", "sg-cs/sg-cs.blend", "tube-layout", "--build-only")
step("top-headers", "heat-transport/steam-generator/geometry/build_sg_top", "sg-top/sg-top.blend", "tube-bends", "--build-only", "checks.json")
step("bundles", "heat-transport/steam-generator/geometry/build_sg_repeat", "sg-repeat/sg-repeat.blend", "top-headers", "--build-only")

group = "Reactor building and site"
step("reactor-building", "site/reactor-building/structure/geometry/build_reactor_building", "reactor-building/WISTR-reactor-building-full.blend",
     args="--build-only", reports="checks.json")
step("site-buildings", "site/service-buildings/geometry/build_site_buildings", "site-buildings/WISTR-site-buildings-full.blend",
     args="--build-only", reports="checks.json")
step("vessel-well", "reactor/vessel/geometry/build_vessel_well", "vessel-well/WISTR-vessel-well-full.blend",
     args="--build-only", reports="checks.json")
step("vessel-cooling", "reactor/vessel-cooling/geometry/build_vessel_cooling", "vessel-cooling/WISTR-vessel-cooling-full.blend",
     "vessel-well", "--build-only", "checks.json")
step("absorber-system", "reactor/absorber/geometry/build_absorber_system", "absorber-system/WISTR-absorber-system-full.blend",
     args="--build-only", reports="checks.json")
step("fuel-maintenance", "reactor/fuel-maintenance/geometry/build_fuel_system", "fuel-maintenance/WISTR-fuel-maintenance-full.blend",
     args="--build-only", reports="checks.json")
step("reactor-core", "reactor/core/geometry/build_reactor_core", "reactor-core/WISTR-reactor-core-full.blend",
     args="--build-only", reports="checks.json")
step("sector-caps", "reactor/vessel/sector-caps/geometry/build_sector_caps", "sector-caps/WISTR-sector-caps-full.blend",
     args="--build-only", reports="checks.json")
step("reactor-site", "site/reactor-building/geometry/build_reactor_site", "reactor-site/WISTR-reactor-site-full.blend",
     "reactor-building site-buildings vessel-well vessel-cooling insulated-covers absorber-system fuel-maintenance sector-caps reactor-core", "--build-only", "checks.json")

group = "Earlier gallery and connections"
step("gallery", "heat-transport/steam-generator-gallery/geometry/build_sg_gallery", "sg-gallery/WISTR-gallery.blend", "clearances site", reports="fit.json")
step("routes", "heat-transport/coolant-circuit/geometry/build_gallery_routes", "sg-gallery-annex-services/WISTR-gallery-annex-services.blend",
     "gallery", "--annex", "routes.json index.html")
step("air", "heat-transport/steam-generator-gallery/geometry/build_gallery_air", "sg-gallery-annex/WISTR-gallery-annex.blend",
     "routes gallery", "--annex", "index.html")
step("fans", "heat-transport/steam-generator-gallery/geometry/build_gallery_fans", "sg-gallery-fans/WISTR-gallery-fans.blend", "air", reports="index.html")
step("branches", "heat-transport/coolant-circuit/geometry/build_gallery_branches", "sg-gallery-branches/WISTR-gallery-branches.blend",
     "fans routes", reports="routes.json")
step("counterflow", "heat-transport/steam-generator/geometry/build_gallery_counterflow", "sg-gallery-counterflow/WISTR-gallery-counterflow.blend",
     "branches bundles tube-layout", reports="checks.json")
step("casing", "heat-transport/steam-generator/geometry/build_counterflow_casing", "sg-counterflow-casing/WISTR-counterflow-casing.blend",
     "counterflow", reports="checks.json")
step("inlet", "heat-transport/steam-generator/geometry/build_counterflow_bottom", "sg-counterflow-bottom/WISTR-counterflow-bottom.blend", "casing")
step("exhaust", "heat-transport/steam-generator-gallery/geometry/build_square_exhaust", "sg-square-exhaust/WISTR-square-exhaust.blend", "inlet counterflow")
step("base", "heat-transport/steam-generator/geometry/build_sg_bracing", "sg-braced-base/WISTR-braced-base.blend", "exhaust")
step("seats", "heat-transport/steam-generator/geometry/build_sg_salt_seats", "sg-salt-seats/WISTR-salt-seats.blend", "base")
step("panels", "heat-transport/steam-generator/geometry/build_sg_wool_panels", "sg-wool-panels/WISTR-wool-panels.blend", "seats")

group = "Steam generator modules"
step("five", "heat-transport/steam-generator/geometry/build_sg_five", "sg-five/WISTR-five-section.blend", "bundles", "--build-only", "checks.json")
step("ten", "heat-transport/steam-generator/geometry/build_sg_ten", "sg-ten/WISTR-ten-module.blend", "five", reports="checks.json")
step("tees", "heat-transport/steam-generator/geometry/build_sg_salt_tees", "sg-salt-tees/WISTR-salt-tees.blend", "ten")
step("upper-tees", "heat-transport/steam-generator/geometry/build_sg_upper_tees", "sg-upper-tees/WISTR-upper-tees.blend", "tees")
step("upper", "heat-transport/steam-generator/geometry/build_sg_removable", "sg-tapped/WISTR-tapped.blend", "five", "--build-only")
step("lower", "heat-transport/steam-generator/geometry/build_sg_lower_covers", "sg-lower-assembly/WISTR-lower-assembly.blend", "upper", "--build-only")
step("module", "heat-transport/steam-generator/geometry/build_sg_secondary_access", "sg-secondary-access/WISTR-secondary-access.blend",
     "lower", "--build-only", "checks.json")

step("bank", "heat-transport/steam-generator/geometry/build_sg_bank", "sg-bank-d096/WISTR-bank-D096-full.blend",
     "module", "--build-only", "checks.json")

group = "Independent gallery"
step("gallery-d096", "heat-transport/steam-generator-gallery/geometry/build_sg_gallery_standalone", "sg-gallery-standalone/WISTR-standalone-gallery-full.blend",
     "bank bundles", "--build-only", "checks.json frame-checks.json")
group = "Coolant preparation and storage"
step("coolant-storage", "heat-transport/coolant-storage/geometry/build_coolant_storage", "coolant-storage-standalone/WISTR-coolant-storage-full.blend",
     args="--build-only", reports="layout.json")

group = "Independent turbine plant"
step("turbine-d096", "power-plant/geometry/build_turbine_plant", "turbine-d096/WISTR-turbine-D096-full.blend",
     args="--build-only", reports="checks.json")

group = "Coolant circulation"
step("pump", "heat-transport/coolant-pump/geometry/build_salt_pump", "salt-pump/WISTR-mixed-flow-pump.blend", args="--build-only")
step("circulation", "heat-transport/coolant-circuit/geometry/build_coolant_circulation", "coolant-circulation/WISTR-coolant-circulation-full.blend",
     "pump", "--build-only", "checks.json")

group = "Gallery installation"
step("install-gallery", "heat-transport/steam-generator-gallery/geometry/install_sg_gallery", "sg-installed/WISTR-installed-gallery.blend",
     "gallery-d096 coolant-storage turbine-d096 circulation reactor-site")

group = "Earlier gallery studies"
step("banks", "heat-transport/steam-generator-gallery/geometry/build_sg_modular_gallery", "sg-modular-gallery/WISTR-modular-gallery.blend",
     "coolant-storage panels counterflow ten upper-tees", reports="checks.json")
step("plenum", "heat-transport/steam-generator-gallery/geometry/build_sg_open_plenum", "sg-open-plenum/WISTR-open-plenum.blend", "banks", reports="checks.json")
step("bracing", "heat-transport/steam-generator-gallery/geometry/build_sg_braced_plenum", "sg-braced-plenum/WISTR-braced-plenum.blend",
     "plenum", reports="checks.json")
step("cross-bracing", "heat-transport/steam-generator-gallery/geometry/build_sg_cross_braced_plenum", "sg-cross-braced-plenum/WISTR-cross-braced-plenum.blend",
     "bracing", reports="checks.json")
step("frame", "heat-transport/steam-generator-gallery/geometry/build_sg_transverse_plenum", "sg-transverse-plenum/WISTR-transverse-plenum.blend",
     "cross-bracing")

group = "Gas services"
step("gas-services", "site/gas-services/geometry/build_gas_services", "gas-services/WISTR-gas-services-full.blend",
     args="--build-only", reports="checks.json")

group = "Pump gas services"
step("pumps", "heat-transport/coolant-pump/geometry/build_gallery_pumps", "gallery-pumps/WISTR-gallery-pumps.blend", "install-gallery gas-services", "--build-only", "checks.json")

group = "Plant assembly"
step("insulation", "build_insulation_fit", "insulation-fit/WISTR-insulation-fit.blend", "pumps reactor-site", "--build-only")
step("plant", "build_sg_gallery_d096", "sg-gallery-d096/WISTR-gallery-D096.blend",
     "insulation bank", "--build-only", "checks.json frame-checks.json")
