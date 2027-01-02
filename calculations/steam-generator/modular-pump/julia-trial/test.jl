using Test, Unitful
include("PumpPower.jl")
using .PumpPower
s = readstudy()
@testset "D-103 pump duty" begin
    n = solve(s)
    @test compare(s).count == 48
    @test n.electric ≈ 3.0466141961593993u"MW"
    @test compare(readstudy(; tee=true)).count == 45
    @test sum(r.hydraulic for r in n.rows) ≈ n.hydraulic
    @test n.hydraulic ≈ s.mass * n.head * s.g
    @test solve(s; pump=1, motor=1).electric ≈ n.hydraulic
    @test solve(s,"Half").electric < n.electric < solve(s,"Double").electric
    @test solve(s; pump=.85).electric ≈ n.electric*.8/.85
    @test solve(s; motor=.9).shaft == n.shaft
    @test_throws DomainError solve(s; pump=0)
    @test_throws DomainError solve(s; motor=1.1)
    @test_throws ArgumentError solve(s,"other")
    @test_throws Unitful.DimensionError val(n.head,u"kPa")
    println(compare(s))
    println("Nominal input ", mw(n.electric))
end
