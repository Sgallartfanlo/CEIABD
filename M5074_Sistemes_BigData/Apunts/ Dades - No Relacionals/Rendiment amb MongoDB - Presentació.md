# Rendiment amb MongoDB

> M5074 · Sistemes de Big Data · NoSQL  

## Com utilitzar aquests apunts

La primera part és una guia complementària amb explicacions i exemples didàctics. La segona conserva el desenvolupament del PDF, ordenat per pàgines i blocs de contingut, incloent-hi les consultes i els resultats textuals disponibles. Els resultats del material són exemples, no mesures noves. Les credencials de connexió s’han substituït per marcadors quan s’han detectat.

## Guia d'estudi ampliada

Un índex accelera determinades lectures i ordenacions, però ocupa disc i memòria i requereix manteniment en cada escriptura. Cal mesurar abans i després, no crear un índex per cada camp indiscriminadament.

```javascript
use sample_training
 db.grades.find({student_id:0,class_id:7}).explain("executionStats")
 db.grades.createIndex({student_id:1,class_id:1})
 db.grades.find({student_id:0,class_id:7}).explain("executionStats")
 db.grades.getIndexes()
```

| Mètrica | Interpretació |
|---|---|
| nReturned | Resultats obtinguts |
| totalDocsExamined | Documents inspeccionats |
| totalKeysExamined | Entrades d'índex inspeccionades |
| executionTimeMillis | Temps mesurat en aquella execució |

COLLSCAN recorre la col·lecció; IXSCAN recorre claus d'índex; FETCH recupera documents. Un pla cobert pot retornar resultats sense FETCH. Els noms exactes de les etapes depenen de la versió. La regla ESR (Equality, Sort, Range) orienta l'ordre d'un índex compost; cal contrastar-la amb la selectivitat real. Un índex `{a:1,b:1}` serveix habitualment per al prefix `a`, no per a `b` sol amb la mateixa eficàcia.

### Repàs resolt

- Índex únic? Impedeix duplicar els valors indexats.
- Índex parcial? Només inclou documents que compleixen un filtre.
- Multiclau? Indexa elements d'arrays.
- TTL? Elimina documents caducats de manera asíncrona, no exactament en l'instant de caducitat.
- Per què no deixar el profiler al màxim permanentment? Pot introduir sobrecàrrega i registrar informació sensible.

---

## Desenvolupament del material original

### Pàgina 2 — Objectius

- Analitzar el pla d'execució amb explain(): COLLSCAN, IXSCAN i

FETCH

- Crear i gestionar índexs simples, composts, parcials, únics i

multiclau

- Aplicar els prefixos i la regla ESR per dissenyar índexs composts

- Conèixer altres índexs: text, geoespacials, comodí, hash, TTL i

collation

- Utilitzar col·leccions limitades (capped) per a logs i auditories

- Mesurar el rendiment amb el profiler, mongotop i mongostat

### Pàgina 3 — Índexs

**Com evitar recórrer tota la col·lecció per trobar un document**

### Pàgina 4 — Què és un índex?

Com l'índex d'un llibre

```text
Permet saltar directament a la pàgina
que ens interessa en lloc de passar-les
totes.
```

Estructura de dades

Guarda els valors d'alguns camps ordenats: serveix per cercar i també per ordenar resultats.

Sense índex: COLLSCAN

Es recorre tota la col·lecció. Cost lineal O(N): proporcional al nombre de documents.

**100.000**

documents examinats sense índex (COLLSCAN)

document examinat amb índex (IXSCAN / IDHACK)

Idea base: utilitzar índexs millora el rendiment de les consultes.

### Pàgina 5 — Preparant els exemples

sample_training.grades

```text
db.grades.findOne()
{
_id: ObjectId("56d5f7eb604eb380b0d8d8cf"),
student_id: 0,
scores: [
{ type: "exam", score: 91.97 },
{ type: "quiz", score: 95.80 }, …
],
class_id: 350
}
```

sample_training.zips

