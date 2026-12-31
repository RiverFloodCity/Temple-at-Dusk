// Offline range, seek and label checks on the exact generated page.
const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');
const text=fs.readFileSync(process.argv[2]||'Review.html','utf8');
const script=text.split('<script>')[1].split('</script>')[0];
const all={},events={},make=(id)=>({id,readyState:4,paused:true,currentTime:0,scrollTop:0,
 setAttribute(k,v){this[k]=v},classList:{toggle(){}},getBoundingClientRect(){return {top:0,bottom:90,height:90,width:1000,left:0}},
 addEventListener(n,handler){events[n]=handler},load(){events.loadedmetadata()},pause(){this.paused=true},
 play(){this.paused=false;return Promise.resolve()}});
for(let m of text.matchAll(/ id="([^"]+)"/g))all[m[1]]=make(m[1]);
const entries=Array.from(text.matchAll(/class="entry"/g),()=>make());
const modes=Array.from(text.matchAll(/data-m="/g),()=>make());
assert.equal(entries.length,27);
const document={getElementById:n=>all[n],querySelectorAll:s=>s==='.entry'?entries:modes,addEventListener(){}};
const context={document,assert,events,console};
vm.runInNewContext(script+`
assert.equal(total,3756);
for(let i=0;i<27;++i){
 let shot=rows[i];
 entries[i].onclick();
 assert.equal(at,i);assert.equal(shown,shot.at);
 assert.equal($('time').textContent,tc(shot.at));assert($('number').textContent.includes(shot.k));
 assert.equal(Math.floor(v.currentTime*24),shot.at);
 $('marked').onclick();assert(!waiting);assert.equal(Math.floor(v.currentTime*24),shot.at);
 for(let j=0;j<shot.n;j++){
   const f=shot.at+j;time(f/24);assert.equal($('time').textContent,tc(f));
   assert.equal(at,i);assert.equal(shown,f);
   assert(![$('old').textContent,$('current').textContent].join('').includes('NaN'));
 }
 for(const btn of modes){btn.onclick();assert(!$('after').d.includes('NaN'))}
 $('clean').onclick();assert.equal(Math.floor(v.currentTime*24),shot.at+shot.n-1);
 $('forth').onclick();assert.equal(at,Math.min(26,i+1));
 $('back').onclick();assert.equal(at,i);
 $('plot').onclick({clientX:0});assert.equal(shown,shot.at);
}
console.log(entries.length,'cuts',total,'frames',modes.length,'charts');
`,context);
