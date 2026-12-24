'use strict'; // Parse the deployment HTML with the standard QA DOM dependency.
const assert=require('node:assert/strict'); // Fail the check for every mismatched link or protected element.
const fs=require('node:fs'); // Read the exact proposed and previous page bytes.
const path=require('node:path'); // Resolve page paths without assuming the working directory.
const {JSDOM}=require('jsdom'); // Interpret links using real HTML parsing and URL resolution.
const root=process.argv[2]; // Proposed portfolio distribution directory.
const baseline=process.argv[3]; // Previous distribution directory for unrelated-content comparisons.
const origin='https://chrisver93.github.io/Portfolio/'; // Resolve links at the existing Pages subpath.
const read=(dir,file)=>new JSDOM(fs.readFileSync(path.join(dir,file),'utf8'),{url:new URL(file,origin)}).window.document; // Parse both pages without fetching scripts or pretending to run FEM.
const home=read(root,'index.html'),oldHome=read(baseline,'index.html'); // Compare old and new portfolio homepage.
const tools=read(root,'tools/index.html'),oldTools=read(baseline,'tools/index.html'); // Compare old and new tools catalogue.
const links=(doc)=>[...doc.querySelectorAll('a[href]')]; // Inspect real anchor elements.
const find=(doc,label)=>links(doc).find(a=>a.textContent.trim()===label); // Select by accessible visible link text.
assert.equal(find(home,'Open Magnetics Studio ↗').href,origin+'tools/magnetics-studio/'); // New direct homepage route points to the existing reference preview.
assert.equal(find(tools,'Open browser reference FEM ↗').href,origin+'tools/magnetics-studio/'); // Tools page leads to the same fixed preview.
assert.equal(find(tools,'Windows transformer adviser downloads ↓').href,'https://github.com/ChrisVer93/Portfolio/releases'); // Stable release list supports subsequent development previews.
assert.match(tools.querySelectorAll('.tool-copy')[1].textContent,/Find transformer candidates: use the Windows development preview/); // State which edition supports candidate search.
assert.match(tools.querySelectorAll('.tool-copy')[1].textContent,/they are not hosted online/); // Do not falsely represent native execution on Pages.
assert.match(tools.querySelectorAll('.tool-copy')[1].textContent,/Extract the complete folder and launch MagneticsStudio.exe/); // Keep the one-folder application procedure clear.
assert.equal(tools.querySelectorAll('.tool-feature')[0].outerHTML,oldTools.querySelectorAll('.tool-feature')[0].outerHTML); // Preserve the entire Loss Lab feature unchanged.
assert.equal(home.querySelector('.closing').outerHTML,oldHome.querySelector('.closing').outerHTML); // Keep the existing Loss Lab closing call-to-action unchanged.
assert.equal(home.querySelector('header').outerHTML,oldHome.querySelector('header').outerHTML); // Keep existing navigation unchanged.
assert.equal(tools.querySelector('header').outerHTML,oldTools.querySelector('header').outerHTML); // Preserve the Tools navigation and Loss Lab entry.
assert.equal(tools.querySelector('.approach').outerHTML,oldTools.querySelector('.approach').outerHTML); // Leave the unrelated workflow explanation untouched.
console.log('11 portfolio access and preservation assertions passed (static parsed DOM; no server or native solve).'); // Report the bounded actual verification.