```text
db.zips.findOne()
{
_id: ObjectId("5c8eccc1caa187d17ca6ed29"),
city: "CLEVELAND",
zip: "35049",
loc: { y: 33.992106, x: 86.559355 },
pop: 2369,
state: "AL"
}
```

Dades d'exemple

- grades: 100.000 qualificacions d'estudiants (exàmens, qüestionaris i treballs) · zips: gairebé 30.000 codis postals dels EUA

### Pàgina 6 — explain(): el pla d'execució

Consulta sense índex

```text
db.grades.find({ student_id: 0, class_id: 7 })
.explain("executionStats")
queryPlanner: {
winningPlan: {
stage: 'COLLSCAN',
direction: 'forward' },
rejectedPlans: [] },
executionStats: {
nReturned: 1,
executionTimeMillis: 104,
totalKeysExamined: 0,
totalDocsExamined: 100000 }
```

Com es llegeix?

- queryPlanner: com resol la consulta; winningPlan és

el pla escollit

- executionStats: què ha passat en executar-la

- Retorna 1 document però n'examina 100.000

Diagnòstic

COLLSCAN + totalDocsExamined ≫ nReturned: falta un índex.

### Pàgina 7 — Etapes i mètriques del pla

```text
Etapa (stage)
Què fa
```

```text
COLLSCAN
Escaneig complet de la col·lecció
```

```text
IXSCAN
Recorre les claus d'un índex
```

FETCH Recupera els documents a partir de l'índex

```text
IDHACK
Cerca directa per _id
```

```text
AND_SORTED
Intersecció de dos índexs
```

```text
SORT
Ordenació en memòria (sense índex)
```

SHARD_MERGE Fusiona resultats de diverses particions

Mètriques d'executionStats

- nReturned: documents retornats

- totalKeysExamined: claus d'índex llegides

- totalDocsExamined: documents llegits

- executionTimeMillis: temps total

Objectiu: keys ≈ docs ≈ nReturned

### Pàgina 8 — Cerca pel camp _id

Consulta per _id

```text
db.grades.find({ _id: ObjectId("56d5f7eb…d8d3") })
.explain("executionStats")
winningPlan: { stage: 'IDHACK' }
executionStats: {
nReturned: 1,
executionTimeMillis: 0,
totalKeysExamined: 1,
totalDocsExamined: 1 }
```

Índex sobre _id

Es crea sempre i és únic: no permet inserir dos _id iguals.

find() vs findOne()

findOne atura el cursor en trobar el primer document; find el continua.

No sempre cerquem per _id: cal crear nous índexs sobre els camps que fem servir a les consultes.

### Pàgina 9 — Índexs simples

Crear un índex simple

```text
db.grades.createIndex({ class_id: 1 })
// class_id_1
```

Resultat de l'explain

```text
db.grades.find({ class_id: 7 }).explain("executionStats")
winningPlan: { stage: 'FETCH',
inputStage: { stage: 'IXSCAN',
indexName: 'class_id_1',
indexBounds: { class_id: ['[7, 7]'] } } }
nReturned: 213, totalKeysExamined: 213, totalDocsExamined: 213
```

Ordre 1 / -1

- 1 ascendent, -1 descendent

- En un índex simple no importa: es pot recórrer en tots

dos sentits

Camps imbricats

També podem indexar camps de subdocuments amb la notació punt:

{ "loc.x": 1 }

### Pàgina 10 — Compte amb crear índexs «a lo boig»

Avantatges

- Acceleren molt les cerques

- Permeten ordenar sense fer-ho en memòria

- Poden garantir unicitat

Costos

- Alenteixen insercions i modificacions

- Ocupen disc i, sobretot, RAM

- Més índexs = més feina per a l'optimitzador

Afegeix índexs a les col·leccions on les lectures superen les escriptures. Si és al revés, el rendiment pot empitjorar.

Crea índexs per a consultes que es repeteixen i que comencen a ser lentes, no per si de cas.

### Pàgina 11 — Consultes amb més camps que índexs

```text
db.grades.find({ student_id: 0, class_id: 7 })
```

```text
grades
100.000 docs
```

```text
IXSCAN
class_id_1
```

