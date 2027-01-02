"""Shared radial absorber envelope. W11 Table 1, dimensions in metres."""
from pathlib import Path
import tomllib


def dimensions(geometry):
    width = geometry["absorber_inner_width_m"] + 2*geometry["absorber_wall_m"]
    clearance = geometry["sector_clearance_m"]
    assert 0 < width and 0 < clearance
    return width, clearance


GEOMETRY = tomllib.loads(Path(__file__).with_name("parameters.toml").read_text())["geometry"]
WIDTH, CLEARANCE = dimensions(GEOMETRY)

# W10 Figure 81 and W11 describe one transverse steel plate per tank.
START = GEOMETRY['absorber_inner_radius_m']
END = GEOMETRY['absorber_outer_radius_m']
WALL = GEOMETRY['absorber_wall_m']
DIVIDER = GEOMETRY['absorber_partition_radius_m']
THICKNESS = GEOMETRY['absorber_partition_m']
INNER_HALF = GEOMETRY['absorber_inner_width_m'] / 2


CHAMBERS = {
    'centre': (START + WALL, DIVIDER - THICKNESS / 2),
    'outer': (DIVIDER + THICKNESS / 2, END - WALL),
}
assert all(low < high for low, high in CHAMBERS.values())
PRIMARY_CENTER = sum(CHAMBERS['centre']) / 2
SECONDARY_CENTER = END - GEOMETRY['secondary_pair_end_offset_m']


def ports(spacing):
    return {(pair,side): center + sign*spacing/2
            for pair,center in [('centre',PRIMARY_CENTER),('outer',SECONDARY_CENTER)]
            for side,sign in [('a',-1),('b',1)]}
