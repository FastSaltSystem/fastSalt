using Printf
include("test.jl")
old=Mass.readjson("../../../steam-generator-gallery/calculations/modular-generator/gallery-check.json")
fmt(v,n=2) = @sprintf("%.*f",n,v)
row(v...) = "| "*join(v," | ")*" |"
pair(label,a,b) = row(label,fmt(a/1000),fmt(b/1000),fmt((b-a)/1000))
table = join([
    pair("Module with shipping frame",w.original_shipping_kg,w.shipping_kg),
    pair("Generator dry",w.original_dry_kg,w.dry_kg),
    pair("Salt at fill",w.original_salt_kg,w.salt_kg),
    pair("Flooded water side",w.water_kg,w.water_kg),
    pair("Generator flooded",w.original_flooded_kg,w.flooded_kg),
    pair("Six flooded generators",w.banks*w.original_flooded_kg,w.all_flooded_kg),
    pair("Hot upper assembly per module",w.original_upper_kg,w.upper_wet_kg)
],"\n")
checks = join([row(label,fmt(100old.gravity[side][field],1),fmt(100loads.gravity[side][field],1))
               for (label,side,field) in [("Center web shear",:center,:shear),
               ("Center bending",:center,:bending),("Center post, K = 1",:center,:post),
               ("Center post, K = 2",:center,:post_k2),("Steam girder bending",:steam,:bending),
               ("Feedwater girder bending",:feed,:bending)]],"\n")
bands = join([row(name,fmt(old.bundle[key].fy),fmt(loads.bundle[key].fy)) for
              (name,key) in [("No post contact",:free),("Flexible contact",:low_contact_stiffness),
              ("Seven bands engaged",:engaged),("Engaged, upper weight carried separately",:engaged_upper_supported)]],"\n")
write("outputs/index.qmd",replace(read("report.qmd",String),"@@table@@"=>table,"@@checks@@"=>checks,
      "@@bands@@"=>bands,"@@delta@@"=>fmt(w.percent),"@@mass@@"=>fmt(w.flooded_kg/1000,1),
      "@@upper@@"=>fmt(100(w.upper_wet_kg/w.original_upper_kg-1),1)))
quarto=get(ENV,"QUARTO",something(Sys.which("quarto"),joinpath(Mass.Installed.root,"local/quarto-1.11.10/bin/quarto")))
run(`$quarto render outputs/index.qmd --to html`)
