"""Positive Fourier energy reference for a fitted two-material current-carrying cube."""
import math  #: Evaluate the independent one-dimensional transmission solution and positive spectral tail.


def mode_data(k,contrast,split):  #: Solve -(a*w')'+a*k²*w=1 with w(0)=w(1)=0, continuous w and continuous a*w' at the fitted interface.
    a,b=1.,1./contrast;left,right=split,1.-split  #: Use dimensionless reluctivity a=nu/nu_reference on the two material intervals.
    t1,t2=math.tanh(k*left/2),math.tanh(k*right/2);q1,q2=math.exp(-2*k*left),math.exp(-2*k*right);coth1,coth2=(1+q1)/(1-q1),(1+q2)/(1-q2)  #: Keep large-mode hyperbolic evaluation finite without overflowing sinh or cosh.
    value=(t1+t2)/(k*k*(a*coth1+b*coth2));c1,c2=1/(a*k*k),1/(b*k*k)  #: Enforce exact flux continuity to determine the common interface potential.
    integral=c1*left+c2*right+((value-2*c1)*t1+(value-2*c2)*t2)/k  #: Integrate both exact hyperbolic interval solutions analytically.
    return dict(interface_value=value,integral=integral,left_particular=c1,right_particular=c2)  #: Expose mode identities for independent interface/interval verification.


def energy_reference(reluctivity,contrast=2000.,split=.37,length_m=1.,current_density_Apm2=1.,modes=4001):  #: Return an explicit known-energy interval without any FEM mesh or finer-mesh surrogate truth.
    values=(reluctivity,contrast,split,length_m,current_density_Apm2)  #: Validate all physical/reference inputs before spectral arithmetic.
    if any(not math.isfinite(v) for v in values) or reluctivity<=0 or not 1e-3<=contrast<=1e4 or not .05<=split<=.95 or length_m<=0 or type(modes) is not int or modes<101 or modes>100001 or modes%2!=1:raise ValueError('Layered reference requires finite SI inputs, contrast[.001,10000], split[.05,.95] and odd cutoff101..100001')  #: Bound contrast, interval conditioning and reference work explicitly; zero or signed current remains supported.
    terms=[8*mode_data(n*math.pi,contrast,split)['integral']/(n*n*math.pi**2) for n in range(1,modes+1,2)];partial=math.fsum(terms);minimum=min(1.,1./contrast)  #: Sum positive integrated sine modes of the independently reduced transmission equation.
    tail=8/(3*minimum*math.pi**4*modes**3);floating=1e-13/minimum  #: Bound all omitted modes by w<=1/(a_min*k²) and the full integer n^-4 tail; declare a separate empirical floating allowance.
    if min(terms)<=0 or partial<=floating:raise ArithmeticError('Unresolved layered reference')  #: Refuse cancellation or unresolved reference values instead of clipping them into success.
    lower,upper=partial-floating,partial+tail+floating;scale=current_density_Apm2**2*length_m**5/(2*reluctivity)  #: Convert dimensionless integral Q to physical W=J0²*L⁵*Q/(2*nu_reference) in joules.
    return dict(square_energy_lower=lower,square_energy_upper=upper,square_energy_mid=(lower+upper)/2,positive_partial_sum=partial,positive_tail_bound=tail,floating_allowance=floating,energy_lower_J=scale*lower,energy_upper_J=scale*upper,energy_mid_J=scale*(lower+upper)/2,modes=modes,contrast=contrast,interface_y_fraction=split,reference_scope='Positive Fourier transmission reference; analytic omitted-mode bound plus declared floating allowance, not directed-rounding interval certification')  #: Retain truncation, floating uncertainty, material/interface identity and honest reference limits.
