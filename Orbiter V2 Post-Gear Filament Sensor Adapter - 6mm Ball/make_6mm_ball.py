import sys
from OCP.STEPControl import STEPControl_Reader, STEPControl_Writer, STEPControl_AsIs
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut, BRepAlgoAPI_Fuse
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
from OCP.gp import gp_Ax2,gp_Pnt,gp_Dir
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.BRepCheck import BRepCheck_Analyzer
src,out_step,out_stl,drop=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4])
r=STEPControl_Reader(); r.ReadFile(src); r.TransferRoots(); s=r.OneShape()
def vol(x):
    p=GProp_GProps(); BRepGProp.VolumeProperties_s(x,p); return p.Mass()
print("orig vol",vol(s)); V0=vol(s)
BX,BY,ZC=-95.34191592285006,-9.306771549551163,52.48368255501737
ZB=44.1308567915453
Y0,Y1=-6.707503818362404,-2.506391113742873
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
def bop(cls,a,b):
    op=cls(a,b); return op.Shape()
bore=BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(BX,BY+0.25,ZB),gp_Dir(0,0,1)),3.15,ZC-ZB).Shape()
s=bop(BRepAlgoAPI_Cut,s,bore); print('bore dv',V0-vol(s))
# 2) switch pin holes lowered by `drop` so switch keeps same actuation relative to ball bottom
if drop:
    for px in (-97.884,-104.384):
        pz=39.715
        fill=BRepPrimAPI_MakeBox(gp_Pnt(px-1.3,Y0,pz-1.3),gp_Pnt(px+1.3,Y1,pz+1.3)).Shape()
        s=bop(BRepAlgoAPI_Fuse,s,fill)
    for px in (-97.884,-104.384):
        hole=BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(px,-7.0,39.715-drop),gp_Dir(0,1,0)),0.96,5.0).Shape()
        s=bop(BRepAlgoAPI_Cut,s,hole)
try:
    u=ShapeUpgrade_UnifySameDomain(s,True,True,True); u.Build(); s=u.Shape()
except Exception as ex: print('unify skipped',ex)
print("valid",BRepCheck_Analyzer(s).IsValid(),"new vol",vol(s))
w=STEPControl_Writer(); w.Transfer(s,STEPControl_AsIs); w.Write(out_step)
BRepMesh_IncrementalMesh(s,0.01,False,0.1,True); sw=StlAPI_Writer(); sw.ASCIIMode=False; sw.Write(s,out_stl)
