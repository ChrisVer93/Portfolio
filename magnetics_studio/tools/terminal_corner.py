"""Bounded finite-terminal DC singularity study; development QA, not a magnetic source."""
import math  #: Evaluate SI magnitudes and finite-radius probe positions without native dependencies.
from itertools import permutations  #: Split each structured prism into the six conforming Freudenthal tetrahedra.
from engine.dc_conduction import solve_tagged_dc  #: Exercise the original application scalar conduction formulation unchanged.
from engine.project import number  #: Reuse strict finite SI input validation before optional native imports.


def parameters(n,shape,partial,length,thickness,sigma,voltage):  #: Validate physical geometry and fixed resource controls before constructing any mesh.
    if type(n) is not int or n not in (4,8,16,32):raise ValueError('Use n=4,8,16,32')  #: Bound the application study to at most30720 tetrahedra and reject booleans.
    if shape not in ('bend','bar') or type(partial) is not bool:raise ValueError('Use bar/bend and a boolean contact flag')  #: Keep geometry and contact choices explicit.
    return number(length,'Length [m]',1e-4,1),number(thickness,'Thickness [m]',1e-5,1),number(sigma,'Conductivity [S/m]',1e-3,1e9),number(voltage,'Voltage [V]',-1e4,1e4)  #: Validate positive dimensions/conductivity and signed finite drive in the existing SI convention.


