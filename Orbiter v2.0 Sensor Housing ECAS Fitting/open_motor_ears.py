import sys
from OCP.STEPControl import STEPControl_Reader, STEPControl_Writer, STEPControl_AsIs
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut, BRepAlgoAPI_Common
from OCP.gp import gp_Ax2,gp_Pnt,gp_Dir
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
src=sys.argv[1]; R=float(sys.argv[2])
r=STEPControl_Reader(); r.ReadFile(src); r.TransferRoots(); s=r.OneShape()
def vol(x):
    p=GProp_GProps(); BRepGProp.VolumeProperties_s(x,p); return p.Mass()
Y0=float(sys.argv[5]) if len(sys.argv)>5 else 3.0
cyl=lambda rr,y0=None: BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(-6.311,(Y0 if y0 is None else y0),-40.569),gp_Dir(0,1,0)),rr,30).Shape()
for y0 in (2.5,3.0,3.27,3.4): print("material inside r18.29 from y",y0,vol(BRepAlgoAPI_Common(s,cyl(18.29,y0)).Shape()))
if len(sys.argv)>3:
    V0=vol(s); s=BRepAlgoAPI_Cut(s,cyl(R)).Shape(); print("removed",V0-vol(s),"valid",BRepCheck_Analyzer(s).IsValid())
    w=STEPControl_Writer(); w.Transfer(s,STEPControl_AsIs); w.Write(sys.argv[3])
    BRepMesh_IncrementalMesh(s,0.01,False,0.1,True); sw=StlAPI_Writer(); sw.ASCIIMode=False; sw.Write(s,sys.argv[4])
