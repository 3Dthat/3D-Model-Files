import sys
from OCP.STEPControl import STEPControl_Reader, STEPControl_Writer, STEPControl_AsIs
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakePrism, BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common, BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.gp import gp_Pnt, gp_Vec, gp_Trsf, gp_Ax2, gp_Dir
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.GeomAbs import GeomAbs_Plane
from OCP.TopoDS import TopoDS
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
src,out_step,out_stl,d,RH=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5])
YS=19.25
r=STEPControl_Reader(); r.ReadFile(src); r.TransferRoots(); s=r.OneShape()
def vol(x):
    p=GProp_GProps(); BRepGProp.VolumeProperties_s(x,p); return p.Mass()
V0=vol(s)
front=BRepAlgoAPI_Common(s,BRepPrimAPI_MakeBox(gp_Pnt(-50,-20,-80),gp_Pnt(50,YS,20)).Shape()).Shape()
back=BRepAlgoAPI_Common(s,BRepPrimAPI_MakeBox(gp_Pnt(-50,YS,-80),gp_Pnt(50,40,20)).Shape()).Shape()
t=gp_Trsf(); t.SetTranslation(gp_Vec(0,d,0)); back=BRepBuilderAPI_Transform(back,t,True).Shape()
res=front
e=TopExp_Explorer(front,TopAbs_FACE); n=0
while e.More():
    f=TopoDS.Face(e.Current()); a=BRepAdaptor_Surface(f)
    if a.GetType()==GeomAbs_Plane and abs(abs(a.Plane().Axis().Direction().Y())-1)<1e-9 and abs(a.Plane().Location().Y()-YS)<1e-6:
        res=BRepAlgoAPI_Fuse(res,BRepPrimAPI_MakePrism(f,gp_Vec(0,d,0)).Shape()).Shape(); n+=1
    e.Next()
res=BRepAlgoAPI_Fuse(res,back).Shape()
print("cap faces",n,"dv",vol(res)-V0,"expected",d*431.5)
# enlarge ear screw holes
for x,z in ((-25.314,-51.546),(12.631,-29.638)):
    res=BRepAlgoAPI_Cut(res,BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,18.0,z),gp_Dir(0,1,0)),RH,6+d).Shape()).Shape()
try:
    u=ShapeUpgrade_UnifySameDomain(res,True,True,True); u.Build(); res=u.Shape()
except Exception as ex: print("unify skipped",ex)
print("valid",BRepCheck_Analyzer(res).IsValid(),"final dv",vol(res)-V0)
w=STEPControl_Writer(); w.Transfer(res,STEPControl_AsIs); w.Write(out_step)
BRepMesh_IncrementalMesh(res,0.01,False,0.1,True); sw=StlAPI_Writer(); sw.ASCIIMode=False; sw.Write(res,out_stl)
