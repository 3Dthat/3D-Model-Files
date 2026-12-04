# Ceiling light bracket spacer v2 - matches Jason's crossbar (100.13 mm long), measured from photos.
# Frame: crossbar viewed from its collar side (the side facing the box), x right, y up.
# The spacer face at z=0 touches the crossbar; pockets there clear the dimples and bump strip.
# Exported flipped (pockets up) for printing.
import manifold3d as m, trimesh, numpy as np, sys
L,W,T=100.0,22.0,7.0; R=3.0
SLOT_W=5.2; SLOT_C=(23.0,44.4)          # slot end-radius centres from middle (box screws, 8-32)
LIGHT_D=4.8                              # light-screw clearance (8-32) - screws pass through
LIGHT=[(34.3,6.2),(44.5,5.9),(-34.8,-6.5),(-45.1,-6.7)]
COLLAR_D=14.5                            # raised collar 12.6 OD x 3.2
GND=(14.3,0.0); GND_D=8.5                # ground screw thread 4.4 proud
DIMPLES=[(11.2,5.9),(17.3,6.0)]; DIMPLE_D=5.5
STRIP=(5.0,23.0,-9.0,-3.2)               # bump strip x0,x1,y0,y1
POCKET=1.5
C=m.CrossSection
def circ(d,x,y): return C.circle(d/2,64).translate([x,y])
def slot(xa,xb,y,w): return C.square([abs(xb-xa),w],center=True).translate([(xa+xb)/2,y])+circ(w,xa,y)+circ(w,xb,y)
body=C.square([L-2*R,W-2*R],center=True).offset(R,m.JoinType.Round,circular_segments=64)
through=slot(-SLOT_C[1],-SLOT_C[0],0,SLOT_W)+slot(SLOT_C[0],SLOT_C[1],0,SLOT_W)+circ(COLLAR_D,0,0)+circ(GND_D,*GND)
for x,y in LIGHT: through=through+circ(LIGHT_D,x,y)
pock=C.square([STRIP[1]-STRIP[0]-2,STRIP[3]-STRIP[2]-2],center=True).offset(1,m.JoinType.Round,circular_segments=32).translate([(STRIP[0]+STRIP[1])/2,(STRIP[2]+STRIP[3])/2])
for x,y in DIMPLES: pock=pock+circ(DIMPLE_D,x,y)
solid=(body-through).extrude(T)-pock.extrude(POCKET).translate([0,0,-0.01])
mm=solid.to_mesh(); t=trimesh.Trimesh(mm.vert_properties[:,:3],mm.tri_verts)
t.apply_transform(trimesh.transformations.rotation_matrix(np.pi,[1,0,0])); t.apply_translation([0,0,T])
t.export(sys.argv[1]); print(t.bounds.tolist(),t.is_watertight)
