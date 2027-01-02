using Test, Unitful, JSON3
include("Study.jl")
const work = joinpath(@__DIR__,"outputs")
run(Cmd(["python3","-B",joinpath(@__DIR__,"profile.py")]))
result = Installed.evaluate()
@testset "D-096 geometry and inventory" begin
    g, v = result.geometry, result.inventory
    @test Installed.area(1u"m") ≈ π/4*u"m^2"
    @test_throws AssertionError Installed.intrusion(2u"m",1u"m")
    @test Installed.intrusion(1u"m",1u"m") ≈ 8/(3π)*u"m"
    @test Installed.intrusion(1u"μm",1u"m") ≈ 1u"m"
    @test g.top_m ≈ 17.016
    @test g.installed.cross_m < g.cross_wet_m < g.base.cross_m
    @test all(g.drop_paths_m .< g.drop_wet_m .< g.base.drop_m)
    @test g.installed.lower.area_m2-g.base.lower.area_m2 ≈ g.installed.upper.area_m2-g.base.upper.area_m2
    @test v.bank_m3 ≈ 78.039309 atol=1e-6
    @test v.loop_m3-v.reference.loop_m3 ≈ 6*(v.bank_m3-v.reference.bank_m3)
    @test v.nominal.charge_kg ≈ v.normal_kg+v.nominal.expansion_m3*v.nominal.charge_kg/v.loop_m3
    @test v.nominal.hot_m3 < v.nominal.target_m3 < v.working_m3
    @test v.working_m3 ≈ π/4 * (12 - 2*0.025)^2 * (16 - 0.10) * 0.75
    @test v.nominal.margin_m3 ≈ 102.751251 atol=1e-6
    @test v.nominal.target_m3 ≈ 1.10 * v.nominal.hot_m3
    @test v.reference.target_m3 + v.reference.margin_m3 ≈ v.working_m3
    @test all(x.margin_m3 > 0 for x in v.temperatures)
    @test issorted([x.margin_m3 for x in v.temperatures])
end
@testset "D-091 reproduction and changed passages" begin
    h = result.hydraulic
    a, b = h.original,h.current
    @test a.crossover_kPa ≈ 10.1345134
    @test a.drops_kPa ≈ 17.69449501
    @test a.chambers_kPa ≈ 6.51159062
    @test a.electric_MW ≈ 3.117706769
    @test h.half_k.electric_MW < b.electric_MW < h.restricted.electric_MW < h.double_k.electric_MW
    @test b.electric_MW ≈ 3.04661 atol=1e-5
    @test b.hot_kPa+b.cold_kPa ≈ b.generator_kPa
    @test b.generator_kPa-a.generator_kPa ≈ b.rise_kPa-a.rise_kPa
    @test b.generator_kPa-a.generator_kPa ≈ (b.crossover_kPa-a.crossover_kPa)+
             (b.drops_kPa-a.drops_kPa)+(b.chambers_kPa-a.chambers_kPa)
    @test h.restricted.chambers_kPa ≈ a.chambers_kPa
    for (old,new) in zip(a.rows,b.rows)
        @test old.rise_kPa-new.rise_kPa ≈ a.generator_kPa-b.generator_kPa
        @test new.electric_kW/old.electric_kW ≈ new.rise_kPa/old.rise_kPa
    end
end
open(joinpath(work,"data.json"),"w") do io
    JSON3.pretty(io,result)
end
run(Cmd(["python3","-B",joinpath(@__DIR__,"coupled.py")]))
