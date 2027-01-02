"""Read the D-096 generator without importing Blender, solver packages or published results."""
from math import isfinite, pi
from pathlib import Path
from types import SimpleNamespace
import tomllib

DEFAULT_MODEL = Path(__file__).resolve().parents[3] / 'heat-transport/steam-generator/parameters.toml'


def _numbers(table):
    result = {}
    for key, value in table.items():
        if isinstance(value, dict):
            value = _numbers(value)
        else:
            entries = value if isinstance(value, list) else [value]
            if not entries or any(type(v) not in (int, float) or not isfinite(v) or
                                  (v <= 0 and key not in ('bank_x_m', 'bank_z_m', 'grade_z_m'))
                                  for v in entries):
                raise ValueError(f'Invalid steam generator input {key}')
            if isinstance(value, list):
                value = tuple(value)
        result[key] = value
    return SimpleNamespace(**result)


def load(path=DEFAULT_MODEL):
    root = Path(path).resolve().parents[2]
    return from_records(*(tomllib.loads(p.read_text()) for p in
                          (Path(path), root/'heat-transport/coolant-circuit/parameters.toml', root/'design/engineering/insulation.toml')))


def from_records(doc, coolant, insulation):
    if doc['schema_version'] != 1 or doc['revision'] != 'D-096' or coolant['schema_version'] != 3:
        raise ValueError('Expected D-096 steam generator schema 1 and coolant schema 3')
    sg = _numbers({k: v for k, v in doc.items() if isinstance(v, dict)})
    b, t, s, c, h, f = sg.bundle, sg.tube, sg.salt, sg.crossover, sg.header, sg.cover
    sec, ref = sg.secondary, sg.reference
    gallery = coolant['gallery']
    pairs = list(gallery['circuits'].values())
    if len(pairs) != 3 or any(len(p['units']) != 2 for p in pairs):
        raise ValueError('The installed gallery requires three generator pairs')
    sg.per_loop = len(pairs[0]['units'])
    sg.banks = len(pairs) * sg.per_loop
    duty = coolant['cases']['normal']['generator_duty']
    if duty['unit'] != 'MW' or not 0 < duty['value'] < float('inf'):
        raise ValueError('Expected positive generator duty in MW')
    sg.duty_W = duty['value'] * 1e6
    wool = insulation['generator']
    sg.end_m = (wool['end_wool_mm'] + wool['end_facings_total_mm']) / 1000
    sg.side_m = wool['side_wool_mm'] / 1000

    # The source sheets use a fixed stagger and cutting pattern. Refuse unsupported layouts.
    pattern = (b.modules, b.sections_per_module, b.salt_rows_per_side, b.salt_per_row,
               b.air_per_row, b.water_per_row, c.per_module, h.drops_per_size)
    if pattern != (10, 5, 8, 9, 4, 14, 3, 2) or any(type(x) is not int for x in
            (*pattern, b.bands, f.per_long_edge, f.extra_per_end, h.flange_bolts)):
        raise ValueError('Unsupported D-096 repetition or noninteger count')
    if not (t.id_mm < t.od_mm < t.hole_mm < t.sheet_pitch_mm and t.od_mm < t.pitch_mm and
            0 < t.inner_scale < 1 and len(t.oval_inner_mm) == len(t.oval_outer_mm) == 2 and
            all(i < o for i, o in zip(t.oval_inner_mm, t.oval_outer_mm))):
        raise ValueError('Invalid tube profile or drilling')
    if not (f.engagement_mm < f.blind_depth_mm < f.rim_mm and f.groove_depth_mm < f.seal_free_mm
            and f.length_mm < b.module_pitch_mm and f.width_mm < 2*s.upper_axis_mm
            and f.thread_mm == 18 and f.per_long_edge*2 + f.extra_per_end*2 == 64):
        raise ValueError('Check cover dimensions and the supported 64 M18 fasteners')
    if not (c.bore_mm < c.od_mm and c.tap_id_mm < c.tap_od_mm and c.gas_id_mm < c.gas_od_mm
            and h.drop_id_mm < h.drop_od_mm and c.bend_radius_mm < s.upper_axis_mm
            and 2*max(s.upper_wall_mm, s.lower_wall_mm) < s.shell_od_mm):
        raise ValueError('Invalid salt manifold, gas tube or crossover size')
    if sg.thermal.water_in_K >= sg.thermal.steam_out_K:
        raise ValueError('Check secondary temperatures')

    t.row_mm = 2*t.pitch_mm
    b.sections = b.modules*b.sections_per_module
    b.water_rows = b.salt_rows_per_side+1
    b.rows = b.sections*b.salt_rows_per_side
    b.pitch_m = round(b.water_rows*t.row_mm/1000, 9)
    b.module_m = round(b.pitch_m*b.sections_per_module, 9)
    b.active_m = round(b.pitch_m*b.sections, 9)
    b.step_m = b.module_pitch_mm/1000
    b.half_m = b.modules*b.module_pitch_mm/2000
    frame = sg.frame
    if 2*frame.post_wall_mm >= frame.post_width_mm or 2*frame.flange_mm >= frame.depth_mm:
        raise ValueError('Check plenum post and beam walls')
    frame.stations = (-frame.outer_post_m,-3*b.step_m,-b.step_m,b.step_m,3*b.step_m,frame.outer_post_m)
    b.extension_m = b.active_leg_m-ref.profile_leg_m
    b.cut_m = b.active_start_mm/1000 + ref.profile_leg_m/2
    b.parallel = b.rows*b.salt_per_row
    b.legs_per_module = 2*b.parallel//b.modules
    b.water_per_section = b.water_rows*b.water_per_row
    b.air_per_section = 2*b.salt_rows_per_side*b.air_per_row
    b.stations = tuple((i-(b.modules-1)/2)*b.step_m for i in range(b.modules))
    if b.module_m*1000 >= f.length_mm or b.extension_m < 0:
        raise ValueError('Check tube field length and source profile')
    s.radius_mm = s.shell_od_mm/2
    s.upper_m = (s.shell_od_mm-2*s.upper_wall_mm)/1000
    s.lower_m = (s.shell_od_mm-2*s.lower_wall_mm)/1000
    f.face_mm = f.neck_mm+f.rim_mm
    f.lift_mm = f.face_mm+f.thickness_mm
    c.count = b.modules*c.per_module
    c.span_m = s.upper_axis_mm*2/1000
    c.bore_m = c.bore_mm/1000
    c.axis_mm = s.upper_sheet_z_mm+f.lift_mm+s.radius_mm+c.straight_mm+c.bend_radius_mm
    c.gas_z_mm = c.axis_mm+c.od_mm/2+c.gas_clearance_mm
    h.bores = tuple(x/1000 for x in (gallery['branch_bore_mm'], *h.reduced_bores_mm))
    if len(h.bores)*h.drops_per_size != b.modules or any(a <= d for a,d in zip(h.bores,h.bores[1:])):
        raise ValueError('Expected one decreasing bore per pair of drops')
    h.half_m = h.length_mm/2000
    h.reducer_m = h.reducer_mm/1000
    h.land_m = (b.module_pitch_mm-h.reducer_mm)/2000
    h.first_m = h.half_m+b.stations[0]
    h.drop_m = h.drop_id_mm/1000
    h.rise_m = h.axis_z_mm/1000-s.lower_axis_z_mm/1000
    if min(h.land_m,h.first_m) <= 0 or h.bores[-1] <= h.drop_m:
        raise ValueError('Header length, reducer or drop does not fit')
    for service in (sec.water, sec.steam):
        service.radius_mm = sec.bore_mm/2+service.wall_mm
        service.sheet_m = service.sheet_mm/1000
        service.radius_m = service.radius_mm/1000
        if not service.inspection_id_mm < service.service_id_mm < service.service_od_mm:
            raise ValueError('Check secondary service and inspection bores')
    if not sec.inner_axis_mm < sec.outer_axis_mm or sec.inspection_offset_mm >= b.module_m*500:
        raise ValueError('Check manifold axes and inspection station')

    # Maintain the old volume and through-flow conventions separately from the installed crown.
    ref.rise_m = ref.tee_axis_z_m-s.upper_sheet_z_mm/1000
    ref.cross_m = c.span_m+2*(ref.rise_m-s.upper_m/2)
    ref.drop_m = h.rise_m+h.axis_x_mm/1000-s.lower_sheet_x_mm/1000-s.lower_m/2
    return sg