FETCH + filtre

student_id = 0

```text
Resultat
1 document
```

213 claus · 213 documents examinats

```text
IXSCAN
student_id_1
```

FETCH + filtre

class_id = 7

```text
Resultat
1 document
```

després de createIndex({ student_id: 1 }): 10 claus · 10 documents

Si algun camp té índex, MongoDB l'usa per quedar-se amb un subconjunt i continua filtrant-lo. Amb diversos índexs, tria el més selectiu.

### Pàgina 12 — Plans candidats i plans rebutjats

Pla A (guanyador) IXSCAN student_id_1 → FETCH + filtre class_id

Pla B (rebutjat) IXSCAN class_id_1 → FETCH + filtre student_id

```text
Pla C (rebutjat)
AND_SORTED dels dos índexs → FETCH
```

Com tria el pla?

- Executa els candidats en paral·lel

- Es queda amb el primer que acaba

- Desa el guanyador a la caché de plans

On ho veiem?

queryPlanner.rejectedPlans només s'omple quan hi ha més d'un índex candidat.

Més informació: https://www.mongodb.com/docs/manual/core/query-plans/

### Pàgina 13 — Explain a MongoDB Compass

Visual Tree

```text
FETCH
Returned: 1
```

```text
IXSCAN
Returned: 10
Index: student_id_1
```

Les dades flueixen de baix (índex) a dalt (documents).

Query Performance Summary

- 1 document retornat

- 10 documents examinats

- 10 claus d'índex examinades

- 0 ms de temps d'execució

- Índex usat: student_id_1

Compass també permet crear i eliminar índexs des de la pestanya Indexes.

### Pàgina 14 — Índexs composts

**Ordre dels camps, prefixos, regla ESR i ordenació**

### Pàgina 15 — Índexs composts

Crear un índex compost

```text
db.grades.createIndex({ student_id: 1, class_id: 1 })
```

Resultat de l'explain

```text
winningPlan: { stage: 'FETCH',
inputStage: { stage: 'IXSCAN',
indexName: 'student_id_1_class_id_1',
indexBounds: { student_id: ['[0, 0]'],
class_id: ['[7, 7]'] } } }
nReturned: 1, totalKeysExamined: 1,
totalDocsExamined: 1
```

Característiques

- Fins a 32 camps

- Rebutja els índexs simples student_id_1 i class_id_1

L'ordre a la consulta no importa

```text
db.grades.find({ student_id: 0, class_id: 7 })
```

```text
db.grades.find({ class_id: 7, student_id: 0 })
```

Totes dues usen el mateix índex.

### Pàgina 16 — Prefixos: l'ordre de l'índex sí que importa

Índex { A: 1, B: 1, C: 1 }

```text
(A)
usa l'índex
```

```text
(A, B)
usa l'índex
```

```text
(A, B, C)
usa l'índex
```

```text
(B)
no l'usa
```

```text
(C)
no l'usa
```

```text
(B, C)
no l'usa
```

Prefixos per l'esquerra

Els índexs composts es fan servir amb els subconjunts per l'esquerra (prefixos).

Elimina redundàncies

Si tens (A,B,C), l'índex simple (A) sobra.

No confondre un índex compost amb diversos índexs simples sobre camps diferents.

### Pàgina 17 — Regla ESR

**E · Equality**

**state: 'AL'**

```text
S · Sort
sort({ city: 1 })
```

```text
R · Range
pop: { $gt: 10000 }
```

Consulta

```text
db.zips.find({
state: 'AL',
pop: { $gt: 10000 }
}).sort({ city: 1 })
```

Índex òptim

```text
db.zips.createIndex(
{ state: 1, city: 1, pop: 1 }
)
```

Com posar els índex amb l’ordre correcte

Més informació: https://www.mongodb.com/docs/manual/tutorial/equality-sort-range-guideline/

### Pàgina 18 — Ordenar amb índexs

Índexs simples

```text
MongoDB recorre l'índex forward o
backward: dona igual com l'haguem
definit.
```

Prefix + ordenació

