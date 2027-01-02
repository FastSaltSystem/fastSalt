"""WISTR sector drawing in metres, +X along the lower edge, bisector at 30°."""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'absorber'))
import tank_dimensions as tank

# W11, Table 1. The absorber width includes two outer walls.
PITCH = .022
OD = .016
WALL = .003
GAP = tank.WIDTH + 2*tank.CLEARANCE
CHANNEL = .0822
PARTITION = .001
# W10, Fig. 81, printed p. 96. Counts of the vector markers by row in the
# complete 60 degree wedge. The first row runs along the horizontal edge.
ROWS = (
    83, 83, 82, 81, 81, 80, 80, 79, 79, 78, 77, 77, 76, 75, 75, 74,
    73, 73, 72, 71, 71, 70, 69, 68, 68, 67, 66, 65, 65, 64, 63, 62,
    61, 60, 60, 59, 58, 57, 56, 55, 54, 53, 52, 51, 50, 49, 48, 47,
    46, 45, 44, 43, 42, 41, 40, 39, 38, 36, 35, 34, 33, 32, 30, 29,
    28, 26, 25, 24, 22, 21, 19, 18, 16, 15, 13, 12, 10, 8, 6, 5,
    3, 1,
)
# Figure shows which rows the partitions separate. Dimensions to the
# centerlines of the first row and dividers are drawing assumptions.
EDGE = .045
DIVIDERS = (24, 39, 54, 66, 76)
COS = math.sqrt(3)/2
STATIONS = tuple(2*EDGE + (k+.5)*COS*PITCH for k in DIVIDERS)
STUDY = Path(__file__).resolve().parents[1]/'calculations/core-coolant-loss-results.json'
inputs = json.loads(STUDY.read_text())['inputs']
BORE = inputs['TubeBore']['value']
COUNT = inputs['TubeCount']['value']


def point(i,j):
    return math.sqrt(3)*EDGE + PITCH*(i+j/2), EDGE + PITCH*COS*j


# D-117. Zero-based (column, row) pairs. Both replacements are unused
# lattice sites in R6. Preserve source order so individual IDs remain stable.
MOVES = {(82,1):(60,33), (78,8):(54,40)}


def published_sites():
    return [(i,j) for j,n in enumerate(ROWS) for i in range(n)]


def sites():
    return [MOVES.get(ij,ij) for ij in published_sites()]


def centres():
    return [point(*ij) for ij in sites()]


def outline(radius, gap=GAP/2):
    """Arc and two straight walls. Their intersection lies outside the central hex."""
    a = math.asin(gap/radius)
    angles = [a + (math.pi/3-2*a)*i/192 for i in range(193)]
    points = [(radius*math.cos(t),radius*math.sin(t)) for t in angles]
    return points + [(math.sqrt(3)*gap, gap)]


def verify(d, sectors):
    assert sectors == 6 and 0 < BORE < OD < PITCH
    assert inputs['TubeBore']['unit'] == 'm'
    for key, low, high in [('CoreLength','core_z','top_reflector_z'),
                           ('BottomReflector','bottom_reflector_z','core_z'),
                           ('TopReflector','top_reflector_z','hot_plenum_z')]:
        assert inputs[key]['unit']=='m' and math.isclose(d[high]-d[low], inputs[key]['value'])
    radius = d['core_radius']
    points = centres()
    assert len(set(points))*sectors == COUNT
    rows = [COS*x+y/2 for x,y in points]
    counts = [sum(lo<s<hi for s in rows)
              for lo,hi in zip((0,)+STATIONS, STATIONS+(radius,))]
    assert sum(counts)==len(points) and min(counts)>0
    # Allow for the chord error on the inside of the faceted outer wall.
    # Six radial tanks at 60 degree intervals. Adjacent inner corners
    # are separated across the sector bisector, and the hex has a flat
    # perpendicular to each tank. All distances here are cold geometry.
    clear = {'tank_to_tank':tank.START-COS*tank.WIDTH,
             'tank_to_channel':tank.START-CHANNEL/2,
             'tank_to_sector':(GAP-tank.WIDTH)/2,
             'outer_wall':(radius-WALL)*math.cos(math.pi/1152)-max(math.hypot(*p) for p in points)-OD/2,
             'side_wall':min(min(y,COS*x-y/2) for x,y in points)-GAP/2-WALL-OD/2,
             'partition':min(abs(s-t) for s in rows for t in STATIONS)-(OD+PARTITION)/2}
    boundary = {ij for ij in published_sites()
                if math.hypot(*point(*ij))+OD/2 > radius-WALL}
    assert boundary == MOVES.keys()
    assert all(sum(ij) > DIVIDERS[-1] for ij in (*MOVES,*MOVES.values()))
    assert min(clear.values())>0 and GAP > CHANNEL/math.sqrt(3)
    return dict(tubes_by_region=counts, minimum_clearances_m=clear, tube_od_m=OD,
                bore_m=BORE, pitch_metres=PITCH, bores_per_sector_per_layer=len(points),
                total_aligned_passages=COUNT, sector_gap_m=GAP, centre_hex_flats_m=CHANNEL,
                divider_stations_m=STATIONS, first_row_offset_m=EDGE, source_rows=ROWS,
                relocations=[dict(source_ij=k, working_ij=v) for k,v in MOVES.items()])
