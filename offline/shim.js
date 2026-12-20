/* DHOOL BILE offline: local database saved in this browser (IndexedDB), no internet needed. */
(function(){
const DBN='dhool-bile-offline',ST='docs';let mem={},ready,idb=null;const subs=new Set();
function openIdb(){return new Promise(res=>{try{const r=indexedDB.open(DBN,1);r.onupgradeneeded=()=>r.result.createObjectStore(ST);r.onsuccess=()=>res(r.result);r.onerror=()=>res(null)}catch{res(null)}})}
ready=(async()=>{idb=await openIdb();
 if(idb){await new Promise(res=>{const tx=idb.transaction(ST,'readonly'),os=tx.objectStore(ST),rq=os.openCursor();rq.onsuccess=()=>{const c=rq.result;if(c){mem[c.key]=c.value;c.continue()}else res()};rq.onerror=()=>res()})}
 else{try{mem=JSON.parse(localStorage.getItem(DBN)||'{}')}catch{mem={}}}
 try{navigator.storage&&navigator.storage.persist&&navigator.storage.persist()}catch{}})();
function persist(k,v){if(idb){const tx=idb.transaction(ST,'readwrite'),os=tx.objectStore(ST);v===undefined?os.delete(k):os.put(v,k);return new Promise((res,rej)=>{tx.oncomplete=res;tx.onerror=()=>rej(tx.error)})}try{localStorage.setItem(DBN,JSON.stringify(mem))}catch(e){return Promise.reject(e)}return Promise.resolve()}
const clone=v=>v==null?v:JSON.parse(JSON.stringify(v));
const notify=k=>setTimeout(()=>subs.forEach(o=>{if(k&&o.p){if(o.doc?o.p!==k:!(k.startsWith(o.p+'/')&&!k.slice(o.p.length+1).includes('/')))return}try{o.f()}catch(e){console.error(e)}}),0);
const snapDoc=(id,k)=>({id,exists:k in mem,data:()=>clone(mem[k])});
function collection(p){return{onSnapshot(cb,err){const f=()=>{const pre=p+'/';const docs=Object.keys(mem).filter(k=>k.startsWith(pre)&&!k.slice(pre.length).includes('/')).map(k=>snapDoc(k.slice(pre.length),k));cb({docs,size:docs.length,empty:!docs.length,metadata:{fromCache:false}})};const o={p,doc:false,f};ready.then(()=>{subs.add(o);f()});return()=>subs.delete(o)},
 async get(){await ready;const pre=p+'/';const docs=Object.keys(mem).filter(k=>k.startsWith(pre)&&!k.slice(pre.length).includes('/')).map(k=>snapDoc(k.slice(pre.length),k));return{docs,size:docs.length,empty:!docs.length}},doc:id=>doc(p+'/'+id)}}
function doc(p){const id=p.split('/').pop();return{id,async set(d){await ready;mem[p]=clone(d);await persist(p,mem[p]);notify(p)},async update(d){await ready;mem[p]={...(mem[p]||{}),...clone(d)};await persist(p,mem[p]);notify(p)},async delete(){await ready;delete mem[p];await persist(p,undefined);notify(p)},async get(){await ready;return snapDoc(id,p)},
 onSnapshot(cb){const f=()=>cb(snapDoc(id,p));const o={p,doc:true,f};ready.then(()=>{subs.add(o);f()});return()=>subs.delete(o)}}}
const db=Object.freeze({collection,doc});
const user=Object.freeze({isOwner:async()=>false,id:async()=>'local'});
const downloads=Object.freeze({async save({filename,data}){const blob=data instanceof Blob?data:new Blob([data],{type:/\.json$/.test(filename)?'application/json':/\.csv$/.test(filename)?'text/csv':'application/octet-stream'});const u=URL.createObjectURL(blob);
 if(/^print-/.test(filename)){const w=window.open(u,'_blank');if(w){setTimeout(()=>URL.revokeObjectURL(u),60000);return{status:'saved'}}}
 const a=document.createElement('a');a.href=u;a.download=filename;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),30000);return{status:'saved'}}});
window.claude=Object.freeze({use:async n=>n==='db'?db:n==='user'?user:n==='downloads'?downloads:null});
})();
