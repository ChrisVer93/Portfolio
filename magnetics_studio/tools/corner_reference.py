"""Analytical re-entrant magnetic corner and independent smooth energy integrals."""
import math  #: Evaluate the exact polar harmonic and independently refined scalar reference integrals.


def point(y,z,length_m=1.,flux_scale_T=1.):  #: Return exact Ax,By,Bz away from the singular edge in the270degree L-shaped cross-section.
    if not all(math.isfinite(v) for v in (y,z,length_m,flux_scale_T)) or length_m<=0 or y>0 and z<0:raise ValueError('Point outside declared corner domain or invalid units')  #: Refuse the excluded quadrant and undefined physical controls.
    radius=math.hypot(y,z)/length_m;theta=math.atan2(-(y+z),z-y)+3*math.pi/4;alpha=2/3  #: Place the angular branch cut in the excluded quadrant rather than on an essential boundary ray.
    if radius==0:raise ValueError('B is singular at the re-entrant edge')  #: Do not invent a finite field peak at the analytically unbounded edge.
    return flux_scale_T*length_m*radius**alpha*math.sin(alpha*theta),flux_scale_T*alpha*radius**(alpha-1)*math.cos((alpha-1)*theta),-flux_scale_T*alpha*radius**(alpha-1)*math.sin((alpha-1)*theta)  #: Differentiate Ax analytically with By=dAx/dz and Bz=-dAx/dy in tesla.


def simpson(function,a,b,n):  #: Integrate a smooth one-dimensional reference through explicit independent uniform panels.
    if type(n) is not int or n<2 or n%2:raise ValueError('Simpson needs a positive even panel count')  #: Refuse malformed reference resolutions before numerical evaluation.
    h=(b-a)/n;return h/3*math.fsum((function(a),function(b),*( (4 if i%2 else 2)*function(a+i*h) for i in range(1,n))))  #: Use compensated summation with the standard endpoint and odd/even Simpson weights.


def energy_reference(reluctivity=1.,length_m=1.,flux_scale_T=1.):  #: Calculate the finite physical energy without integrating the singular radial density numerically.
    if not all(math.isfinite(v) for v in (reluctivity,length_m,flux_scale_T)) or min(reluctivity,length_m)<=0:raise ValueError('Require finite positive material and length')  #: Keep SI scaling and squared field amplitude well-defined.
    values=[reluctivity*flux_scale_T**2*length_m**3*simpson(lambda t:math.cos(t)**(-4/3),0.,math.pi/4,n) for n in (1024,2048,4096)]  #: Integrate radius analytically: W=nu*q²*L³ times integral_0^(pi/4)sec(theta)^(4/3)dtheta.
    return dict(energy_J=values[-1],panel_counts=[1024,2048,4096],energy_levels_J=values,relative_last_change=abs(values[-1]-values[-2])/max(abs(values[-1]),1e-30),certified_interval=False)  #: Expose actual smooth-reference refinement without calling empirical differences rigorous interval bounds.


def boundary_cross_reference(n=2048):  #: Independently check twice the unit energy through smooth outer-boundary Green integrals.
    def value(t,side):  #: Evaluate Ax times its outward normal derivative on one far boundary segment.
        y,z,ny,nz={'left':(-1.,t,-1.,0.),'right':(1.,t,1.,0.),'bottom':(t,-1.,0.,-1.),'top':(t,1.,0.,1.)}[side];a,by,bz=point(y,z);return a*(-ny*bz+nz*by)  #: Express dAx/dn through the independently differentiated magnetic field.
    return math.fsum(simpson(lambda t:value(t,side),a,b,n) for side,a,b in [('left',-1.,1.),('right',0.,1.),('bottom',-1.,0.),('top',-1.,1.)])  #: Sum all four far segments; zero wedge potential and normal-only end potential contribute nothing.
