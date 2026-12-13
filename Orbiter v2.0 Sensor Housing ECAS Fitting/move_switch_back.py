import sys
from OCP.STEPControl import STEPControl_Reader, STEPControl_Writer, STEPControl_AsIs
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.GeomAbs import GeomAbs_Cylinder, GeomAbs_Plane
from OCP.TopoDS import TopoDS
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut, BRepAlgoAPI_Fuse
from OCP.gp import gp_Ax2,gp_Pnt,gp_Dir
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
src,out_step,out_stl,d=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4])
r=STEPControl_Reader(); r.ReadFile(src); r.TransferRoots(); s=r.OneShape()
def vol(x):
    p=GProp_GProps(); BRepGProp.VolumeProperties_s(x,p); return p.Mass()
V0=vol(s)
# find the two r=0.9 vertical switch pin holes and the cavity ceiling plane
pins=[]; zc=None; ztops=[]
e=TopExp_Explorer(s,TopAbs_FACE)
while e.More():
    a=BRepAdaptor_Surface(TopoDS.Face(e.Current()))
    if a.GetType()==GeomAbs_Cylinder and abs(a.Cylinder().Radius()-0.9)<1e-3 and abs(abs(a.Cylinder().Axis().Direction().Z())-1)<1e-6:
        l=a.Cylinder().Axis().Location(); pins.append((l.X(),l.Y()))
        from OCP.TopAbs import TopAbs_VERTEX
        from OCP.BRep import BRep_Tool
        ve=TopExp_Explorer(e.Current(),TopAbs_VERTEX)
        while ve.More():
            zz=BRep_Tool.Pnt_s(TopoDS.Vertex(ve.Current())).Z(); ztops.append(zz); ve.Next()
    e.Next()
pins=sorted(set((round(x,6),round(y,6)) for x,y in pins)); assert len(pins)==2, pins
ZC=-13.4650567; ZT=-8.0890567
# exact ceiling from face 373-ish: plane n=Z at ~-13.465 with large area
e=TopExp_Explorer(s,TopAbs_FACE)
while e.More():
    a=BRepAdaptor_Surface(TopoDS.Face(e.Current()))
    if a.GetType()==GeomAbs_Plane and abs(abs(a.Plane().Axis().Direction().Z())-1)<1e-9 and abs(a.Plane().Location().Z()+13.465)<0.01: ZC=a.Plane().Location().Z()
    e.Next()
ZT=max(ztops); print("pins",pins,"ceiling",ZC,"top",ZT,min(ztops))
for x,y in pins:
    s=BRepAlgoAPI_Fuse(s,BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,ZC),gp_Dir(0,0,1)),1.0,ZC*-1-8.0).Shape()).Shape()
print("after fill dv",vol(s)-V0)
for x,y in pins:
    s=BRepAlgoAPI_Cut(s,BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y+d,ZC-1.0),gp_Dir(0,0,1)),0.9,(ZT-(ZC-1.0))).Shape()).Shape()
# ZT from original hole top
try:
    u=ShapeUpgrade_UnifySameDomain(s,True,True,True); u.Build(); s=u.Shape()
except Exception as ex: print("unify skipped",ex)
print("valid",BRepCheck_Analyzer(s).IsValid(),"dv",vol(s)-V0)
w=STEPControl_Writer(); w.Transfer(s,STEPControl_AsIs); w.Write(out_step)
BRepMesh_IncrementalMesh(s,0.01,False,0.1,True); sw=StlAPI_Writer(); sw.ASCIIMode=False; sw.Write(s,out_stl)
