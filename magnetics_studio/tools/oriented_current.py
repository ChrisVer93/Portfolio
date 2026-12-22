"""QA-only controlled axial tetrahedral orientations with genuine fixed-current DCsolves."""
import math  #: Measure finite physical geometry and signed current normalisation defects.
from itertools import permutations  #: Retain six complete Freudenthal tetrahedra per physical brick.
from engine.dc_conduction import solve_tagged_dc  #: Genuinely solve each new scalar current-source mesh.
from engine.current_flux import reconstruct_current  #: Reuse the unchanged conservative reconstruction without imposing current symmetry.
from engine.closed_loop import _integrate  #: Refresh full finite-source field and moment diagnostics.
from engine.mesh import tetra_geometry,cross,sub  #: Measure actual physical cell volumes and boundary areas.
from engine.project import number  #: Preserve strict finite signed physical controls.
from tools.rectangular_loop import controls,audit_current  #: Retain existing SI bounds and independently check all current traces.
from tools.source_refinement import source_geometry,current_norms  #: Verify complete source volume/bounds/count and full quadratic norms.
from tools.loop_domain import fingerprint  #: Bind exact independently solved pilot and accepted source snapshots.
import numpy as np  #: Evaluate actual polar-current reflection and complete affine quadratic norms.
from tools.volume_current_projection import cell_metric  #: Use exact physical RT0 covariance for reflection differences without centroid-only estimates.


def reflection_audit(source):  #: Compare actual fields only when the complete mesh is exactly invariant under physical zreflection.
    current_norms(source);nodes=source['mesh']['nodes_m'];cells=source['mesh']['tetrahedra'];keys=[tuple(sorted(tuple(nodes[v]) for v in c)) for c in cells];lookup={key:i for i,key in enumerate(keys)};partners=[]  #: Require complete finite current arrays and bind every physical cell independently of labels.
    for key in keys:  #: Locate the exact reflected physical tetrahedron without interpolating between different source spaces.
        other=tuple(sorted((p[0],p[1],-p[2]) for p in key))  #: Reflect geometry in metres while keeping the same electrical cut and physical drive.
        if other not in lookup:return dict(mesh_invariant=False,relative_raw_current_defect=None,relative_conservative_current_defect=None)  #: Mark incompatible spaces explicitly rather than mistake a nearest-cell difference for symmetry error.
        partners.append(lookup[other])  #: Preserve a complete exact reflected-cell bijection.
    raw=np.asarray(source['current_density_A_m2']);rec=source['conservative_current'];vectors=np.asarray(rec['current_density_at_cell_centroid_A_m2']);div=np.asarray(rec['divergence_A_m3']);sign=np.asarray([1.,1.,-1.]);a=[];b=[];den_a=[];den_b=[]  #: Treat electric current as a polar vector and retain full affine divergence terms.
    for i,other in enumerate(partners):  #: Integrate the physical reflected-field discrepancy over every actual cell.
        volume,center,basis,mass,variance,g=cell_metric([nodes[v] for v in cells[i]]);dr=raw[other]-sign*raw[i];dj=vectors[other]-sign*vectors[i];dd=(div[other]-div[i])/3;a.append(volume*float(dr@dr));b.append(volume*(float(dj@dj)+dd*dd*variance));den_a.append(volume*float(raw[i]@raw[i]));den_b.append(volume*(float(vectors[i]@vectors[i])+div[i]**2*variance/9))  #: Include exact affine covariance and normalise by each full numerical current norm, not an unknown exact current.
    return dict(mesh_invariant=True,relative_raw_current_defect=math.sqrt(math.fsum(a)/math.fsum(den_a)),relative_conservative_current_defect=math.sqrt(math.fsum(b)/math.fsum(den_b)),scope='Discrete polar-vector reflection consistency; not total-current or magnetic accuracy')  #: Distinguish a genuine whole-field symmetry check from the known-zero continuum axial component.


