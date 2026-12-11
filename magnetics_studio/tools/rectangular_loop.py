"""Explicit finite rectangular return loop and checked source-to-native-field frame; QA only."""
import copy,math  #: Detach all physical sources and compute finite SI norms without hidden shared state.
from collections import Counter  #: Recover the exact magnetic-domain exterior from tetrahedral face incidence.
from itertools import permutations,combinations  #: Preserve the common Freudenthal cells and independently evaluate every RT0 face trace.
from engine.dc_conduction import solve_tagged_dc  #: Reuse the existing physical scalar conduction PDE and terminal reactions.
from engine.current_flux import reconstruct_current  #: Enforce existing conservative shared-face currents and an explicit coincident voltage-cut circulation.
from engine.closed_loop import _integrate  #: Reuse the generic full-volume RT0 Biot-Savart integration only after independent closure validation.
from engine.mesh import tetra_geometry,cross,dot,sub  #: Evaluate actual physical volumes, oriented faces and weak source geometry.
from engine.project import number  #: Apply existing strict finite SI input validation before allocating numerical meshes.


def controls(n,length,thickness,sigma,voltage):  #: Restrict this sharp rectangular-loop source study to explicit finite physical inputs and bounded source meshes.
    if type(n) is not int or n not in (1,2,4):raise ValueError('Use n=1,2,4')  #: Reject ambiguous booleans and source meshes outside the declared1152tet cap.
    return number(length,'L [m]',1e-4,1),number(thickness,'T [m]',1e-5,1),number(sigma,'Conductivity [S/m]',1e-3,1e9),number(voltage,'Voltage jump [V]',-1e4,1e4)  #: Retain signed finite impressed voltage and positive dimensions/conductivity in SI units.


def solve_source(n=2,length=.01,thickness=.002,sigma=58e6,voltage=.001):  #: Solve a complete finite copper square annulus with an explicit geometric return.
    length,thickness,sigma,voltage=controls(n,length,thickness,sigma,voltage);nodes=[];lookup={};cells=[]  #: Create a detached source occupying [-2L,2L]^2 minus the open square hole [-L,L]^2.
    def node(q,side):  #: Preserve distinct terminal identities only on the single physical voltage-jump seam.
        key=(*q,side if q[1]==0 and q[0]>=n else 0)  #: Duplicate right-arm y=0 cut vertices while welding every other physical source vertex.
        if key not in lookup:lookup[key]=len(nodes);nodes.append((length*q[0]/n,length*q[1]/n,thickness*(q[2]-.5)))  #: Map exact logical coordinates to finite3D copper points in metres.
        return lookup[key]  #: Reuse every shared face vertex on each side of the seam.
    for i in range(-2*n,2*n):  #: Cover the entire outer square rather than attaching an implicit line return.
        for j in range(-2*n,2*n):  #: Include all four conductor arms and their sharp interior bends.
            if -n<=i<n and -n<=j<n:continue  #: Retain the true finite square air hole.
            for order in permutations(range(3)):  #: Use the same six conforming tetrahedra on every physical prism.
                q=[i,j,0];tet=[node(tuple(q),1 if j>=0 else -1)]  #: Give upper/lower cells distinct coincident cut identities.
                for axis in order:q[axis]+=1;tet.append(node(tuple(q),1 if j>=0 else -1))  #: Traverse the common body diagonal without changing the physical source geometry.
                cells.append(tet)  #: Preserve all physical tetrahedra and their source identities.
    high={v for q,v in lookup.items() if q[3]==1};low={v for q,v in lookup.items() if q[3]==-1};pairs=[[v,lookup[(*q[:3],-1)]] for q,v in lookup.items() if q[3]==1]  #: Explicitly pair complete conforming high/low cut caps at exactly coincident positions.
    source=solve_tagged_dc(nodes,cells,high,low,sigma,voltage,linear_solver='scipy-direct');source['conservative_current']=reconstruct_current(source,periodic_pairs=pairs)  #: Solve actual Ohmic current and close the cut using the original constrained RT0 circulation reconstruction.
    source.update(format='magnetics-studio.rectangular-loop-source/1',input=dict(n=n,length_m=length,thickness_m=thickness,conductivity_S_m=sigma,voltage_V=voltage,probes_m=[[0.,0.,0.],[0.,0.,length],[.3*length,.2*length,.8*length]]),excitation='Voltage jump on an exactly coincident seam; complete finite rectangular copper return')  #: Record the distinct closed physical model rather than relabelling the earlier open partial-contact source.
    source['closure_audit']=audit_current(source);field,integrals=_integrate(source,source['input']['probes_m'],None);source.update(magnetic_field=field,source_integrals=integrals)  #: Independently audit actual RT0 traces before generic nonsingular full-source Biot-Savart quadrature.
    return source  #: Return complete source geometry, scalar fields, conservative currents, closure proof and finite-source field observations.