```text
Amb l'índex (A,B,C,D) podem filtrar per
(A,B) i ordenar per C.
```

Ordre invers

Si invertim tots els sentits de l'ordenació, l'índex es recorre en mode backward.

Si cap índex no serveix, apareix l'etapa SORT: ordenació en memòria, limitada i costosa.

En els índexs composts, l'ordre dels camps i el sentit de cadascun són molt importants.

### Pàgina 19 — Exemple: índex { A: 1, B: -1, C: 1, D: -1 }

```text
Consulta
Usa l'índex?
```

```text
find({ A: 'aaa' }).sort({ B: -1 })
Sí
```

find({ A: 'aaa' }).sort({ B: -1, C: 1 }) Sí

find({ A: 'aaa', B: 'bbb' }).sort({ C: 1, D: -1 }) Sí

find({ A: 'aaa' }).sort({ B: -1, C: 1, D: -1 }) Sí

find({ A: 'aaa' }).sort({ B: 1, C: -1 }) Sí (backward)

find({ A: 'aaa' }).sort({ B: 1, C: -1, D: 1 }) Sí (backward)

```text
find({ B: 'bbb' })
No: B no és prefix
```

```text
find({ A: 'aaa' }).sort({ B: 1, C: 1 })
No
```

find({ A: 'aaa' }).sort({ B: 1, C: -1, D: -1 }) No

### Pàgina 20 — Altres tipus d'índexs

**Parcials, dispersos, únics, multiclau i especialitzats**

### Pàgina 21 — Índexs parcials

Índex sobre state només si pop ≥ 5000

```text
db.zips.createIndex(
{ state: 1 },
{ partialFilterExpression: { pop: { $gte: 5000 } } })
```

```text
Consulta
Usa l'índex?
```

```text
{ state: 'AL' }
No
```

```text
{ state: 'AL', pop: { $lt: 4000 } }
No
```

```text
{ state: 'AL', pop: { $gt: 6500 } }
Sí
```

Explain de l'última consulta

```text
indexName: 'state_1'
isPartial: true
nReturned: 188
totalKeysExamined: 229
totalDocsExamined: 229
```

Avantatge

Més lleugers de crear i mantenir, i ocupen menys espai.

### Pàgina 22 — Índexs dispersos (sparse)

Aquestes dues sentències són equivalents

```text
db.zips.createIndex({ state: 1 }, { sparse: true })
db.zips.createIndex({ state: 1 }, { partialFilterExpression: { state: { $exists: true } } })
```

Què indexa?

- Documents que tenen el camp (fins i tot amb valor nul)

- Salta els documents on el camp no existeix

Conseqüència

Una consulta que podria retornar documents sense el camp no pot fer servir l'índex.

Avui es recomanen els índexs parcials: ofereixen més control que sparse.

### Pàgina 23 — Autoavaluació: índex sparse

Col·lecció i índex

{ nombre: "Andreu", cargo: "Técnico" } { nombre: "Aitor", cargo: "CEO" } { nombre: "Marina" } db.iabd.createIndex({ cargo: 1 }, { sparse: true })   →   db.iabd.find({ cargo: null })

a) Cap document: la consulta usa l'índex i no hi ha documents sense el camp cargo

b) Cap document: cargo: null només troba documents amb el càrrec explícitament nul

c) El document Marina, ja que la consulta no utilitzarà l'índex

d) Tots els documents, ja que tots compleixen cargo: null

### Pàgina 24 — Índexs únics

Índex únic

```text
db.zips.createIndex({ zip: 1 }, { unique: true })
```

Índex únic compost

```text
db.iabd.createIndex({ nombre: 1, cargo: 1 }, { unique: true })
db.iabd.insertOne({ nombre: "Marina", cargo: "Técnico" })
db.iabd.insertOne({ nombre: "Marina", cargo: "CEO" })
// OK: la combinació no es repeteix
```

Dades duplicades

Si la col·lecció ja té duplicats, no es pot crear l'índex únic.

Documents sense el camp

S'indexen com a null: el primer s'insereix, però el segon falla per clau duplicada.

Solució: índex únic parcial.