def orientation_geometry(source):  #: Prove complete physical surfaces and unchanged cell shape for each controlled orientation.
    proof=source_geometry(source);nodes=source['mesh']['nodes_m'];length=source['input']['length_m'];thickness=source['input']['thickness_m'];areas={};quality=[]  #: Keep actual volume/current checks before comparing geometric diagnostics.
    for name,faces in source['mesh']['boundary_triangles'].items():  #: Inspect every real electrode or insulating boundary independently of stored face currents.
        terms=[]  #: Accumulate actual physical triangular surface areas in m2.
        for face in faces:  #: Reject internal cracks and displaced terminals that a volume total could conceal.
            points=[nodes[v] for v in face];outer=any(all(p[d]==sign*2*length for p in points) for d in (0,1) for sign in (-1,1));inner=any(all(p[d]==sign*length and abs(p[1-d])<=length for p in points) for d in (0,1) for sign in (-1,1));cap=any(all(p[2]==sign*thickness/2 for p in points) for sign in (-1,1));cut=all(p[1]==0 and p[0]>=length for p in points)  #: Classify exact outer/inner walls, finite thickness caps and the single right-arm coincident voltage cut.
            if (name=='insulated' and not (outer or inner or cap)) or (name in ('high','low') and not cut):raise ValueError('Internal crack or moved physical boundary')  #: Refuse an unintended insulating interface or changed terminal location.
            normal=cross(sub(points[1],points[0]),sub(points[2],points[0]));terms.append(math.sqrt(sum(x*x for x in normal))/2)  #: Integrate each true affine face area instead of trusting a stored success label.
        areas[name]=math.fsum(terms)  #: Retain complete separate terminal and wall inventories.
    expected=dict(high=length*thickness,low=length*thickness,insulated=24*length*thickness+24*length*length)  #: Independently count both drive caps, inner/outer perimeters and two complete annular thickness caps.
    if set(areas)!=set(expected) or max(abs(areas[k]/expected[k]-1) for k in expected)>1e-10:raise ValueError('Physical surface area changed')  #: Require unchanged complete physical boundaries before comparing orientation effects.
    for cell in source['mesh']['tetrahedra']:  #: Measure every actual tetrahedron independently of solved currents.
        p=[nodes[v] for v in cell];volume=tetra_geometry(p)[0];edges=[math.dist(p[i],p[j]) for i in range(4) for j in range(i)];quality.append(max(edges)**3/volume)  #: Use longest-edge-cubed/volume as a dimensionless shape diagnostic; local reflections preserve all edge lengths and volumes.
    return dict(proof,boundary_area_m2=areas,expected_boundary_area_m2=expected,shape_min=min(quality),shape_max=max(quality),shape_sum=math.fsum(quality),scope='Fixed n/m orientation comparison; shape metric is not a current-error estimate')  #: Preserve reproducible physical geometry evidence without a source-accuracy claim.


