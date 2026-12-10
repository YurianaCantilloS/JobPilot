# Convierte el panel en línea (db) en panel local que lee ../datos/postulaciones.js
import re,sys
src,dst=sys.argv[1],sys.argv[2]
h=open(src).read()
h=h.replace("const safeUrl=u=>(typeof u==='string'&&(u.startsWith('https://')||u.startsWith('/_blob/')))?u:'';",
 "const safeUrl=u=>(typeof u==='string'&&(u.startsWith('https://')||/^\\.\\.\\/[\\w\\-./]+$/.test(u)))?u:'';")
s=h.index("(async()=>{\n const tm"); e=h.index("})();\n}\n</script>")+len("})();")
local='''(()=>{
 const base=Array.isArray(window.POSTULACIONES)?window.POSTULACIONES:[];
 let ov={};try{ov=JSON.parse(localStorage.getItem('postulaciones-cambios')||'{}')}catch(e){}
 items=base.map(i=>{const o=ov[i.id];return o&&o._t&&o._t.slice(0,10)>=(i.actualizado||'')?{...i,...o}:i});
 const u=items.map(i=>i.actualizado||'').sort().pop();
 $('#st').textContent=items.length?'Copia local. Última actualización de Claude: '+fmtD(u)+'. Tus cambios aquí se guardan solo en este navegador.':'Todavía no hay postulaciones en datos/postulaciones.js.';
 render();
})();'''
h=h[:s]+local+h[e:]
h=re.sub(r" if\(!db\)\{.*?\n try\{await db\.doc.*?\n\}", ''' try{const ov=JSON.parse(localStorage.getItem('postulaciones-cambios')||'{}');ov[id]={...(ov[id]||{}),...data,_t:new Date().toISOString()};localStorage.setItem('postulaciones-cambios',JSON.stringify(ov));$('#ds').textContent='Guardado en este navegador.'}catch(err){$('#ds').textContent='Este navegador no permitió guardar el cambio.'}
}''',h,flags=re.S)
h=h.replace('<script>\n{','<script src="../datos/postulaciones.js"></script>\n<script>\n{',1)
open(dst,'w').write(h)
