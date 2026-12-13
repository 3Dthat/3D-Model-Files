import sys
from OCP.STEPControl import STEPControl_Reader, STEPControl_Writer, STEPControl_AsIs
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder, BRepPrimAPI_MakeBox
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut, BRepAlgoAPI_Fuse
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
from OCP.gp import gp_Ax2,gp_Pnt,gp_Dir
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.BRepCheck import BRepCheck_Analyzer
src,out_step,out_stl,R,drop=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5])
r=STEPControl_Reader(); r.ReadFile(src); r.TransferRoots(); s=r.OneShape()
def vol(x):
    p=GProp_GProps(); BRepGProp.VolumeProperties_s(x,p); return p.Mass()
V0=vol(s)
BX,FY,BZ,YE=0.999,2.147234292103,6.8,10.5
s=BRepAlgoAPI_Cut(s,BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(BX,FY,BZ),gp_Dir(0,1,0)),R,YE-FY).Shape()).Shape()
print("bore dv",V0-vol(s))
if drop:
    for px,py in ((-1.543,14.916),(-8.043,14.915)):
        s=BRepAlgoAPI_Fuse(s,BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(px,py,0.0),gp_Dir(0,0,1)),1.0,4.2).Shape()).Shape()
    for px,py in ((-1.543,14.916),(-8.043,14.915)):
        s=BRepAlgoAPI_Cut(s,BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(px,py+drop,-1),gp_Dir(0,0,1)),0.96,6.2).Shape()).Shape()
try:
    u=ShapeUpgrade_UnifySameDomain(s,True,True,True); u.Build(); s=u.Shape()
except Exception as ex: print('unify skipped',ex)
print("valid",BRepCheck_Analyzer(s).IsValid(),"dv",V0-vol(s))
w=STEPControl_Writer(); w.Transfer(s,STEPControl_AsIs); w.Write(out_step)
BRepMesh_IncrementalMesh(s,0.01,False,0.1,True); sw=StlAPI_Writer(); sw.ASCIIMode=False; sw.Write(s,out_stl)
