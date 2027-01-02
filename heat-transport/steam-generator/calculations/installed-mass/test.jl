using Test, Unitful, JSON3
include("Study.jl")
cd(@__DIR__)
mkpath("outputs")
run(`python3 -B loads.py`)
for (key,v) in pairs(Mass.readjson("reference.json"))
    @test Mass.readjson("../../../steam-generator-gallery/calculations/outputs/geometry-review/gravity/results.json").parts[key] ≈ v
end
w = Mass.weights()
@testset "Module, bank and gallery" begin
    @test w.original_flooded_kg ≈ 1023664.82625
    @test w.original_shipping_kg ≈ 66607 atol=5
    @test w.module_dry_kg ≈ Mass.weights(framing=0).shipping_kg
    @test w.bank_metal_kg ≈ w.modules*w.module_kg+w.site_hardware_kg
    @test w.all_flooded_kg ≈ w.banks*(w.dry_kg+w.salt_kg+w.water_kg)
    @test w.salt_kg-w.original_salt_kg ≈ 4490 atol=5
    @test_throws Unitful.DimensionError 1u"m^3"+1u"kg"
end
write("outputs/weights.json",JSON3.write(w))
run(`python3 -B loads.py installed`)
loads=Mass.readjson("outputs/loads.json")
@test loads.gravity.flooded_kg ≈ w.flooded_kg
@test loads.bundle.wet_upper_kg ≈ w.upper_wet_kg
@test loads.bundle.engaged.fx < loads.bundle.engaged_upper_supported.fx
open("outputs/results.json","w") do io
    JSON3.pretty(io, (;weights=w,loads))
    println(io)
end
println(w)
