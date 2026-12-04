import manifold3d as m, numpy as np, trimesh, sys
L,W,T=144.0,22.0,7.0
PITCH=97.9      # box screw centers (caliper)
SLOT=3.0        # +/- slot travel
HOLE=4.6        # 8-32 clearance
CENTER=13.0     # center clearance hole (nipple / wires)
R=3.0
def rrect(l,w,h,r):
    c=m.CrossSection.square([l-2*r,w-2*r],center=True).offset(r,m.JoinType.Round,circular_segments=64)
    return c
cs=rrect(L,W,T,R)
def slot(x):
    return m.CrossSection.square([2*SLOT,HOLE],center=True).translate([x,0])+ \
      m.CrossSection.circle(HOLE/2,64).translate([x-SLOT,0])+m.CrossSection.circle(HOLE/2,64).translate([x+SLOT,0])
holes=slot(-PITCH/2)+slot(PITCH/2)+m.CrossSection.circle(CENTER/2,96)
body=(cs-holes).extrude(T)
mesh=body.to_mesh()
t=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts)
t.export(sys.argv[1]); print(t.bounds, t.is_watertight, t.volume)
