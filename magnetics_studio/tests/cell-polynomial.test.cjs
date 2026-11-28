'use strict'; // #: Qualify portable higher-order vector evaluation in the actual shared offline/browser viewer.
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path'); // #: Load delivered renderer source and compare actual numeric vectors with independent analytic fields.
const scope={console,setTimeout,requestAnimationFrame(){}};vm.createContext(scope); // #: Isolate original viewer globals without browser or native solver dependencies.
for(const n of ['cad-view.js','field-view.js'])vm.runInContext(fs.readFileSync(path.join(__dirname,'../web',n),'utf8'),scope); // #: Execute exact delivered CAD and volume-field scripts.
let assertions=0; // #: Report only actual executed vector and guard assertions.
for(const degree of [2,3]){ // #: Cover both higher-order saved-result formats.
 const nodes=[[.1,.3,.8],[1.7,.4,.7],[.2,2.1,.9],[.3,.2,3.2]],cell=[3,1,0,2],indices=[]; // #: Use a translated anisotropic tetrahedron with deliberately permuted local vertices.
 for(let a=0;a<=degree;a++)for(let b=0;b<=degree-a;b++)for(let c=0;c<=degree-a-b;c++)indices.push([a,b,c,degree-a-b-c]); // #: Generate fitting locations from the independently declared simplex nodal lattice.
 const xyz=bary=>[0,1,2].map(k=>cell.reduce((s,v,j)=>s+nodes[v][k]*bary[j],0)),field=p=>[1+p[0]**2+.7*p[1]*p[2],2-p[1]**degree,-.3+p[2]**degree]; // #: Define an independent analytic vector with mixed terms, signs and genuine selected-degree variation.
 const values=indices.map(alpha=>field(xyz(alpha.map(a=>.125+.5*a/degree)))); // #: Populate portable data from analytic interior samples without using the production evaluator.
 const r={project:{regions:[],materials:[],windings:[]},mesh:{dimension:3,nodes,elements:[cell],tags:[-1],grids:[[.1,1.7],[.2,2.1],[.7,3.2]]},fields:{B:[field(xyz([.25,.25,.25,.25]))],H:[field(xyz([.25,.25,.25,.25])).map(x=>1.7*x)],cell_B_polynomial:{format:'magnetics.cell-B-polynomial/1',degree,interior_shrink:.5,values_T:[values],reluctivity_Apm_per_T:[1.7]}}}; // #: Use the real saved-result contract with an independently specified constant material law.
 const volume=new scope.MagneticsFieldVolume(r); // #: Construct the actual production geometry locator and polynomial renderer.
 for(const bary of [[.25,.25,.25,.25],[.03,.19,.31,.47],[.97,.01,.01,.01],[.001,.333,.333,.333]])for(const quantity of ['B','H']){ // #: Include independent interior, near-vertex and near-face locations, not fitting nodes alone.
  const point=xyz(bary),sample=volume.sample(point,quantity),truth=field(point).map(x=>x*(quantity==='H'?1.7:1));assert(sample);assertions++; // #: Require actual point location inside the permuted physical cell.
  for(let k=0;k<3;k++){assert(Math.abs(sample.value[k]-truth[k])<1e-10*Math.max(1,Math.abs(truth[k])));assertions++;} // #: Compare every reconstructed signed vector component against the analytic value.
 }
 assert(Math.hypot(...volume.sample(xyz([.03,.19,.31,.47])).value.map((x,k)=>x-r.fields.B[0][k]))>.01);assertions++; // #: Prove the viewer evaluates genuine within-cell variation instead of its legacy centroid array.
 for(const change of [q=>q.degree=1,q=>q.values_T[0].pop(),q=>q.values_T[0][0][0]=NaN,q=>q.reluctivity_Apm_per_T[0]=-1]){const bad=structuredClone(r);change(bad.fields.cell_B_polynomial);assert.throws(()=>new scope.MagneticsFieldVolume(bad),/Invalid cell polynomial/);assertions++;} // #: Fail closed on unsupported degree, truncated coefficients, nonfinite fields and invalid material coefficients.
 delete r.fields.cell_B_polynomial;assert.deepStrictEqual(Array.from(new scope.MagneticsFieldVolume(r).sample(xyz([.03,.19,.31,.47])).value),r.fields.B[0]);assertions++; // #: Preserve exact original behavior when historical results contain no polynomial data.
}
console.log('PASS '+assertions+' actual portable polynomial vector/geometry/guard assertions; synthetic analytic fixture, no physical FEM accuracy claim.'); // #: State exact executed scope without conflating reconstruction and physical validation.
if(process.argv[2]){const directory=path.resolve(process.argv[2]),summary=JSON.parse(fs.readFileSync(path.join(directory,'summary.json'),'utf8'));let points=0,shared=0; // #: Optionally consume actual independently generated native-result fixtures from an explicit QA directory.
 for(const row of summary.rows){const r=JSON.parse(fs.readFileSync(path.join(directory,row.result_file),'utf8')),checks=JSON.parse(fs.readFileSync(path.join(directory,row.name+'_probes.json'),'utf8')),volume=new scope.MagneticsFieldVolume(r); // #: Load the exact saved native polynomial, source/material model and separately recorded native probe vectors.
  for(const check of checks){const got=volume.value(check.element,check.point_m),norm=Math.hypot(...check.native_B_T);assert(Math.hypot(...got.map((x,k)=>x-check.native_B_T[k]))/Math.max(norm,1e-30)<1e-10);points++; // #: Require actual production JavaScript reconstruction to match each explicitly identified native one-sided trace.
   if(check.minimum_barycentric>1e-8){const s=volume.sample(check.point_m);assert(s);assert(Math.hypot(...s.value.map((x,k)=>x-check.native_B_T[k]))/Math.max(norm,1e-30)<1e-10);}else shared++; // #: Also test automatic viewer point location at unique interior points while preserving explicit trace policy near faces/vertices.
  }
 }
 console.log('PASS '+points+' actual saved native/JavaScript vector comparisons, '+shared+' explicitly one-sided near-interface points; same-solution representation evidence only.'); // #: Report genuine cross-language reconstruction scope without claiming physical accuracy.
}