def header_runs(sg):
    """Straight lengths between conical reducers, in metres."""
    h, b = sg.header, sg.bundle
    cuts = [(b.stations[i-1]+b.stations[i])/2 for i in range(h.drops_per_size,b.modules,h.drops_per_size)]
    starts = [-h.half_m]+[v+h.reducer_m/2 for v in cuts]
    ends = [v-h.reducer_m/2 for v in cuts]+[h.half_m]
    return [end-start for start,end in zip(starts,ends)]


def header_segments(sg):
    """Flow share, bore, straight length and optional upstream bore at each drop."""
    h, b = sg.header, sg.bundle
    for i in range(b.modules):
        pos, within = divmod(i, h.drops_per_size)
        prev = h.bores[pos-1] if i and not within else None
        length = h.land_m if prev else b.step_m if i else h.first_m
        yield (b.modules-i)/b.modules, h.bores[pos], length, prev


def formed_outline(tube, n=48):
    """Outer saddle coordinates in mm, shared by Blender and the thermal study."""
    import numpy as np
    angle = np.arange(n)*2*pi/n
    unit = np.column_stack([np.cos(angle), np.sin(angle)])
    def blend(x, y, w):
        return np.minimum(x,y)-np.maximum(w-np.abs(x-y),0)**2/(4*w)
    lo, hi = np.zeros(n), np.full(n,20.)
    pitch = tube.pitch_mm
    top = tube.saddle_height_mm+(tube.row_mm-np.sqrt(3)*pitch)/2
    for _ in range(40):
        r = (lo+hi)/2
        x,y = np.abs(unit*r[:,None]).T
        h = pitch-np.sqrt(np.maximum(tube.saddle_radius_mm**2-(pitch/2-x)**2,0))
        high = blend(h,top,tube.top_blend_mm)
        inside = blend(tube.half_width_mm-x,high-y,tube.edge_blend_mm)>0
        lo,hi = np.where(inside,r,lo), np.where(inside,hi,r)
    return unit*lo[:,None]