def audit_current(source):  #: Re-evaluate actual affine RT0 traces independently of stored projection success labels.
    if source.get('format')!='magnetics-studio.rectangular-loop-source/1' or 'periodic_closure' not in source.get('conservative_current',{}):raise ValueError('An open terminal source has no complete rectangular return')  #: Refuse the S019 open model and any source without an explicitly paired physical seam.
    mesh=source['mesh'];nodes=mesh['nodes_m'];cells=mesh['tetrahedra'];rec=source['conservative_current'];fields=rec['current_density_at_cell_centroid_A_m2'];div=rec['divergence_A_m3'];owners={};tags={tuple(sorted(f)):k for k,faces in mesh['boundary_triangles'].items() for f in faces}  #: Bind every vector/normal evaluation to the actual source cells and boundary triangles.
    if len(fields)!=len(cells) or len(div)!=len(cells) or any(len(v)!=3 or any(not math.isfinite(x) for x in v) for v in fields) or any(not math.isfinite(x) for x in div):raise ValueError('Require complete finite RT0 current arrays')  #: Reject missing or nonfinite current data before accepting conservation.
    if set(mesh['boundary_triangles'])!={'high','low','insulated'} or any(type(x) not in (int,float) or not math.isfinite(x) for x in source['terminal_current_into_conductor_A'].values()):raise ValueError('Require finite signed currents and exact boundary groups')  #: Reject nonfinite current normalization and ambiguous physical boundary ownership before magnetic transfer.
    pairs=rec['periodic_closure']['node_pairs'];mapping=dict(pairs);high={v for f in mesh['boundary_triangles']['high'] for v in f};low={v for f in mesh['boundary_triangles']['low'] for v in f}  #: Reconstruct seam coverage directly from physical terminal ownership.
    if len(mapping)!=len(pairs) or set(mapping)!=high or set(mapping.values())!=low or len(set(mapping.values()))!=len(mapping) or any(nodes[a]!=nodes[b] for a,b in pairs):raise ValueError('Require complete exactly coincident bijective cut pairs')  #: Reject gaps, duplicate closure or a hidden external lead.
    for t,cell in enumerate(cells):  #: Recover all local outward faces without trusting the reconstruction's face arrays.
        for omitted in cell:owners.setdefault(tuple(sorted(v for v in cell if v!=omitted)),[]).append((t,omitted))  #: Retain the opposite vertex needed to orient each physical outward normal.
    if {f for f,own in owners.items() if len(own)==1}!=set(tags):raise ValueError('Boundary tags must cover the exact conductor exterior')  #: Independently reject missing or extra physical boundary faces.
    sums=[0.]*len(cells);boundary_flux={};jump=wall=0.  #: Accumulate independent cell balances, interior normal jumps and insulated-wall leakage in amperes.
    for face,adjacent in owners.items():  #: Evaluate the affine source on every actual triangular face.
        if not 1<=len(adjacent)<=2:raise ValueError('Nonmanifold current source')  #: Refuse invalid physical topology before a magnetic solve.
        a,b,c=[nodes[v] for v in face];normal=tuple(x/2 for x in cross(sub(b,a),sub(c,a)));center=[sum(nodes[v][d] for v in face)/3 for d in range(3)];flux=[]  #: Compute the physical face area vector and exact affine integration point.
        for t,omitted in adjacent:  #: Use each side's own RT0 field and outward normal on shared faces.
            outward=normal if dot(normal,sub(nodes[omitted],a))<0 else tuple(-x for x in normal);cellcenter=[sum(nodes[v][d] for v in cells[t])/4 for d in range(3)];j=[fields[t][d]+div[t]*(center[d]-cellcenter[d])/3 for d in range(3)];q=dot(j,outward);flux.append(q);sums[t]+=q  #: Integrate the exact affine normal trace without using stored projected face currents.
        if len(adjacent)==2:jump=max(jump,abs(sum(flux)))  #: Test physical continuity across every interior source face.
        else:  #: Check the complete conductor exterior and the two sides of its explicit excitation cut.
            if face not in tags:raise ValueError('Missing source boundary ownership')  #: Reject an undeclared exterior face.
            boundary_flux[face]=flux[0]  #: Retain signed outward cut flux for independent seam and circulation checks.
            if tags[face]=='insulated':wall=max(wall,abs(flux[0]))  #: Require zero physical normal current on all insulated walls.
    seam=max(abs(boundary_flux[tuple(sorted(f))]+boundary_flux[tuple(sorted(mapping[v] for v in f))]) for f in mesh['boundary_triangles']['high'])  #: Compare opposite outward traces on each exactly matching cut triangle.
    current=source['terminal_current_into_conductor_A']['high'];cut=-math.fsum(boundary_flux[tuple(sorted(f))] for f in mesh['boundary_triangles']['high']);scale=max(abs(current),1e-30);defect=max(max(map(abs,sums)),jump,wall,seam,abs(cut-current))/scale  #: Independently compare cell, face, wall, seam and signed circulation balances to the solved current.
    if defect>1e-8:raise ValueError('Independent RT0 source conservation failed')  #: Never conceal an incompatible current with a magnetic gauge constraint.
    return dict(relative_max_defect=defect,relative_cell_defect=max(map(abs,sums))/scale,relative_interior_jump=jump/scale,relative_wall_leakage=wall/scale,relative_seam_jump=seam/scale,cut_current_A=cut)  #: Retain all independent physical-source checks rather than a single projection status flag.


