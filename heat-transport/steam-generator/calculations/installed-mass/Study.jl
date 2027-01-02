module Mass
using JSON3, Unitful
include("../installed-hydraulics/Study.jl")
using .Installed: record, mm, density, si
readjson(path) = JSON3.read(read(joinpath(@__DIR__,path)))
const volume = u"m^3"
const metal = 7850u"kg/m^3"

# Match the reference field case. The historical model removed the dampers,
# kept the 400 mm casing/jacket estimate and added wool at the two ends.
function weights(; framing=0.08)
    @assert framing >= 0
    sg, sys, wool = record.(("steam-generator","coolant-system","insulation"))
    b, s, c = sg["bundle"], sg["salt"], sg["crossover"]
    w = wool["generator"]
    m = readjson("measured.json")
    old = readjson("../../../steam-generator-gallery/calculations/modular-generator/gallery-check.json")
    a = readjson("reference.json")
    inst = readjson("../installed-hydraulics/results.json")
    inv, p = inst.inventory, inst.geometry.parts
    n = b["modules"]
    banks = sum(length(v["units"]) for v in values(sys["gallery"]["circuits"]))
    @assert sg["revision"]=="D-096" && n==10 && banks==6
    @assert m.placements==33170 && m.module_placements==3224
    @assert m.module_m3 ≈ m.common_m3+m.upper_m3+m.lower_m3+m.secondary_shells_and_access_m3
    @assert m.bank_m3 ≈ n*m.module_m3+m.ties_m3+m.headers_m3
    # Open end rings have no closed mesh volume. Use the two half shells
    # and one hollow side collector, then add only the bank jumpers and tail.
    bay = 2mm(sg["tube"]["pitch_mm"])*(b["salt_rows_per_side"]+1)*b["sections_per_module"]
    ro = mm(s["shell_od_mm"])/2
    ru = ro-mm(s["upper_wall_mm"])
    gas_fraction = 1-(c["gas_id_mm"]/c["gas_od_mm"])^2
    open_parts = π*bay*(ro^2-ru^2+(mm(c["gas_od_mm"])/2)^2*gas_fraction)
    inter = (m.gas_links_m3*gas_fraction+m.gas_cap_m3)*volume
    bank = (m.bank_m3*volume + n*open_parts + inter)*metal
    # The header-side mating flanges and joint bolts travel with site piping.
    site = (m.fixed_m3+m.through_m3)*volume
    unit = (m.module_m3*volume+open_parts-site)*metal
    shared = ((m.ties_m3+m.headers_m3)*volume + n*site + inter)*metal
    @assert bank ≈ n*unit + shared
    allowance = 1.05
    ends = old.panels.ends_m2*u"m^2"*mm(w["end_wool_mm"]-w["side_wool_mm"])*w["wool_density_kg_m3"]*u"kg/m^3"
    @assert si(ends)*allowance ≈ old.gravity.end_increment_kg
    outside = (a.links+a.jacket+a.casing)*u"kg"+ends
    dry = (bank+outside)*allowance
    prior_dry = (a.installedMetal*u"kg"+outside)*allowance
    # Keep the same flooded secondary and fill temperature as in the reference.
    water = a.water*u"kg"
    rho = density(sys,inv.nominal.fill_K*u"K")
    salt = inv.bank_m3*volume*rho
    @assert inv.bank_m3 ≈ sum(values(p)) && banks*inv.bank_m3 ≈ inv.generators_m3
    @assert inv.reference.bank_m3*volume*rho ≈ a.salt*u"kg"
    flooded = dry+water+salt
    prior = prior_dry+water+a.salt*u"kg"
    @assert si(prior) ≈ old.gravity.flooded_kg
    @assert flooded-prior ≈ (bank-a.installedMetal*u"kg")*allowance+salt-a.salt*u"kg"
    # Two top chambers, two cover cavities and the three crossovers.
    # Include the whole top package on the bundle as in the old gravity check.
    upper_salt = π*ru^2*bay + (p.covers/2+p.crossovers)*volume/n
    upper_dry = (m.upper_m3*volume+open_parts+inter/n)*metal
    hot = sys["cases"]["normal"]["hot_temperature"]["value"]*u"K"
    upper_wet = upper_dry + upper_salt*density(sys,hot)
    @assert density(sys,hot) ≈ 1611.165u"kg/m^3"
    (; banks, modules=n, fill_K=inv.nominal.fill_K,
       original_dry_kg=si(prior_dry), original_salt_kg=a.salt, original_flooded_kg=si(prior),
       original_upper_kg=old.bundle.wet_upper_kg, original_module_kg=a.module,
       module_kg=si(unit), module_dry_kg=si(unit)*allowance, shipping_kg=si(unit)*allowance*(1+framing),
       original_shipping_kg=a.module*allowance*(1+framing), site_hardware_kg=si(shared),
       bank_metal_kg=si(bank), metal_change_kg=si(bank)-a.installedMetal,
       dry_kg=si(dry), salt_kg=si(salt), water_kg=si(water), flooded_kg=si(flooded),
       change_kg=si(flooded-prior), percent=100si((flooded-prior)/prior),
       upper_dry_kg=si(upper_dry), upper_wet_kg=si(upper_wet), all_flooded_kg=banks*si(flooded))
end
end
