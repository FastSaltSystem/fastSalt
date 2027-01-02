"""Geometry for the optional in-plenum reservoir bottom connections."""
import math
import bpy
from mathutils import Vector
from textual_graphics.perforated import perforated_prism, perforated_profile
from textual_graphics.reactor_checks import closed_mesh

# Coordinates in the local vertical plane of one fixed absorber tank.
# Pair: radial drop, lower traverse, upper traverse (m).
ROUTES = {'centre': (3.00, .881, 4.835), 'outer': (2.74, .987, 4.940)}
BASE = 1.05


def replace_mesh(obj, temp):
    closed_mesh(temp)
    temp.data.materials.append(obj.active_material)
    obj.data = temp.data
    bpy.data.objects.remove(temp, do_unlink=True)


def socket_mesh(b, obj, ports):
    """A single tank envelope with two gas sockets above and salt sockets below."""
    # Retain the offset origin of the prior cropped tank.
    x, _, z = obj.location
    # Socket depth is independent of the envelope width. Older studies load
    # meshes with no custom width property, so use the original local extents.
    half = max(abs(v.co.y) for v in obj.data.vertices)
    assert half > .023
    outline = tuple((a-x, y) for a,y in ((.1,-half),(2.2,-half),(2.2,half),(.1,half)))
    verts, faces, corners = [], [], []
    for h, depth, typ, radius in [(BASE,.04,'b',.023),(4.70,-.04,'a',.0105)]:
        holes = tuple((ports[p,typ]-x,0.,radius) for p in ROUTES)
        pts, tris, edges = perforated_profile(outline, holes, 32)
        n = len(verts)
        verts.extend((a,y,h-z) for a,y in pts)
        faces.extend(tuple(n+i for i in tri) for tri in tris)
        corners.append([n+min(range(len(pts)), key=lambda i: math.dist(pts[i],pt)) for pt in outline])
        lower = {}
        for i,j in edges:
            if n+i in corners[-1]:
                continue
            for k in (i,j):
                if k not in lower:
                    lower[k] = len(verts)
                    verts.append((*pts[k], h+depth-z))
            faces.append((n+i,n+j,lower[j],lower[i]))
        for a,y,r in holes:
            circle = [k for k in lower if abs(math.dist(pts[k],(a,y))-r)<1e-5]
            assert len(circle)==32
            faces.append(tuple(lower[k] for k in sorted(circle,key=lambda k: math.atan2(pts[k][1]-y,pts[k][0]-a))))
    low, high = corners
    faces.extend((low[j-1],low[j],high[j],high[j-1]) for j in range(4))
    replace_mesh(obj,b.mesh('socket_envelope',obj.parent,verts,faces,None))


def divided_mesh(b, obj, ports):
    """One continuous steel body. Two cavities share one full-height partition."""
    import tank_dimensions as t
    top = obj['tank_top_z']
    chambers = t.CHAMBERS
    x, _, z = obj.location
    verts, faces = [], []
    def rectangle(lo, hi, w):
        return ((lo-x,-w),(hi-x,-w),(hi-x,w),(lo-x,w))

    def surface(outline, holes, height):
        points, triangles, _ = perforated_profile(outline, tuple(holes), 32)
        offset = len(verts)
        verts.extend((a,y,height-z) for a,y in points)
        faces.extend(tuple(offset+i for i in tri) for tri in triangles)
        def index(point):
            j = min(range(len(points)),key=lambda i:math.dist(points[i],point))
            assert math.dist(points[j],point)<1e-6
            return offset+j
        corners = [index(pt) for pt in outline]
        rings = [[index((a+r*math.cos(k*math.tau/32),r*math.sin(k*math.tau/32)))
                  for k in range(32)] for a,_,r in holes]
        return corners, rings

    def connect(a, b):
        assert len(a)==len(b)
        faces.extend((a[j-1],a[j],b[j],b[j-1]) for j in range(len(a)))

    boundaries = []
    for height, direction, kind, r in [(BASE,1,'b',.023),(top,-1,'a',.0105)]:
        bores = [(ports[pair,kind]-x,0.,r) for pair in chambers]
        outside, rings = surface(rectangle(t.START,t.END,t.WIDTH/2),bores,height)
        corners = [outside]
        for k,(pair,(lo,hi)) in enumerate(chambers.items()):
            assert lo+r < ports[pair,kind] < hi-r
            inner, ring = surface(rectangle(lo,hi,t.INNER_HALF),[bores[k]],height+direction*t.WALL)
            connect(rings[k],ring[0])
            corners.append(inner)
        boundaries.append(corners)
    for bottom, top in zip(*boundaries):
        connect(bottom,top)
    replace_mesh(obj,b.mesh('divided_body',obj.parent,verts,faces,None))