def fit_frame(source,extent=.08):  #: Bind every complete finite-current tetrahedron to an exact copper cell in a filled magnetic air box.
    audit_current(source);source=copy.deepcopy(source);spec=source['input'];n=spec['n'];length,thickness,_,_=controls(n,spec['length_m'],spec['thickness_m'],spec['conductivity_S_m'],spec['voltage_V']);extent=number(extent,'Air half extent [m]',3*max(length,thickness),2)  #: Reject an open or corrupted source before detaching it and validating the bounded exterior domain.
    coordinates=[-extent]+[length*q/n for q in range(-2*n,2*n+1)]+[extent];zs=[-extent,-max(length,thickness),-thickness/2,thickness/2,max(length,thickness),extent];nodes=[(x,y,z) for z in zs for y in coordinates for x in coordinates];ids={p:i for i,p in enumerate(nodes)};width=len(coordinates);lookup={};elements=[];tags=[];faces=Counter()  #: Build a complete simply connected box including the copper hole and both axial air slabs.
    for t,cell in enumerate(source['mesh']['tetrahedra']):  #: Bind source cells by every exact physical vertex, welding only coincident cut identities.
        try:key=tuple(sorted(ids[tuple(source['mesh']['nodes_m'][v])] for v in cell))  #: Require exact coordinate equality rather than nearest-cell/source interpolation.
        except KeyError as error:raise ValueError('Changed source vertex cannot bind to magnetic mesh') from error  #: Reject moved or unsupported copper geometry transactionally.
        if key in lookup:raise ValueError('Duplicate physical source cell')  #: Forbid double ownership of a magnetic copper tetrahedron.
        lookup[key]=t  #: Preserve the original current-cell identity for native affine interpolation.
    def vertex(q):return q[0]+width*(q[1]+width*q[2])  #: Use one explicit logical-to-physical node identity throughout the magnetic box.
    for k in range(len(zs)-1):  #: Resolve near-source axial air on both sides while retaining the exact copper slab and complete outer air.
        for j in range(width-1):  #: Cover the whole y extent including the square hole.
            for i in range(width-1):  #: Cover the whole x extent without deleting conductor-return regions.
                for order in permutations(range(3)):  #: Preserve the source's exact six-tetrahedron subdivision on all copper prisms.
                    q=[i,j,k];cell=[vertex(q)]  #: Start one magnetic tetrahedron at its logical minimum corner.
                    for axis in order:q[axis]+=1;cell.append(vertex(q))  #: Retain the full source-compatible Freudenthal physical vertex set.
                    elements.append(cell);tags.append(lookup.get(tuple(sorted(cell)),-1));faces.update(tuple(sorted(f)) for f in combinations(cell,3))  #: Assign original current exactly once and leave every other magnetic cell as zero-current air.
    if sorted(t for t in tags if t>=0)!=list(range(len(source['mesh']['tetrahedra']))) or any(c>2 for c in faces.values()):raise ValueError('Incomplete source-cell coverage or nonmanifold magnetic mesh')  #: Refuse omitted/duplicate copper or an invalid magnetic domain before native assembly.
    return dict(format='magnetics-studio.loop-transfer/1',input=dict(air_half_extent_m=extent),source=source,mesh=dict(nodes=nodes,elements=elements,copper_source_cell=tags,boundary_faces=[f for f,c in faces.items() if c==1]))  #: Deliver a detached checked frame to the existing mixed-gauge native solver, with explicit finite-box boundary scope.