El camp _id sempre té un índex únic.

### Pàgina 25 — Índexs multiclau

sample_training.posts

```text
{
title: "Gettysburg Address",
author: "machine",
tags: ["season", "rest", "viola", …],
comments: [
{ author: "Flora Duell", … }, …
]
}
```

Crear i usar l'índex

```text
db.posts.createIndex({ tags: 1 })
db.posts.createIndex({ "comments.author": 1 })
db.posts.find({ tags: { $all: ["computer", "humor"] } })
```

Una entrada per element

Un post amb 10 etiquetes genera 10 claus a l'índex.

Limitació

En un índex compost, només un camp pot ser array (evita el producte cartesià).

### Pàgina 26 — Altres tipus d'índexs

Text

```text
{ body: "text" }
find({ $text: { $search: "seven" } })
```

Geoespacial

```text
{ loc: "2dsphere" }
Consultes per proximitat: $near
```

Collation

```text
{ title: 1 }, { collation:
{ locale: 'en', strength: 2 } }
```

Comodí (wildcard)

```text
{ "$**": 1 }
{ "comments.$**": 1 }
```

Hash

```text
{ login: "hashed" }
Pensat per al sharding
```

TTL

```text
{ date: 1 },
{ expireAfterSeconds: 31536000 }
```

Els índexs de text poden ser composts, definir l'idioma (default_language) i assignar pesos a cada camp.

### Pàgina 27 — Gestió i rendiment

**Administrar índexs, vigilar la RAM i forçar plans**

### Pàgina 28 — Gestionar índexs

Ordres bàsiques

// crear amb nom propi db.grades.createIndex({ student_id: 1 }, { name: "student_idx" }) // llistar db.grades.getIndexes() // eliminar per clau o per nom db.grades.dropIndex({ student_id: 1 }) db.grades.dropIndex("student_idx")

Construcció

Abans de la 4.2: foreground (bloquejava escriptures) o background (més lent). Ara, un procés optimitzat per defecte.

Límit

Fins a 64 índexs per col·lecció.

Mida dels índexs

```text
db.grades.totalIndexSize()
```

### Pàgina 29 — Vigilar la RAM i els operadors

Els índexs, a la RAM

Si no hi caben, la paginació penalitza tant que pot ser millor no tenir-los.

```text
db.grades.stats()
```

Operadors ineficients

$where, $nin, $ne i $exists no aprofiten bé els índexs: possible coll d'ampolla quan creixen les dades.

Consultes cobertes

Si tots els camps projectats són a l'índex, no cal llegir documents: totalDocsExamined: 0.

Autoavaluació

Un document té un array etiquetes amb 10.000 elements indexat amb un índex multiclau. Si el document s'ha de moure a disc, quantes entrades de l'índex s'han d'actualitzar?

### Pàgina 30 — Forçar índexs amb hint()

Forçar un índex o un COLLSCAN

```text
db.iabd.find({ nombre: "Bob", twitter: "bob" })
.hint({ twitter: 1 })
db.iabd.find({ … }).hint({ $natural: 1 })
```

Rang + igualtat a zips

```text
db.zips.find({
pop: { $gt: 10000, $lte: 50000 },
state: "AL"
}).hint({ state: 1 })
```

Rangs ineficients

$gt, $lt, $ne… obliguen a recórrer molts trams de l'índex. Millor hint sobre el camp amb selecció directa.

Compte amb sparse

Un hint sobre un índex sparse pot retornar menys documents dels que compleixen el criteri: els que no tenen el camp no hi són.

### Pàgina 31 — Col·leccions limitades i profiling

**Buffers circulars i eines per mesurar el rendiment**

### Pàgina 32 — Col·leccions limitades (capped)

```text
doc 1
més antic
```

doc 2

doc 3

doc 4

doc 5

```text
doc 6
més recent
```

Quan s'omple, el següent document substitueix el més antic (ordre natural = ordre d'inserció)

Crear-la (20 KB, màxim 100 documents)

```text
db.createCollection("auditoria",
{ capped: true, size: 20480, max: 100 })
```

Usos