def solve_corner(n=8,shape='bend',partial=False,length=.01,thickness=.002,sigma=58e6,voltage=.001):  #: Solve a real two-terminal homogeneous conductor on a fitted three-dimensional mesh.
    length,thickness,sigma,voltage=parameters(n,shape,partial,length,thickness,sigma,voltage);nodes=[];index={};tets=[]  #: Detach every study mesh and retain validated physical values.
    def node(q):  #: Create only conductor-owned vertices, avoiding isolated nodes in the removed upper-left quadrant.
        if q not in index:index[q]=len(nodes);nodes.append((length*(-2+q[0]/n),length*(-1+q[1]/n),thickness*q[2]))  #: Map integer lattice coordinates to exact SI extrusion coordinates.
        return index[q]  #: Reuse each interface vertex so adjacent tetrahedra remain conforming.
    for i in range(3*n):  #: Cover the horizontal extent from minus2L to plusL.
        for j in range(3*n if shape=='bend' else n):  #: Extend the vertical arm only in the explicitly selected bend model.
            if j>=n and i<2*n:continue  #: Remove the upper-left rectangle to retain a270degree reentrant corner at the origin.
            for order in permutations(range(3)):  #: Use a shared body diagonal and consistent face triangulation in every prism.
                q=[i,j,0];tet=[node(tuple(q))]  #: Start each tetrahedron at the prism's minimum lattice vertex.
                for axis in order:q[axis]+=1;tet.append(node(tuple(q)))  #: Traverse three successive coordinate edges to form one of the six nondegenerate tetrahedra.
                tets.append(tet)  #: Preserve complete fitted cell connectivity for independent inspection and exports.
    high={v for q,v in index.items() if q[0]==0 and (not partial or n//4<=q[1]<=3*n//4)}  #: Fit full or central-half high-voltage contact exactly to lattice vertices.
    low={v for q,v in index.items() if (q[1]==3*n if shape=='bend' else q[0]==3*n)}  #: Place the zero-potential cap at the vertical arm end or straight-bar end.
    result=solve_tagged_dc(nodes,tets,high,low,sigma,voltage,linear_solver='scipy-direct');fields=result['current_density_A_m2'];magnitudes=[math.sqrt(sum(x*x for x in v)) for v in fields]  #: Run the original solver and compute raw constitutive P1 current magnitudes in A/m2.
    centres=[tuple(sum(nodes[v][a] for v in tet)/4 for a in range(3)) for tet in tets]  #: Locate every reported cell value at its actual physical tetrahedron centroid.
    bend=[m for m,c in zip(magnitudes,centres) if math.hypot(c[0],c[1])<length/4]  #: Separate near-bend observations from contact-edge peaks.
    contact=[m for m,c in zip(magnitudes,centres) if min(math.hypot(c[0]+2*length,c[1]+f*length) for f in (.25,.75))<length/4] if partial else []  #: Measure the two sharp partial-contact junction neighborhoods with a fixed physical radius.
    result.update(input=dict(n=n,shape=shape,partial=partial,length_m=length,thickness_m=thickness,conductivity_S_m=sigma,voltage_V=voltage),metrics=dict(max_cell_J_A_m2=max(magnitudes),max_bend_J_A_m2=max(bend,default=None),max_contact_J_A_m2=max(contact,default=None),peak_centroid_m=centres[magnitudes.index(max(magnitudes))],relative_axial_J_norm=math.sqrt(sum(v[2]**2 for v in fields)/sum(m*m for m in magnitudes)) if any(magnitudes) else None),source_is_magnetically_closed=False)  #: Retain exact physical provenance, singularity metrics and the explicit absence of an external magnetic return path.
    return result  #: Deliver complete mesh, boundary tags, signed potentials/currents, Joule power and solver diagnostics without rewriting application fields.


def reference_2d(shape='bend',partial=False,length=.01,thickness=.002,sigma=58e6,voltage=.001,h=None,order=3):  #: Assemble an independent planar higher-order scalar FEM reference for the same extrusion.
    length,thickness,sigma,voltage=parameters(4,shape,partial,length,thickness,sigma,voltage);h=number(length/16 if h is None else h,'Reference h [m]',length/32,length)  #: Validate reference geometry, SI units and a bounded mesh-size range before native imports.
    if type(order) is not int or order not in (2,3):raise ValueError('Reference order must be2 or3')  #: Reject unsupported polynomial orders without native allocation.
    from netgen.geom2d import SplineGeometry  #: Use a separately generated planar mesh rather than the application's structured tetrahedra.
    from ngsolve import Mesh,H1,GridFunction,BilinearForm,grad,dx,Integrate,InnerProduct  #: Bind the optional independent scalar finite-element assembly and integration primitives.
    polygon=[(-2,-1),(1,-1),(1,2),(0,2),(0,0),(-2,0)] if shape=='bend' else [(-2,-1),(1,-1),(1,0),(-2,0)]  #: Define the same counterclockwise conductor boundary with its sharp reentrant corner.
    if partial:polygon.extend([(-2,-.25),(-2,-.75)])  #: Split the high-cap edge at the exact two Dirichlet/Neumann contact junctions.
    geo=SplineGeometry();points=[geo.AppendPoint(length*x,length*y) for x,y in polygon]  #: Construct all independent reference vertices in metres.
    for i,(x,y) in enumerate(polygon):  #: Assign physical boundary conditions to every oriented polygon segment.
        xx,yy=polygon[(i+1)%len(polygon)];high=x==xx==-2 and (not partial or min(y,yy)==-.75 and max(y,yy)==-.25);low=y==yy==2 if shape=='bend' else x==xx==1  #: Identify high contact and zero cap by geometry, keeping all other edges insulating.
        geo.Append(['line',points[i],points[(i+1)%len(points)]],bc='high' if high else 'low' if low else 'wall')  #: Retain native boundary identities on the independently meshed polygon.
    mesh=Mesh(geo.GenerateMesh(maxh=h));space=H1(mesh,order=order,dirichlet='high|low')  #: Use genuine quadratic/cubic H1 trial spaces with exact equipotential caps.
    if space.ndof>60000:raise ValueError('Independent scalar reference exceeds60000DOFs')  #: Bound QA reference resources separately from unchanged production HCurl limits.
    u,v=space.TnT();a=BilinearForm(space);a+=InnerProduct(grad(u),grad(v))*dx;a.Assemble();phi=GridFunction(space);phi.Set(1,definedon=mesh.Boundaries('high'));highlift=GridFunction(space);highlift.vec.data=phi.vec  #: Assemble unit-conductivity Laplace stiffness and a high-cap unit-voltage lift.
    phi.vec.data+=a.mat.Inverse(space.FreeDofs(),inverse='sparsecholesky')*(-a.mat*phi.vec);lowlift=GridFunction(space);lowlift.Set(1,definedon=mesh.Boundaries('low'))  #: Solve the independent free correction and retain a separate low-terminal reaction test function.
    conductance=sigma*thickness*Integrate(InnerProduct(grad(phi),grad(highlift)),mesh);back=sigma*thickness*Integrate(InnerProduct(grad(phi),grad(lowlift)),mesh);power=sigma*thickness*Integrate(InnerProduct(grad(phi),grad(phi)),mesh)  #: Compute thickness-scaled terminal reactions and volume Joule work independently.
    if conductance<=0 or max(abs(conductance+back),abs(power-conductance))/conductance>1e-9:raise RuntimeError('Independent reference terminal/power check failed')  #: Refuse native results with nonphysical conductance or failed conservation.
    probes=[]  #: Retain finite interior vector observations rather than evaluating a mathematical edge singularity.
    for rho in (.04,.08,.16):  #: Use the same explicit dimensionless distances for coarse/fine reference comparisons.
        points=[('bend',length*rho/math.sqrt(2),-length*rho/math.sqrt(2))] if shape=='bend' else []  #: Sample a fixed ray inside the reentrant material wedge.
        if partial:points.append(('contact',-2*length+length*rho,-.75*length))  #: Approach the lower partial-contact junction along a finite interior normal.
        for name,x,y in points:  #: Bind every reference vector to its physical point and edge family.
            g=grad(phi)(mesh(x,y));j=[-sigma*voltage*g[a] for a in range(2)];probes.append(dict(edge=name,rho=rho,point_m=[x,y],J_A_m2=j,magnitude_A_m2=math.hypot(*j)))  #: Evaluate actual native gradients with signed SI current scaling.
    return dict(order=order,h_m=h,ndof=space.ndof,resistance_ohm=1/conductance,relative_current_imbalance=abs(conductance+back)/conductance,relative_power_error=abs(power-conductance)/conductance,probes=probes,reference='independent planar numerical H1 extrusion; not an exact or commercial reference')  #: Preserve reference applicability and measured residuals without claiming a rigorous error bound.