def tank_assembly(b, d, i, ports):
    """Generate the same three solids for the core view and installed absorber."""
    import tank_dimensions as t
    low, top, high = d['core_z'], d['top_reflector_z'], d['hot_plenum_z']
    outside = d['reflector_radius']
    assert math.isclose(t.END,d['core_radius'])
    for local, key in [(low,'absorber_bottom_z_m'),(top,'absorber_top_z_m'),(high,'plenum_floor_z_m')]:
        assert math.isclose(local+t.GEOMETRY['reactor_origin_z_m'],t.GEOMETRY[key])
    root = b.assembly(f'reactor.absorber_{i}', 'Absorber tanks', angle=(i-1)*60)
    # Keep the original mesh origin so existing bottom feed checks stay local.
    body = b.box('rectangular_tank',root,(t.END-t.START,t.WIDTH,top-low),
                 ((t.START+t.END)/2,0,2.725),'absorber')
    body['tank_top_z'] = top
    body['envelope_width_m'] = t.WIDTH
    divided_mesh(b,body,ports)
    block = b.box('radial_reflector',root,(outside-t.END,t.WIDTH,high-low),
                  ((t.END+outside)/2,0,(low+high)/2),'reflector')
    half = t.WIDTH/2
    outline = [(t.START,-half),(t.END,-half),(t.END,half),(t.START,half)]
    radius = t.GEOMETRY['reflector_gas_hole_diameter_m']/2
    assert radius > t.GEOMETRY['gas_tube_od_m']/2
    holes = [(ports[pair,'a'],0,radius) for pair in t.CHAMBERS]
    cap = perforated_prism(b,'top_reflector',root,outline,holes,top,high,'top_reflector',segments=48)
    closed_mesh(cap)
    assert cap['through_hole_count'] == 2
    for piece in (block,cap):
        piece['attachment'] = body.name
    return body, block, cap


def prepare(b, objects, root, i, *, divided=False):
    tank = objects[f'reactor.absorber_{i}.rectangular_tank']
    if divided:
        assert 'tank_top_z' in tank  # tank_assembly already formed the socket bores
    else:
        ports = {(pair,kind): objects[root.name+'.'+pair+'_'+kind]['connection_point'][0]
                 for pair in ROUTES for kind in ('a','b')}
        socket_mesh(b, tank, ports)
    # Show local penetrations in the two fixed braces and the strip between
    # the moving separator edges. No change to core or reflector dimensions.
    holes = [(x,0,.033) for x,_,_ in ROUTES.values()]
    for level in ('middle','top'):
        obj = objects[f'reactor.separator_supports.absorber_{i}_{level}']
        dx,dy,dz = obj.dimensions*.5
        replace_mesh(obj,perforated_prism(b,'ports',obj.parent,
                     [(-dx,-dy),(dx,-dy),(dx,dy),(-dx,dy)],
                     [(x-2.705,y,r) for x,y,r in holes],-dz,dz,None,segments=32))
    # The lower traverse passes through an open recess in the bottom brace.
    obj = objects[f'reactor.separator_supports.absorber_{i}_bottom']
    yz = [(-.08,-.1),(.08,-.1),(.08,.1),(.035,.1),(.035,-.006),
          (-.035,-.006),(-.035,.1),(-.08,.1)]
    verts = [(x,y,z) for x in (-.505,.505) for y,z in yz]
    faces = [(k,(k+1)%8,(k+1)%8+8,k+8) for k in range(8)]
    faces.extend([tuple(range(8)),tuple(range(8,16))])
    replace_mesh(obj,b.mesh('recess',obj.parent,verts,faces,None))
    if f'reactor.sector_{i}.separator' in objects:
        sep = objects[f'reactor.sector_{i}.separator']
        sep.data = sep.data.copy()
        for v in sep.data.vertices:
            for normal in (Vector((0,1,0)),Vector((math.sqrt(3)/2,-.5,0))):
                distance = v.co.dot(normal)
                if distance < .01:
                    v.co += normal*(.042-distance)
        sep.data.update()
        closed_mesh(sep)
    strip = perforated_prism(b,'fixed_strip',root,
        [(2.20,-.040),(3.199,-.040),(3.199,.040),(2.20,.040)],
        holes,4.66,4.70,'rim',segments=32)
    closed_mesh(strip)
    strip['scope'] = 'Illustrative clearance at separator joint. Seal and strength unassessed.'
    return tank,strip


def route(pair,x):
    down,low,high = ROUTES[pair]
    return [(x,0,BASE),(x,0,low),(down,0,low),(down,0,high)], high


def verify(lines):
    for tube,reservoir,tank in lines:
        start = tank.matrix_world.inverted() @ (tube.matrix_world @ Vector(tube['connection_point']))
        end = reservoir.matrix_world.inverted() @ (tube.matrix_world @ Vector(tube['termination']))
        assert abs(start.z+1.675)<1e-5 and abs(start.y)<1e-5
        assert not tank.ray_cast(start-Vector((0,0,.01)), Vector((0,0,1)),distance=.035)[0]
        assert (end-Vector((.125,0,.017))).length<1e-5
        assert abs(tube['outside_diameter']-.050)<1e-6
    assert len(lines)==len({res.name for _,res,_ in lines})==12
    assert len({(tank.name,tube['pair']) for tube,_,tank in lines})==12
