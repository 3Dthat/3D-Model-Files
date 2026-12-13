import sys
from OCP.STEPControl import STEPControl_Reader, STEPControl_Writer, STEPControl_AsIs
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.gp import gp_Pnt
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
src,out_step,out_stl,d=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4])
r=STEPControl_Reader(); r.ReadFile(src); r.TransferRoots(); s=r.OneShape()
def vol(x):
    p=GProp_GProps(); BRepGProp.VolumeProperties_s(x,p); return p.Mass()
V0=vol(s); Y0,Y1=18.7,19.0+d
for a,b in (((-32,Y0,-58),(-20.5,Y1,-46.0)),((8.5,Y0,-36),(18,Y1,-23.0))):
    s=BRepAlgoAPI_Cut(s,BRepPrimAPI_MakeBox(gp_Pnt(*a),gp_Pnt(*b)).Shape()).Shape()
print("removed",V0-vol(s),"valid",BRepCheck_Analyzer(s).IsValid())
w=STEPControl_Writer(); w.Transfer(s,STEPControl_AsIs); w.Write(out_step)
BRepMesh_IncrementalMesh(s,0.01,False,0.1,True); sw=StlAPI_Writer(); sw.ASCIIMode=False; sw.Write(s,out_stl)
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID
e=TopExp_Explorer(s,TopAbs_SOLID); n=0
while e.More(): n+=1; e.Next()
print("solids",n)
