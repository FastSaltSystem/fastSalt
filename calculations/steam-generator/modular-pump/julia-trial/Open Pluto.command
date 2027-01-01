#!/bin/zsh
set -eu
cd "${0:A:h}"
export PATH="$HOME/.juliaup/bin:/usr/local/bin:/opt/homebrew/bin:$PATH"
exec julia --startup-file=no --project=. -e 'using Pkg; Pkg.instantiate(); using Pluto; Pluto.run(host="127.0.0.1",notebook=abspath("Pump power.jl"))'