- Logs i auditories

- Autoguardat: «logs de l'última hora»

Molt alt rendiment d'inserció. Els documents es poden modificar però no poden créixer de mida; per buidar-la cal drop i tornar-la a crear.

### Pàgina 33 — Treballar amb col·leccions limitades

Consultes i comprovacions

// ordre natural (inserció) db.auditoria.find() // ordre invers db.auditoria.find().sort({ $natural: -1 }) // és limitada? db.auditoria.isCapped()   // true // consistència db.auditoria.validate()   // valid: true

Paràmetres

- size: mida màxima en bytes (obligatori)

- max: nombre màxim de documents

Alternativa: índex TTL

Esborra documents passat un temps en una col·lecció ordinària, però perd prestacions respecte a capped.

### Pàgina 34 — Profiling

```text
Nivell
Què audita
```

Res (per defecte)

Només les consultes lentes (> slowms)

Totes les consultes

Configuració

```text
db.setProfilingLevel(2)
// { was: 0, slowms: 100, sampleRate: 1, ok: 1 }
db.setProfilingLevel(1, 50)   // lentes > 50 ms
db.getProfilingStatus()
mongod --profile=1 --slowms=15
```

Treballant en local

El profiling no està disponible al clúster gratuït d'Atlas: usa una instal·lació local o Docker.

Llindar per defecte

MongoDB escriu al log les operacions que triguen més de 100 ms.

### Pàgina 35 — Consultar system.profile

Operacions lentes i últimes operacions

```text
db.system.profile.find({ millis: { $gt: 1000 } })
.sort({ ts: -1 })
db.system.profile.find().sort({ ts: -1 }).limit(10)
```

```text
Camp
Significat
```

op Tipus d'operació: query, insert, command…

```text
millis
Temps emprat en mil·lisegons
```

```text
ts
Timestamp de l'operació
```

```text
planSummary
Pla utilitzat (COLLSCAN, IXSCAN…)
```

Flux de treball

- Activa el profiler (nivell 1)

- Detecta les consultes lentes

- Analitza-les amb explain()

- Crea o ajusta l'índex

- Torna a mesurar

### Pàgina 36 — mongotop i mongostat

mongotop

Temps de lectura i escriptura per col·lecció, com l'ordre top d'UNIX.

mongostat

Operacions per segon de cada tipus a nivell de servidor: una instantània de què fa.

Cada 3 segons

```text
mongotop 3
ns              total  read  write
iabd.auditoria    0ms   0ms    0ms
iabd.usuari       0ms   0ms    0ms
```

Cada 5 segons

```text
mongostat 5
insert query update delete … conn
*0     1     *0     *0 …   21
```

### Pàgina 37 — Punts clau

explain()

```text
COLLSCAN vs IXSCAN: compara
documents examinats i retornats
```

Índexs composts

Prefixos per l'esquerra i regla ESR

Tipus d'índexs

```text
Parcials, únics, multiclau, text, TTL,
hash…
```

Cost dels índexs

Alenteixen escriptures i han de cabre a la RAM

Capped

```text
Buffer circular per a logs amb ordre
d'inserció
```

Profiling

system.profile, mongotop i mongostat

### Pàgina 38 — Referències

- Índexs a MongoDB (documentació oficial)

https://www.mongodb.com/docs/manual/indexes/

- Explain Results

https://www.mongodb.com/docs/manual/reference/explain-results/

- Query Plans

https://www.mongodb.com/docs/manual/core/query-plans/

- Regla ESR (Equality, Sort, Range)

https://www.mongodb.com/docs/manual/tutorial/equality-sort-range-guideline/

- Capped Collections

https://www.mongodb.com/docs/manual/core/capped-collections/

- Database Profiler

https://www.mongodb.com/docs/manual/tutorial/manage-the-database-profiler/

- Llibre MongoDB: The Definitive Guide, 3rd Edition (Bradshaw, Brazil i Chodorow)

- Llibre Mastering MongoDB 6.x, 3rd Edition (Alex Giamas)

índex

IXSCAN

IXSCAN

FETCH

explain()

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