def cubature(source,order):  #: Independently integrate the same complete finite RT0 current using tensor Gauss-Duffy tetrahedral quadrature.
    if type(order) is not int or order not in (3,5):raise ValueError('Use independent cubature order3 or5')  #: Bound the125point-per-cell reference work explicitly.
    audit_current(source)  #: Require a complete physically closed current before any independent free-space field comparison.
    import numpy as np  #: Evaluate physical tetrahedral quadrature and vector Biot-Savart kernels without reusing the production four-point rule.
    from numpy.polynomial.legendre import leggauss  #: Obtain independent one-dimensional Gauss nodes/weights for the Duffy map.
    x,w=leggauss(order);x=(x+1)/2;w=w/2;rule=[];weights=[]  #: Map each tensor axis to the unit interval with its correct integration weights.
    for i,u in enumerate(x):  #: Apply the first nested simplex coordinate and its quadratic Jacobian factor.
        for j,v in enumerate(x):  #: Apply the second coordinate and its linear Jacobian factor.
            for k,t in enumerate(x):rule.append([1-u,u*(1-v),u*v*(1-t),u*v*t]);weights.append(6*w[i]*w[j]*w[k]*u*u*v)  #: Convert the unit cube to barycentric tetrahedron points with weights normalised to physical volume.
    points=np.asarray(source['mesh']['nodes_m'])[source['mesh']['tetrahedra']];centers=points.mean(axis=1);volumes=np.asarray([tetra_geometry(p)[0] for p in points]);q=np.einsum('qi,tij->tqj',np.asarray(rule),points);rec=source['conservative_current'];values=np.asarray(rec['current_density_at_cell_centroid_A_m2'])[:,None,:]+np.asarray(rec['divergence_A_m3'])[:,None,None]*(q-centers[:,None,:])/3  #: Evaluate the same exact affine physical current on independently mapped quadrature points.
    fields=[]  #: Preserve finite free-space probe order and full signed vectors.
    for probe in source['input']['probes_m']:  #: Use only the fixed nonsingular hole/above-loop observations supported by this source model.
        delta=np.asarray(probe)-q;fields.append((1e-7*np.sum(np.cross(values,delta)*volumes[:,None,None]*np.asarray(weights)[None,:,None]/np.linalg.norm(delta,axis=2)[:,:,None]**3,axis=(0,1))).tolist())  #: Integrate mu0/(4pi) times J cross displacement over displacement cubed in tesla.
    return dict(order=order,weights_sum=float(sum(weights)),B_T=fields,scope='Independent numerical same-source free-space cubature; no certified near-copper error bound')  #: Record actual cubature observations without calling them an exact or commercial solution.