def solve_oriented_source(n=2,axial=2,voltage=.001,*,pattern='mirror',length=.01,thickness=.002,sigma=58e6):  #: Solve the complete same physical rectangular loop with independent thickness subdivision.
    length,thickness,sigma,voltage=controls(n,length,thickness,sigma,voltage)  #: Preserve signed physical SI controls and original1/2/4in-plane mesh bounds.
    if type(axial) is not int or axial not in (1,2,4):raise ValueError('Use1,2,4axial source cells')  #: Bound this QA source mesh to at most4608tetrahedra without raising native magnetic budgets.
    if pattern not in ('uniform','reverse','mirror','alternating') or (pattern in ('mirror','alternating') and axial==1):raise ValueError('Use supported axial pattern; mirror/alternating need2or4slabs')  #: Reject unsupported orientation controls before building physical copper.
    nodes=[];lookup={};cells=[]  #: Build detached actual source topology rather than rescaling old saved currents.
    def node(q,side):  #: Keep two electrical labels only across the actual coincident right-arm voltage-jump seam.
        key=(*q,side if q[1]==0 and q[0]>=n else 0)  #: Weld every other shared physical source vertex.
        if key not in lookup:lookup[key]=len(nodes);nodes.append((length*q[0]/n,length*q[1]/n,thickness*(q[2]/axial-.5)))  #: Add genuinely resolved axial copper coordinates in metres.
        return lookup[key]  #: Preserve exact shared node identities on each cut side.
    for i in range(-2*n,2*n):  #: Include all four physical return arms and their sharp bends.
        for j in range(-2*n,2*n):  #: Retain the same finite outer square and open inner square.
            if -n<=i<n and -n<=j<n:continue  #: Exclude only the physical air hole.
            for k in range(axial):  #: Subdivide physical thickness independently of the in-plane source grid.
                direction=-1 if pattern=='reverse' or (pattern=='mirror' and k>=axial//2) or (pattern=='alternating' and k%2) else 1  #: Reflect each selected slab locally in z while retaining conforming horizontal face diagonals.
                for order in permutations(range(3)):  #: Cover each complete physical brick by the original Freudenthal tetrahedra.
                    q=[i,j,k if direction==1 else k+1];cell=[node(tuple(q),1 if j>=0 else -1)]  #: Start the physical cell with explicit upper/lower seam identity.
                    for axis in order:q[axis]+=direction if axis==2 else 1;cell.append(node(tuple(q),1 if j>=0 else -1))  #: Preserve conforming shared faces and complete source volume.
                    cells.append(cell)  #: Retain every actual current-carrying tetrahedron.
    high={v for q,v in lookup.items() if q[3]==1};low={v for q,v in lookup.items() if q[3]==-1};pairs=[[v,lookup[(*q[:3],-1)]] for q,v in lookup.items() if q[3]==1]  #: Pair every exactly coincident terminal-cut node through the full refined thickness.
    source=solve_tagged_dc(nodes,cells,high,low,sigma,voltage,linear_solver='scipy-direct');source['conservative_current']=reconstruct_current(source,periodic_pairs=pairs)  #: Genuinely solve Ohmic conduction and reconstruct the physical closed circulation with unchanged kernels.
    source.update(format='magnetics-studio.rectangular-loop-source/1',input=dict(n=n,axial_cells=axial,axial_pattern=pattern,length_m=length,thickness_m=thickness,conductivity_S_m=sigma,voltage_V=voltage,probes_m=[[0.,0.,0.],[0.,0.,length],[.3*length,.2*length,.8*length]]),excitation='Voltage jump on an exactly coincident seam; complete finite rectangular copper return')  #: Record the independently resolved axial source mesh without advertising a matched native magnetic frame.
    source['closure_audit']=audit_current(source);field,integrals=_integrate(source,source['input']['probes_m'],None);source.update(magnetic_field=field,source_integrals=integrals);orientation_geometry(source)  #: Verify actual affine face/cell/seam fluxes and retain complete original point/moment diagnostics.
    return source  #: Return a new physically solved source, not a rewritten historical or manually scaled result.


def fixed_oriented_source(n,axial,pattern,target_current_A):  #: Hold solved cut current fixed through a genuine second voltage-driven conduction solve.
    target=number(target_current_A,'Target cut current [A]',-1e4,1e4)  #: Retain signed finite physical circulation with the existing strict scalar validation.
    if target==0:raise ValueError('Use a nonzero fixed cut current')  #: Avoid undefined voltage/current resistance and relative normalisation.
    pilot=solve_oriented_source(n,axial,pattern=pattern);current=pilot['terminal_current_into_conductor_A']['high'];voltage=pilot['input']['voltage_V']*target/current;accepted=solve_oriented_source(n,axial,voltage,pattern=pattern);actual=accepted['terminal_current_into_conductor_A']['high'];defect=abs(actual-target)/abs(target)  #: Use linear conductivity only to choose a new drive, then actually solve all potential/current/reconstruction arrays again.
    if not math.isfinite(defect) or defect>1e-9 or abs(accepted['resistance_ohm']/pilot['resistance_ohm']-1)>1e-9:raise ValueError('Actual fixed-current solve failed linear normalisation')  #: Reject failed solved current or a changed physical resistance rather than silently rescaling fields.
    return pilot,accepted,dict(target_current_A=target,actual_current_A=actual,relative_current_defect=defect,pilot_source_sha256=fingerprint(pilot),accepted_source_sha256=fingerprint(accepted),pilot_voltage_V=pilot['input']['voltage_V'],accepted_voltage_V=voltage,geometry=orientation_geometry(accepted),current_norms=current_norms(accepted),method='Two genuine DC/RT0 solves; adjusted physical voltage, no saved-array rescaling')  #: Bind exact complete sources, actual excitation and independent geometry/current/norm checks to the normalised observation.
