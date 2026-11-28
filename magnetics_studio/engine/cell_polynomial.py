"""Portable discontinuous tetrahedral B reconstruction; no native dependency."""
import math  #: Reject nonfinite native samples and measure actual reconstruction discrepancies.


def indices(degree):  #: Define a stable complete tetrahedral Lagrange lattice shared with the viewer.
    if type(degree) is not int or degree not in (2,3):raise ValueError('Cell polynomial degree must be2or3')  #: Bound schema complexity to the qualified native orders.
    return [(a,b,c,degree-a-b-c) for a in range(degree+1) for b in range(degree-a+1) for c in range(degree-a-b+1)]  #: Include every nonnegative four-index tuple of the selected total degree exactly once.


def weights(degree, barycentric):  #: Evaluate interpolation functions on the interior half-size tetrahedron's coordinates.
    coordinates=[2*x-.25 for x in barycentric];out=[]  #: Undo the half-size mapping about the original cell centroid without mixing neighboring cells.
    for alpha in indices(degree):  #: Retain the exact same lattice order as the exported sample rows.
        value=1.0  #: Start the tensor product of four univariate falling-factorial factors.
        for count,x in zip(alpha,coordinates):  #: Use original local vertex ordering for all four barycentric coordinates.
            for j in range(count):value*=((degree*x-j)/(j+1))  #: Form the simplex nodal Lagrange basis including extrapolation to the actual cell boundary.
        out.append(value)  #: Preserve all signed basis values without clamping or smoothing.
    return out  #: Return dimensionless interpolation weights.


def evaluate(degree, values, barycentric):  #: Reconstruct the local three-component physical vector in tesla.
    return [sum(w*v[k] for w,v in zip(weights(degree,barycentric),values)) for k in range(3)]  #: Interpolate vector components before computing a magnitude.


def capture(degree, cells, nodes, sample):  #: Preserve the actual native polynomial independently inside every straight tetrahedron.
    lattice=indices(degree);rows=[];maximum=0.0  #: Bound sample count and accumulate independent reconstruction-check evidence.
    checks=[(.25,.25,.25,.25),(.7,.1,.1,.1),(.11,.27,.31,.31),(.01,.01,.01,.97)]  #: Check points distinct from fitting nodes, including near-face/vertex behavior.
    for cell in cells:  #: Never average separate traces across a source or material interface.
        def at(bary):return list(sample([sum(nodes[v][k]*bary[j] for j,v in enumerate(cell)) for k in range(3)]))  #: Map an interior barycentric point to its actual SI position and evaluate the native field.
        values=[at([.125+.5*a/degree for a in alpha]) for alpha in lattice]  #: Sample only strictly interior points so native point location cannot choose an adjacent cell trace.
        if any(len(v)!=3 or any(not math.isfinite(x) for x in v) for v in values):raise ValueError('Invalid native cell polynomial samples')  #: Reject malformed/nonfinite reconstruction data before publishing a result.
        scale=max((math.dist(v,(0,0,0)) for v in values),default=0)  #: Normalize checks to the local sampled vector scale rather than a possibly vanishing component.
        for bary in checks:  #: Compare genuine native evaluations against the separately reconstructed local polynomial.
            truth=at(bary);error=math.dist(truth,evaluate(degree,values,bary))/max(scale,math.dist(truth,(0,0,0)),1e-30)  #: Record relative vector reconstruction error without claiming physical FEM accuracy.
            if not math.isfinite(error) or error>2e-8:raise ValueError('Native cell polynomial reconstruction check failed')  #: Fail closed if the native element field is not represented by the supported affine-cell polynomial.
            maximum=max(maximum,error)  #: Retain the actual worst checked cell/point discrepancy.
        rows.append(values)  #: Keep source/material discontinuities and actual cell ordering intact.
    return dict(format='magnetics.cell-B-polynomial/1',degree=degree,interior_shrink=.5,values_T=rows,check_points_per_cell=len(checks),maximum_checked_relative_error=maximum)  #: Export a portable local B polynomial and explicitly sampled validation evidence.