def formed_section(tube):
    """Area in m², wetted perimeter in m and saddle contact arc in degrees."""
    import numpy as np
    v = formed_outline(tube)*(tube.inner_scale*.001)
    p = np.linalg.norm(np.roll(v,1,axis=0)-v,axis=1).sum()
    a = np.sum(v[:,0]*np.roll(v[:,1],-1)-v[:,1]*np.roll(v[:,0],-1))/2
    top = tube.saddle_height_mm+(tube.row_mm-np.sqrt(3)*tube.pitch_mm)/2
    arc = np.rad2deg(np.arccos((tube.pitch_mm-top+tube.top_blend_mm)/tube.saddle_radius_mm)
                     -np.arcsin((tube.pitch_mm/2-tube.half_width_mm+tube.edge_blend_mm)/tube.saddle_radius_mm))
    return float(a),p,arc


def leg_volume(sg, paths):
    """Extend the saved straight-support profiles and include both sheet bores."""
    from math import dist
    total = 0.
    for path in paths.values():
        for a,b in zip(path,path[1:]):
            total += dist(a[:2],b[:2])*(a[3]+b[3])/2e9
    extra = sg.bundle.extension_m*formed_section(sg.tube)[0]
    return total/len(paths)+extra+2*sg.salt.sheet_mm/1000*pi*(sg.tube.id_mm/1000)**2/4
