"""Analytical square-duct current benchmark reference; standard-library development QA."""
import math  #: Evaluate an independent Fourier energy reference with explicit truncation and floating-point allowance.


def energy_reference(reluctivity,length_m=1.,current_density_Apm2=1.,modes=1001):  #: Return a known magnetostatic cube energy interval for J=(J0,0,0) and tangential A=0.
    if any(type(x) not in (int,float) or not math.isfinite(x) for x in (reluctivity,length_m,current_density_Apm2)) or reluctivity<=0 or length_m<=0:raise ValueError('Finite positive reluctivity/length and finite current density required')  #: Reject invalid units/material/geometry values rather than inventing a reference.
    if type(modes) is not int or modes<3 or modes>10001 or modes%2!=1:raise ValueError('Reference modes must be an odd integer from3to10001')  #: Bound numerical reference work and retain a reproducible odd-mode cutoff.
    partial=math.fsum(math.tanh(m*math.pi/2)/m**5 for m in range(1,modes+1,2));tail=1/(4*modes**4);roundoff=1e-15  #: Bound the positive omitted tanh/m5 tail by the integral of x^-5 and separately declare a conservative floating-point allowance in dimensionless square energy.
    q_upper=1/12-16/math.pi**5*partial+roundoff;q_lower=1/12-16/math.pi**5*(partial+tail)-roundoff;factor=current_density_Apm2**2*length_m**5/(2*reluctivity)  #: Apply the exact integrated Poisson-series identity and SI current/material/cubic-length scaling.
    return dict(energy_lower_J=factor*q_lower,energy_upper_J=factor*q_upper,energy_mid_J=factor*(q_lower+q_upper)/2,square_energy_lower=q_lower,square_energy_upper=q_upper,odd_mode_cutoff=modes,omitted_sum_upper=tail,square_energy_roundoff_allowance=roundoff,scope='Analytical series truncation plus declared floating allowance; not directed-rounding interval arithmetic or a general FEM error bound')  #: Keep the mathematical reference uncertainty distinct from numerical field error and estimator reliability.


def error_from_work(reference,physical_energy_J,source_work_J):  #: Recover the actual B-energy-norm error of an admissible computed field from its exact source functional.
    if any(not math.isfinite(x) for x in (physical_energy_J,source_work_J)) or physical_energy_J<0:raise ValueError('Invalid physical energy/source work')  #: Refuse nonfinite or physically negative magnetic energy.
    lower=2*reference['energy_lower_J']+2*physical_energy_J-4*source_work_J;upper=2*reference['energy_upper_J']+2*physical_energy_J-4*source_work_J  #: Use ||B-Bexact||nu²=2Wexact+2Wh-4Wsource, retaining the actual numerical gauge perturbation through source work.
    if lower<=0 or upper<lower:raise ValueError('Known error unresolved by reference/roundoff interval')  #: Never clip a negative or unresolved error into a false zero or a convergence claim.
    return dict(error_squared_lower_J=lower,error_squared_upper_J=upper,error_squared_mid_J=(lower+upper)/2,relative_B_energy_error=math.sqrt((lower+upper)/(4*reference['energy_mid_J'])))  #: Report a resolved field-error comparison for this specific reference problem only.
