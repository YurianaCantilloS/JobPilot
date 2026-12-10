# Uso: python3 sync.py db.jsonl salida_dir  -> escribe datos/postulaciones.json y .js con rutas locales de CV
import json,sys
rows=[json.loads(l) for l in open(sys.argv[1]) if l.strip()]
out=[]
for r in rows:
    d=dict(r['data']); d['id']=r['id']
    if d.get('cvNombre'): d['cvUrl']='../cv/adaptados/'+d['cvNombre']
    out.append(d)
o=sys.argv[2]
json.dump(out,open(o+'/datos/postulaciones.json','w'),ensure_ascii=False,indent=1)
open(o+'/datos/postulaciones.js','w').write('// Generado por Claude. No editar a mano: la fuente es postulaciones.json\nwindow.POSTULACIONES = '+json.dumps(out,ensure_ascii=False,indent=1).replace('<','\\u003c')+';\n')
print(len(out))
