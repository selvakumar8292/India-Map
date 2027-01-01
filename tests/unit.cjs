const fs=require('fs'),vm=require('vm'),assert=require('assert');
const code=fs.readFileSync('app.js','utf8');
// Extract actual pure helper functions into a sandbox; no browser APIs required.
function extract(name,next){let a=code.indexOf('function '+name+'('),b=code.indexOf('function '+next+'(',a+1);assert(a>=0&&b>a);return code.slice(a,b)}
const context=vm.createContext({Math,Number,Set,Error,Array});vm.runInContext(extract('distance','mapClick')+extract('validGeo','layerColor'),context);
const run=s=>vm.runInContext(s,context);
assert(Math.abs(run('distance([0,0],[1,0])')-111.195)<.01);assert(run('distance([77,12],[77,12])')===0);assert(Math.abs(run('area([[0,0],[1,0],[1,1],[0,1]])')-12363.68)<1);
let good={type:'FeatureCollection',features:[{type:'Feature',geometry:{type:'Polygon',coordinates:[[[0,0],[1,0],[1,1],[0,0]]]},properties:{}}]};context.good=good;assert.equal(run('validGeo(good).vertices'),4);let bad=structuredClone(good);bad.features[0].geometry.coordinates[0][0]=[181,0];context.bad=bad;assert.throws(()=>run('validGeo(bad)'),/Invalid WGS84/);let unclosed=structuredClone(good);unclosed.features[0].geometry.coordinates[0][3]=[2,2];context.unclosed=unclosed;assert.throws(()=>run('validGeo(unclosed)'),/closed/);let p=JSON.parse(fs.readFileSync('places.geojson'));context.p=p;assert.equal(run('validGeo(p).features'),293);
console.log('PASS: distance, area, valid polygons, invalid coordinates, unclosed rings, 293 bundled GeoJSON features');
