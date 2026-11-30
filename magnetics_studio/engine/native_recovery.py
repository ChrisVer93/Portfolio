"""Bounded order-matched HCurl recovery diagnostics; never drives refinement."""
import math  #: Validate actual weighted mismatch integrals and normalize the diagnostic independently of physical acceptance.
MAX_RECOVERY_DOFS=45000  #: Bound additional interpolation-space storage without increasing the original solve-space budget.


def matched_recovery(ng,mesh,nu,field,energy,order,legacy_recovered,legacy_ratio):  #: Compare actual higher-order continuity recovery with the retained legacy diagnostic.
    space=ng.HCurl(mesh,order=order)  #: Include the matching-order tangentially continuous space, including gradient modes required to reproduce smooth fields.
    result=dict(method='NGSolve Set interpolation into HCurl',recovery_order=order,recovery_dofs=space.ndof,recovery_dof_limit=MAX_RECOVERY_DOFS,legacy_recovery_order=0,history_order0_relative_indicator=legacy_ratio,integration_order=2*(order+1),used_for_refinement=False,calibrated_error_bound=False)  #: Record the actual approximation space and distinguish this diagnostic from a certified error estimator or production marking input.
    if space.ndof>MAX_RECOVERY_DOFS:return dict(result,status='dof_budget_limit',relative_indicator=None,weighted_mismatch_J=None,comparison_order0_weighted_mismatch_J=None,comparison_order0_relative_indicator=None)  #: Preserve a valid solved field when additional recovery storage is unavailable; do not substitute a zero or silently downgrade its order.
    recovered=ng.GridFunction(space);recovered.Set(field)  #: Interpolate the real H-minus-T field into the qualified compatible recovery space without changing the solved vector potential.
    errors=ng.Integrate((field-recovered)*(field-recovered)/nu,mesh,element_wise=True,order=result['integration_order'])  #: Measure every actual cell's squared recovery mismatch in the physical energy metric, in joules for the spatial model.
    baseline=ng.Integrate((field-legacy_recovered)*(field-legacy_recovered)/nu,mesh,element_wise=True,order=result['integration_order'])  #: Compare the original order0 space at exactly the same explicit quadrature order as the matched space.
    values=[float(errors[el.nr]) for el in mesh.Elements()];legacy=[float(baseline[el.nr]) for el in mesh.Elements()]  #: Align both actual integral arrays with exported cell iteration instead of assuming native numbering matches list indices.
    if any(not math.isfinite(x) or x<0 for x in values+legacy):raise RuntimeError('Invalid native recovery mismatch integral')  #: Reject numerical corruption without weakening any existing source/field/energy guard.
    total=sum(values);ratio=math.sqrt(total/(2*energy)) if energy>0 else None  #: Normalize only an excited physical field; an unexcited energy quotient remains undefined.
    from .native_projection import weighted_projection  #: Load the bounded optional native mass projection only after the original interpolation has completed.
    projection=weighted_projection(ng,mesh,nu,field,energy,space,recovered,result['integration_order'])  #: Compare identical compatible spaces and quadrature without modifying physical fields, legacy diagnostics or stopping controls.
    return dict(result,status='computed',relative_indicator=ratio,weighted_mismatch_J=values,comparison_order0_weighted_mismatch_J=legacy,comparison_order0_relative_indicator=math.sqrt(sum(legacy)/(2*energy)) if energy>0 else None,total_weighted_mismatch_J=total,normalization_energy_J=energy,projection=projection)  #: Retain every S009 diagnostic and add separately bounded projection evidence rather than replacing it.
