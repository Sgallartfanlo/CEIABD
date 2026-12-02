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

### Pàgina 2

**Índex**

Introducció 3 Índexs 3 Simples 8 Composts 14 Parcials 19 Únics 22 Multiclau 23 Altres tipus d'índexs 24 Gestionant índexs 25 Col·leccions limitades 29 Profiling 31 Referències 33

### Pàgina 3

**Introducció**

En aquesta sessió treballarem com millorar el rendiment respecte a l'accés i processament  de les dades a MongoDB.

**Índexs**

Els índexs són una part important de la gestió de bases de dades. Un índex en una base de dades és semblant a un índex d'un llibre; permet saltar directament a la part del llibre en comptes de passar les pàgines buscant el tema o la paraula que ens interessa.

En el cas de MongoDB, un índex és una estructura de dades que emmagatzema informació sobre els valors de determinats camps dels documents d'una col·lecció. Aquesta estructura permet recórrer les dades i ordenar-les de manera molt ràpida. Així, doncs, els índexs s'utilitzen tant en cercar un document com en ordenar les dades d'una consulta.

Com a idea base, utilitzar índexs millora el rendiment de les consultes.

Quan una col·lecció no conté un índex, en cercar un document, es realitzarà un escaneig de tota la col·lecció, el que es coneix com un collection scan, operació que té una complexitat lineal O(N), ja que la cerca d'un document és proporcional a la quantitat de documents de la col·lecció.

Preparant els exemples

Per als següents exemples, treballarem amb dues col·leccions diferents. (Grades i Zips)

Grades

D'una banda, utilitzarem la col·lecció de les 100.000 qualificacions que han obtingut  diferents estudiants en diferents treballs, exàmens o qüestionaris emmagatzemades a sample_training.grades.

Un exemple d'una qualificació seria:

### Pàgina 4

```text
> db.grades.findOne()
< {
"_id": ObjectId("56d5f7eb604eb380b0d8d8cf"),
"student_id": 0,
"scores": [
{
"type": "exam",
"score": 91.97520018439039
},
{
"type": "quiz",
"score": 95.80410375967175
},
{
"type": "homework",
"score": 89.62485475572984
},
{
"type": "homework",
"score": 51.621532832724846
}
],
"class_id": 350
}
Zips
```

I de l'altra, utilitzarem la col·lecció amb gairebé 30.000 poblacions (realment, informació sobre els codis postals) emmagatzemades a sample_training.zips.

Un exemple d’una població seria:

```text
> db.zips.findOne()
< {
"_id": ObjectId("5c8eccc1caa187d17ca6ed29"),
"city": "CLEVELAND",
"zip": "35049",
"loc": {
"y": 33.992106,
"x": 86.559355
},
"pop": 2369,
"state": "AL"
}
```

### Pàgina 5

Per comprovar l'impacte de l'ús d'índexs, començarem amb un exemple per veure com de ràpid es pot fer una consulta que té un índex respecte d'un que no en té.

Per analitzar el pla d'execució d'una consulta, podem fer servir el mètode explain() sobre un cursor:

```text
> db.grades.find({"student_id" : 0, "class_id": 7}).explain("executionStats")
```

```text
< {
```

```text
explainVersion: '1',
```

```text
queryPlanner: {
```

```text
namespace: 'sample_training.grades',
```

```text
indexFilterSet: false,
```

```text
parsedQuery: {
```

```text
'$and': [ { class_id: { '$eq': 7 } },{ student_id: { '$eq': 0 } } ]
```

```text
},
```

```text
queryHash: '3C69C349',
```

```text
planCacheKey: '3C69C349',
```

```text
maxIndexedOrSolutionsReached: false,
```

```text
maxIndexedAndSolutionsReached: false,
```

```text
maxScansToExplodeReached: false,
```

```text
winningPlan: {
```

```text
stage: 'COLLSCAN',
```

```text
filter: {
```

```text
'$and': [ { class_id: { '$eq': 7 } },{ student_id: { '$eq': 0 } } ]
```

```text
},
```

```text
direction: 'forward'
```

```text
},
```

```text
rejectedPlans: []
```

```text
},
```

```text
executionStats: {
```

```text
executionSuccess: true,
```

```text
nReturned: 1,
```

```text
executionTimeMillis: 104,
```

```text
totalKeysExamined: 0,
```

```text
totalDocsExamined: 100000,
```

```text
executionStages: {
```

```text
stage: 'COLLSCAN',
```

```text
filter: {
```

```text
'$and': [ { class_id: { '$eq': 7 } },{ student_id: { '$eq': 0 } } ]
```

```text
},
```

```text
nReturned: 1,
```

```text
executionTimeMillisEstimate: 37,
```

```text
works: 100001,
```

```text
advanced: 1,
```

```text
needTime: 99999,
```

```text
needYield: 0,
```

```text
saveState: 100,
```

```text
restoreState: 100,
```

```text
isEOF: 1,
```

```text
direction: 'forward',
```

```text
docsExamined: 100000
```

### Pàgina 6

```text
}
```

```text
},
```

```text
command: {
```

```text
...
```

```text
},
```

```text
serverInfo: {
```

```text
...
```

```text
},
```

```text
serverParameters: {
```

```text
...
```

```text
},
```

```text
ok: 1,
```

```text
'$clusterTime': {
```

```text
clusterTime: Timestamp({ t: 1694280295, i: 27 }),
```

```text
signature: {
```

```text
hash: Binary(Buffer.from("237c7c32a8e17870315a7b2a7eb95a61fd2cc581", "hex"), 0),
```

```text
keyId: 7230891675508277000
```

```text
}
```

```text
},
```

```text
operationTime: Timestamp({ t: 1694280295, i: 27 })
```

```text
}
```

explain

Pel que fa al mètode explain(), ens permetrà esbrinar si una consulta utilitza l'índex que esperem,és a dir si utilitza un índex en fer una projecció o ordenació de resultats, així com esbrinar  quina part del pla d'execució és més costós.

El pla d'execució torna molta informació, però ens centrarem en uns quants atributs per analitzar-ne el resultat.

A grosso modo podem observar com el resultat es divideix en dues parts:

- queryPlanner: mostra informació sobre la consulta, indicant el pla

guanyador a winningPlan

- winningPlan.stage: mostra informació de l'acció

realitzada. Pot prendre els valors:

- COLLSCAN: escaneig complet d'una col·lecció

- IXSCAN: escaneig a partir d'un índex

- FETCH: en recuperar documents

- SHARD_MERGE: en fusionar resultats de les particions

- executionStats: mostra estadístiques d'execució

### Pàgina 7

- 
executionTimeMillis: temps emprat

Del resultat obtingut, es pot observar mitjançant la propietat queryPlanner.winningPlan.stage que ha utilitzat un COLLSCAN, el que significa que  s'ha realitzat un escaneig complet de tota la col·lecció per trobar les dades, és a dir, no s'ha  fet servir cap índex a la consulta. Aquesta consulta només torna un document  ( executionStats.nReturned) però ha hagut d'escanejar els 100.000 existents  ( executionStats.totalDocsExamined)!

Quan busquem un element és molt més ràpid fer-ne un findOne que find, perquè  mentre find recorre tota la col·lecció, amb findOne quan trobi un document, el cursor  s'aturarà.

Per defecte, el camp _id està indexat. Així, buscarem el mateix document d'abans, però ara mitjançant el camp indexat:

```text
> db.grades.find({_id: ObjectId("56d5f7eb604eb380b0d8d8d3")}).explain("executionStats")
> {
queryPlanner : {
...
winningPlan : {
stage : "IDHACK"
},
rejectedPlans : [ ]
},
executionStats : {
executionSuccess : true,
nReturned : 1,
executionTimeMillis : 0,
totalKeysExamined : 1,
totalDocsExamined : 1,
executionStages : {
...
}
},
...
ok : 1,
...
}
```

Ara MongoDB només ha escanejat el document que ha tornat (executionStats.totalKeysExamined), i ha utilitzat un índex per accedir al camp _id (valor IDHACKa winningPlan.stage). En haver utilitzat un índex, hem evitat haver de mirar  més documents. Aquesta consulta s'ha fet més ràpidament (ja més documents més es nota  la diferència). Per descomptat, no sempre anem a buscar per la seva _id, així que veurem  com crear nous índexs.

Tota la informació sobre l'ús d'índexs amb MongoDB està disponible

### Pàgina 8

a https://www.mongodb.org/docs/manual/core/indexes/

**Simples**

Per crear un índex hem d'utilitzar el mètode createIndex({ <atribut> : <ordre> }). Si ho fem sobre un únic camp, es coneix com a índex simple.

Ordre als índexs

L'ordre dels índexs ( 1 per ascendent, -1 per a descendent) no importa per a un índex senzill,  però sí que tindrà un impacte als índexs compostos quan s'utilitzen per ordenar o amb una  condició de rang.

El camp sobre el qual es crea l'índex pot tenir valors únics o un rang de valors, així com un camp imbricat dins d'un altre document (utilitzarem la notació .).

Si volem crear un índex sobre la propietat class_id en ordre ascendent faríem el següent

(veiem que ens torna el nom de l'índex creat):

```text
> db.grades.createIndex( {"class_id":1} )
< class_id_1
```

Si ara tornem a executar la consulta sobre l'identificador de la classe, comprovarem com ara ja fa un IXSCAN sobre l'índex i després un FETCH dels documents i que no ha hagut de recórrer tots  els documents (passa de 100.000 a 213).

```text
> db.grades.find({"class_id" : 7}).explain("executionStats")
< {
queryPlanner : {
plannerVersion : '1',
...
winningPlan: {
stage: 'FETCH',
inputStage: {
stage: 'IXSCAN',
keyPattern: {
class_id: 1
},
indexName: 'class_id_1',
isMultiKey: false,
multiKeyPaths: {
class_id: []
},
isUnique: false,
isSparse: false,
```

### Pàgina 9

```text
isPartial: false,
indexVersion: 2,
direction: 'forward',
indexBounds: { class_id: [ '[7, 7]' ] }
}
},
rejectedPlans: []
},
executionStats: {
executionSuccess: true,
nReturned: 213,
executionTimeMillis: 9,
totalKeysExamined: 213,
totalDocsExamined: 213,
executionStages: {
stage: 'FETCH',
nReturned: 213,
...
}
},
...,
ok : 1
}
```

Índex sobre _id

Totes les col·leccions tenen creats un índex sobre el camp _id, el qual és únic encara que en visualitzar-lo no ens digui que ho sigui, ja que no permet que s'insereixin dos _id iguals.

Compte amb crear índexs “a lo boig "

Un aspecte a considerar dels índexs és que acceleren molt les cerques, però alenteixen les  insercions/modificacions i fa que la informació ocupi més espai al disc. Per això, cal considerar afegir índexs a les col·leccions on el nombre de lectures sigui més gran que el d'escriptures. Si passa al revés, l'ús d'índexs pot provocar un deteriorament del rendiment.

Tornem a la nostra consulta inicial on recuperàvem les qualificacions d'un estudiant

determinat d'una classe. Ara només tenim un índex sobre l'identificador de la classe, però  no sobre l'estudiant.

La pregunta és: quan li passem a la consulta més columnes que les que tenen índexs, serveix d'alguna cosa?

Si ara tornem a executar la consulta, veiem que ja no recorre tota la col·lecció, però  entenem què està fent?

### Pàgina 10

```text
> db.grades.find({"student_id" : 0, "class_id": 7}).explain("executionStats")
< {
explainVersion: '1',
queryPlanner: {
...
winningPlan: {
stage: 'FETCH',
filter: {
student_id: {
'$eq': 0
}
},
inputStage: {
stage: 'IXSCAN',
keyPattern: {
class_id: 1
},
indexName: 'class_id_1',
isMultiKey: false,
multiKeyPaths: {
class_id: []
},
isUnique: false,
isSparse: false,
isPartial: false,
indexVersion: 2,
direction: 'forward',
indexBounds: { class_id: [ '[7, 7]' ] }
}
},
rejectedPlans: []
},
executionStats: {
executionSuccess: true,
nReturned: 1,
executionTimeMillis: 0,
totalKeysExamined: 213,
totalDocsExamined: 213,
...
}
},
...
ok: 1,
}
```

En la planificació decideix fer una cerca del student_id 0 sobre el conjunt de dades  obtingudes després d'haver recorregut l'índex de la class_id 7, és a dir, primer recorre  l'índex (inputStage), i sobre el resultat obtingut, cerca aquest estudiant. Per això, recorre  213 documents i a posteriori torna l'únic document que compleix la condició.

Així doncs, quan tenim una consulta sobre diferents camps i algun conté un índex, primer

utilitzarà aquest índex per quedar-se amb un subconjunt de les dades, i sobre aquest  resultat continuarà filtrant les dades. Així, doncs, la resposta curta és sí.

### Pàgina 11

Però, i si creem l'índex sobre l'identificador i repetim la consulta, millorarà el rendiment?

```text
> db.grades.createIndex({"student_id":1})
< student_id_1
> db.grades.find({"student_id" : 0, "class_id": 7}).explain("executionStats")
< {
explainVersion: '1',
queryPlanner: {
...
winningPlan: {
stage: 'FETCH',
filter: {
class_id: {
'$eq': 7
}
},
inputStage: {
stage: 'IXSCAN',
keyPattern: {
student_id: 1
},
indexName: 'student_id_1',
isMultiKey: false,
multiKeyPaths: {
student_id: []
},
isUnique: false,
isSparse: false,
isPartial: false,
indexVersion: 2,
direction: 'forward',
indexBounds: { student_id: [ '[0, 0]' ] }
}
},
rejectedPlans: [
...
]
},
executionStats: {
executionSuccess: true,
nReturned: 1,
executionTimeMillis: 0,
totalKeysExamined: 10,
totalDocsExamined: 10,
...
},
...
ok: 1,
}
Aquesta vegada torna a repetir estratègia però amb l'índex d'estudiants (ja que torna menys
```

documents que l'índex de classes), de manera que ara només recorre 10 documents.

Si ens centrem en la línia 33 i els plans rebutjats (ara apareix emplenat perquè en tenir dos índexs, provarà amb cadascun per separat), veiem les diferents consultes alternatives que  ha

### Pàgina 12

generat MongoDB i que ha rebutjat per implicar un pitjor rendiment. Per exemple, tria

l'índex class_id_1 i després cerca l'estudiant 0 o prova a fer una conjunció ( AND_SORTED) dels dos índexs i després filtrar per la condició composta:

```text
rejectedPlans: [
```

```text
{
```

```text
stage: 'FETCH',
```

```text
filter: {
```

```text
student_id: {
```

```text
'$eq': 0
```

```text
}
```

```text
},
```

```text
inputStage: {
stage: 'IXSCAN',
```

```text
keyPattern: {
```

```text
class_id: 1
```

```text
},
indexName: 'class_id_1',
```

```text
isMultiKey: false,
```

```text
multiKeyPaths: {
```

```text
class_id: []
```

```text
},
```

```text
isUnique: false,
```

```text
isSparse: false,
```

```text
isPartial: false,
```

```text
indexVersion: 2,
```

```text
direction: 'forward',
```

```text
indexBounds: { class_id: [ '[7, 7]' ] }
```

```text
}
```

```text
},
```

```text
{
```

```text
stage: 'FETCH',
```

```text
filter: {
'$and': [ { class_id: { '$eq': 7 } },{ student_id: { '$eq': 0 } } ]
```

```text
},
```

```text
inputStage: {
stage: 'AND_SORTED',
```

```text
inputStages: [
```

```text
{
```

```text
stage: 'IXSCAN',
```

```text
keyPattern: {
```

```text
class_id: 1
```

```text
},
```

```text
indexName: 'class_id_1',
```

### Pàgina 13

```text
isMultiKey: false,
```

```text
multiKeyPaths: {
```

```text
class_id: []
```

```text
},
```

```text
isUnique: false,
```

```text
isSparse: false,
```

```text
isPartial: false,
```

```text
indexVersion: 2,
```

```text
direction: 'forward',
```

```text
indexBounds: { class_id: [ '[7, 7]' ] }
```

```text
},
```

```text
{
```

```text
stage: 'IXSCAN',
```

```text
keyPattern: {
```

```text
student_id: 1
```

```text
},
```

```text
indexName: 'student_id_1',
```

```text
isMultiKey: false,
```

```text
multiKeyPaths: {
```

```text
student_id: []
```

```text
},
```

```text
isUnique: false,
```

```text
isSparse: false,
```

```text
isPartial: false,
```

```text
indexVersion: 2,
```

```text
direction: 'forward',
```

```text
indexBounds: { student_id: [ '[0, 0]' ] }
```

```text
}
```

```text
]
```

```text
}
```

```text
}
```

```text
]
```

Treballant amb MongoDBCompass

A més de crear i consultar els índexs mitjançant l'intèrpret d'ordres de MongoDB, podem

utilitzar l'eina gràfica MongoDBCompass .

Una característica molt útil és la possibilitat de visualitzar el pla d’execució d’una forma gràfica i més còmoda. Per això, a la pestanya de consultes, si repetim la darrera consulta i premem a Explain, podem veure:

### Pàgina 14

Pla d'execució a MongoDB Compass

A la part esquerra, un graf amb els passos realitzats:

- Primer l'escaneig IXSCAN mitjançant l'índex student_id_1, el qual torna 10

documents.
- Del resultat, es realitza el FETCH que torna un únic document.

A la dreta, ens mostra un resum del rendiment, quantitat de documents i claus examinades així com el temps d'execució total.

**Composts**

Si volem aplicar un índex sobre més d'una propietat, podem crear índexs compostos,  indicant

les propietats separades per coma, de manera que l'índex agrupa per la primera  propietat, i després pel/s següent(s) camp(s), fins un màxim de 32 camps.

Així doncs, ara crearem un índex compost sobre l'identificador de l'estudiant i de la classe:

```text
> db.grades.createIndex({"student_id":1, "class_id":1})
```

### Pàgina 15

I veiem si canvia el seu comportament respecte dels dos índexs individuals:

```text
> db.grades.find({"student_id" : 0, "class_id": 7}).explain("executionStats")
```

```text
< {
```

```text
explainVersion: '1',
```

```text
queryPlanner: {
```

```text
...
```

```text
winningPlan: {
```

```text
stage: 'FETCH',
```

```text
inputStage: {
stage: 'IXSCAN',
```

```text
keyPattern: {
```

```text
student_id: 1,
```

```text
class_id: 1
```

```text
},
indexName: 'student_id_1_class_id_1',
```

```text
isMultiKey: false,
```

```text
multiKeyPaths: {
```

```text
student_id: [],
```

```text
class_id: []
```

```text
},
```

```text
isUnique: false,
```

```text
isSparse: false,
```

```text
isPartial: false,
```

```text
indexVersion: 2,
```

```text
direction: 'forward',
```

```text
indexBounds: { student_id: [ '[0, 0]' ], class_id: [ '[7, 7]' ] }
```

```text
}
```

```text
},
```

```text
rejectedPlans: [
```

```text
{
```

```text
stage: 'FETCH',
```

```text
filter: {
```

```text
class_id: {
```

```text
'$eq': 7
```

```text
}
```

```text
},
```

```text
inputStage: {
```

```text
stage: 'IXSCAN',
```

```text
keyPattern: {
```

```text
student_id: 1
```

```text
},
```

```text
indexName: 'student_id_1',
```

```text
isMultiKey: false,
```

```text
multiKeyPaths: {
```

```text
student_id: []
```

```text
},
```

```text
isUnique: false,
```

### Pàgina 16

```text
isSparse: false,
```

```text
isPartial: false,
```

```text
indexVersion: 2,
```

```text
direction: 'forward',
```

```text
indexBounds: { student_id: [ '[0, 0]' ] }
```

```text
}
```

```text
},
```

```text
{
```

```text
stage: 'FETCH',
```

```text
filter: {
```

```text
student_id: {
```

```text
'$eq': 0
```

```text
}
```

```text
},
```

```text
inputStage: {
```

```text
stage: 'IXSCAN',
```

```text
keyPattern: {
```

```text
class_id: 1
```

```text
},
```

```text
indexName: 'class_id_1',
```

```text
isMultiKey: false,
```

```text
multiKeyPaths: {
```

```text
class_id: []
```

```text
},
```

```text
isUnique: false,
```

```text
isSparse: false,
```

```text
isPartial: false,
```

```text
indexVersion: 2,
```

```text
direction: 'forward',
```

```text
indexBounds: { class_id: [ '[7, 7]' ] }
```

```text
}
```

```text
}
```

```text
]
```

```text
},
```

```text
executionStats: {
```

```text
executionSuccess: true,
```

```text
nReturned: 1,
```

```text
executionTimeMillis: 1,
```

```text
totalKeysExamined: 1,
```

```text
totalDocsExamined: 1,
```

```text
...
```

```text
}
```

```text
},
```

```text
...
```

```text
ok: 1,
```

```text
}
```

Podem observar com ara només examina una única clau i un document, utilitzant  l'índex student_id_1_class_id_1i que rebutja utilitzar els índexs simples, ja sigui el de  l'estudiant com

### Pàgina 17

el de la classe.

És important destacar que als índexs compostos, l'ordre dels índexs importa, i molt. Si fem una consulta que només utilitzi l'atribut class_id, l'índex compost no s'utilitzarà, ja que els identificadors de classes són realment índexs secundaris a partir de l'identificador de l'estudiant, i localitzar una classe implicaria tornar a recórrer tots els estudiants.

Però tornant a l'índex creat, si fem una consulta per ambdós camps, és igual l'ordre que utilitzem en la cerca que sempre utilitzarà l'índex. Això és, les següents consultes utilitzaran  el mateix índex student_id_1_class_id_1, ja que l'ordre dels camps a la consulta no importa:

```text
db.grades.find({"student_id" : 0, "class_id": 7})
db.grades.find({"class_id" : 7, "student_id": 0})
```

No és el mateix

No confondre els índexs compostos de fer 2 o més índexs sobre diferents propietats. Prefixos

Si creem un índex sobre els camps (A,B,C), l'índex s'utilitzarà per a les cerques sobre (A),  sobre la dupla (A,B)i sobre la terna (A,B,C). És a dir, els índexs es fan servir amb els  subconjunts per l'esquerra (prefixos) dels índexs compostos.

Si tenim diversos índexs candidats a l'hora d'executar, l'optimitzador de consultes  de MongoDB els farà servir en paral·lel i es quedarà amb el resultat del primer que  s'acabi. Més informació a https://www.mongodb.com/docs/manual/core/query-plans/

Per millorar l'espai i el rendiment en les insercions/modificacions, si tenim un índex compost sobre (A,B,C)i un de senzill sobre (A), és recomanable eliminar aquest últim, ja que el compost aconseguirà el mateix propòsit sense necessitat de duplicar la informació.

Regla ESR

La regla ESR defineix l'ordre a definir a l'hora de crear un índex compost, començant per la igualtat (Equality), després l'ordenació (Sort), i finalment el rang (Range).

Per exemple, per a la següent consulta

### Pàgina 18

```text
db.zips.find(
{ state: 'AL',
pop: { $gt: 10000 }
}).sort(
{ city: 1 }
)
```

La propietat state té la igualtat, pop: { $gt: 10000 } es basa en un rang i city es fa servir per ordenar.

Així, seguint la regla ESR, l'índex òptim seria:

```text
{ state: 1, city: 1, pop: 1 }
```

Més informació a https://www.mongodb.com/docs/manual/tutorial/equality-sort-range rule

Ordenant

Quan ordenem les dades mitjançant una operació sort, MongoDB intentarà utilitzar tots els índexs disponibles.

Amb els índexs simples, MongoDB pot recórrer l'índex en ambdues adreces, cap endavant

(forward) o cap enrere ( backward), donant igual l'ordre en què definim l'índex.

Convé entendre bé què passa quan ordenem per diversos camps. Per això, el que és recomanable és crear índexs compostos. Una característica dels índexs compostos és que podem utilitzar els seus prefixos per  ordenar els documents, i fins i tot podem filtrar i ordenar les consultes dividint l'índex  compost entre els predicats de filtratge i ordenació.

Per exemple, si tenim l'índex (A,B,C,D), podem fer una consulta que filtri per (A,B)i que  ordeni per (C), i utilitzaria l'índex compost.

A més, si l'ordre dels camps és invers, mentre l'ordre de l'índex al complet es respecti, se seguirà utilitzant l'índex, recorrent l'índex en mode backward (fet enrere) (en comptes del mode forward, cap endavant).

Per tant, en el cas dels índexs compostos, l'ordre en què es defineixen i el sentit és molt

### Pàgina 19

important.

Si tenim l'índex (A,-B, C, -D), l'índex compost s'utilitzarà tant per a:

```text
db.iabd.find({"A":"aaa"}).sort({"B":-1})
db.iabd.find({"A":"aaa", ).sort({"B":-1,"C":1})
db.iabd.find({"A":"aaa", "B":"bbb"}).sort({"C":1})
db.iabd.find({"A":"aaa", "B":"bbb"}).sort({"C":1, "D":-1})
db.iabd.find({"A":"aaa", ).sort({"B":-1,"C":1, "D":-1})
```

com per al seu invers:

```text
db.iabd.find({"A":"aaa", ).sort({"B":1,"C":-1})
db.iabd.find({"A":"aaa", "B":"bbb"}).sort({"C":-1})
db.iabd.find({"A":"aaa", ).sort({"B":1,"C":-1, "D":1})
```

però no para:

```text
db.iabd.find({"B":"bbb")
db.iabd.find({"A":"aaa", ).sort({"B":1,"C":1})
db.iabd.find({"A":"aaa", ).sort({"B":1,"C":-1, "D":-1})
```

**Parcials**

De vegades, per qüestions d’espai i rendiment en el manteniment, volem crear els índexs sobre un subconjunt dels documents d’una col·lecció. Per això, passarem a la  propietat partialFilterExpression el criteri que ha de complir l'índex parcial.

Si sobre la col·lecció zips volem posar un índex sobre l'estat únicament per als documents la

població dels quals és igual o superior a 5000, podem fer ús d'un índex parcial:

```text
db.zips.createIndex(
{"state":1},
{ partialFilterExpression: { "pop": { $gte: 5000 } } }
)
```

Només es farà servir l'índex quan fem una consulta sobre aquests camps i obtinguem un subconjunt de les dades emmagatzemades (la condició ha de ser tan o més restrictiva que la

### Pàgina 20

de la definició de l'índex). Per exemple:

```text
db.zips.find({"state":"AL") // No utilitza l’índex, no utilitza el filtre
db.zips.find({"state":"AL", "pop": { $lt: 4000 } }) // No utilitza l’índex, ja que
no compleix el filtre
db.zips.find({"state":"AL", "pop": { $gt: 6500 } }) // Si utilitza el filtre
```

Així doncs, si comprovem el pla d'execució veurem que sí que utilitza l'índex creat

```text
(provincia_1), que és un índex parcial (isPartial:true) i que no examina tots els documents
(només 229):
> db.zips.find({"state":"AL", "pop": { $gt: 6500 } }).explain("executionStats")
< {
explainVersion: '1',
queryPlanner: {
...
winningPlan: {
stage: 'FETCH',
filter: {
pop: { '$gt': 6500 }
},
inputStage: {
stage: 'IXSCAN',
```

```text
keyPattern: {
state: 1
},
indexName: 'state_1',
```

```text
isMultiKey: false,
multiKeyPaths: {
state: []
},
isUnique: false,
isSparse: false,
isPartial: true,
```

```text
indexVersion: 2,
direction: 'forward',
indexBounds: { state: [ '["AL", "AL"]' ] }
}
},
rejectedPlans: []
},
executionStats: {
executionSuccess: true,
nReturned: 188,
```

```text
executionTimeMillis: 0,
```

```text
totalKeysExamined: 229,
```

### Pàgina 21

```text
totalDocsExamined: 229,
```

```text
...
},
...
ok: 1,
}
```

L'avantatge d'utilitzar índexs parcials és que són més lleugers en la creació i el manteniment  i utilitzen menys espai que un índex sobre tots els possibles valors.

Dispersos

Un tipus especial d'índex parcial són els índexs dispersos (sparse), els quals  únicament indexen aquells documents que tenen el camp (fins i tot amb valor nul),  saltant aquells on el camp no existeix. Així doncs, aquestes dues sentències són equivalents:

```text
db.zips.createIndex({"state":1}, {sparse:true})
db.zips.createIndex({"state":1}, {partialFilterExpression:
{"state":{$exists: true}} })
```

Autoavaluació

Suposem que tenim els següents documents en una col·lecció anomenada 'people' amb els següents documents:

```text
> db.iabd.find()
< { "_id" : ObjectId("50a464fb0a9dfcc4f19d6271"), "nombre" : "Andreu", "cargo" : "Técnico" }
{ "_id" : ObjectId("50a4650c0a9dfcc4f19d6272"), "nombre" : "Aitor", "cargo" : "CEO" }
{ "_id" : ObjectId("50a465280a9dfcc4f19d6273"), "nombre" : "Marina" }x
```

I hi ha un índex definit de la següent manera:

```text
db.iabd.createIndex({cargo:1}, {sparse:1})
```

Si fem la següent consulta, quins documents apareixeran i per què?

```text
db.iabd.find({cargo:null})
```

### Pàgina 22

a) Cap document, ja que la consulta utilitza l'índex i no hi pot haver documents que no

continguin el camp carrec

b) Cap document, ja que la consulta carrec:null només troba documents que de manera

explícita tenen el càrrec a nul, independentment de l'índex.

c) El document Marina, ja que la consulta no utilitzarà l'índex

d) Tots els documents de la col·lecció, ja que tots compleixen carrec:null

**Únics**

Un índex únic és similar al que creem en qualsevol sistema de gestió de bases de dades, prohibint els valors duplicats per al camp indexat. MongoDB, per defecte, crea un índex únic  al camp _id per a cada col·lecció.

Per exemple, per a la col·lecció zips si volem assegurar-nos que no n'hi ha dos zip repetits podem fer crearem l'índex passant-li com a segon paràmetre {unique: true}:

```text
db.zips.createIndex( { "zip": 1 }, { unique: true } )
```

A més, un cop creat l'índex, no permetrà inserir valors duplicats.

En un índex compost, s'aconsegueix la unicitat entre les combinacions de valors de  tots els camps de l'índex. Per exemple, les operacions següents no infringeixen  l'índex únic, ja que les combinacions de nom i càrrec no es repeteixen:

```text
> db.iabd.createIndex( { "nombre": 1, "cargo": 1 }, { unique: true } )
> db.iabd.insert({"nombre": "Marina", "cargo": "Técnico"})
> db.iabd.insert({"nombre": "Marina", "cargo": "CEO"})
```

Dades duplicades

Si ja tenim una col·lecció amb dades duplicades, MongoDB no ens permetrà crear un índex

únic

### Pàgina 23

I què passa si inserim un document que no conté el camp indexat? Bé, el primer que inserim funcionarà. Però si inserim un segon document, no ho inserirà, ja que MongoDB emmagatzemarà com a nul el valor del primer document, i per al segon, es  queixarà que ja n'hi ha un amb aquest valor.

**Multiclau**

Preparant els exemples

```text
Per als exemples amb arrays treballarem amb la col·lecció de missatges de bloc
emmagatzemats a la col·lecció sample_training.posts. Un exemple de missatge seria:
{
"_id": {
"$oid": "50ab0f8bbcf1bfe2536dc40e"
},
"body": "Four score and seven years ago our fathers brought forth on this
continent a new nation...",
"permalink": "aBkusYpZxvbvJkgGjTDv",
"author": "machine",
"title": "Gettysburg Address",
"tags": [
"season", "rest", "viola", "saudi arabia", "difference",
"computer", "humor", "valley", "scene", "jute"
],
"comments": [
{
"body": "Lorem ipsum dolor sit amet...",
"email": "bONSPozL@irpkmUiT.com",
"author": "Flora Duell"
},
...
],
"date": {
"$date": "2012-11-20T05:05:15.264Z"
}
}
```

Per descomptat, podem crear índexs en propietats que formen part d'un array. Així, podem crear un índex sobre l'autor dels comentaris utilitzant:

```text
db.posts.createIndex( {comments.author:1} )
```

### Pàgina 24

Però a més també podem crear un índex sobre totes les etiquetes, la qual cosa indexa cada element de l'array, de manera que podem buscar per qualsevol objecte de l'array. Aquests tipus d'índexs es coneixen com a multiclau:

```text
db.posts.createIndex( {tags:1} )
```

Quan indexeu una propietat que és una matriu, es crea un índex multiclau per a tots els valors de la matriu en tots els documents. Internament, esteu creant un índex senzill per a cadascun dels valors. L'ús d'aquests índexs és el que fa que les consultes en documents incrustats funcionin tan ràpid.

```text
db.posts.find( {"tags": {"$all":["computer","humor"]} } )
```

És important destacar que només es poden crear índexs compostos multiclau quan només una de les propietats de l'índex compost és un array; és a dir, no hi pot haver dues propietats array en un índex compost, ja que provocaria un producte cartesià i el seu rendiment no seria escalable.

**Altres tipus d'índexs**

- Geoespacial, per treballar amb coordenades.

- Text, per cercar dins d'un camp:

```text
db.posts.createIndex({"body": "text"})
db.posts.createIndex({"body": "text"}, { default_language: "english" }) // o spanish
```

Poder cercar amb l'operador $text:

```text
db.posts.find( { $text: { $search: "seven" } })
```

Aquests índexs també poden ser compostos, sensibles o no a les majúscules, permetent delimitar els tokenitzadors , l'idioma, així com  assignar pes diferent a cada camp de l'índex.

- Insensibles a les majúscules (case insensitivity): permeten la realització de  consultes

### Pàgina 25

que realitzen comparacions de cadena sense tenir en compte  les majúscules. Per això, emprarem el paràmetre collation, indicant l'idioma  mitjançant locale i el nivell de comparació amb strength (per exemple, si volem  que ignori les titlles, dièresi, etc...):

```text
db.posts.createIndex( {title: 1}, {collation: { locale: 'en', strength: 2 }} )
```

- Comodí (wildcards) per crear índexs sobre camps els noms dels quals poden  canviar dins
d'una col·lecció, permetent realitzar consultes indexades en un  conjunt de camps desconegut.

```text
db.posts.createIndex( { "$**" : 1 } )
db.posts.createIndex( { "comments.$**" : 1 } )
```

- Hash, centrat en l'ús de sharding.

- TTL (Time-to-live): utilitzats per eliminar els documents passats un determinat  temps. Per
exemple, si volem que s'eliminin els posts que tenen més d'un any  de durada
(3600*24*365=31536000) faríem:

```text
db.posts.createIndex( { date: 1 }, { expireAfterSeconds: 31536000 } )
```

**Gestionant índexs**

En versions prèvies a la 4.4, els índexs es podien crear en foreground , de manera que en  crear un índex es bloquejaven tots els writers o en mode background que no penalitzava les escriptures però trigava més.

Actualment, s'utilitza un mecanisme optimitzat que és el mètode per defecte i ja no s'indica  si es fan a foreground o background .

Si en crear un índex, us volem indicar un nom, ho podem fer passant-li un segon paràmetre:

```text
db.grades.createIndex( { student_id: 1 }, { name: "student_idx" } )
```

Una col·lecció pot tenir fins a 64 índexs

### Pàgina 26

Un cop creats, podem consultar els índexs d'una determinada col·lecció mitjançant el mètode getIndexes():

```text
db.grades.getIndexes() // mostra els index de la colecció grades
```

Si veiem que no fem servir un índex o que el seu rendiment és pitjor, podem esborrar-lo emprant el mètode dropIndex(atribut):

```text
db.grades.dropIndex( {"student_id":1} ) // borra l’index indicant la propietat student_id
db.grades.dropIndex( "student_idx" ) // borra l’index pel seu nom
```

Rendiment

Pel que fa al rendiment, alguns dels operadors que no utilitzen els índexs eficientment són  els operadors $where, $nini $exists. Quan aquests operadors s'empren en una consulta cal  tenir en ment un possible coll d'ampolla quan la mida de les dades incrementi.

En explicar els índexs ja hem vist que podem obtenir informació sobre l'operació realitzada mitjançant el mètode explain().

L'atribut indexOnly ens diu si tota la informació que volem recuperar és a l'índex. Aquest atribut dependrà dels camps que voleu que em torni la consulta, si són un subconjunt de l'índex utilitzat.

Com que els índexs consumeixen espai en disc i memòria, és important vigilar-ne i planificar-ne l'ús, per no sobrepassar les prestacions del nostre sistema, de manera que només utilitzem índexs quan tinguem consultes que es repeteixen en el temps i que comencen a ser lentes.

Vigilar la RAM

Els índexs han de cabre en memòria .

Per esbrinar la mida dels índexs (en bytes):

```text
db.grades.stats() // obté estadístiques de la colecció
db.grades.totalIndexSize() // obté el tamany dels índex
```

Tot i això, si els índexs estan en disc, malgrat ser algorítmicament millors que no tenir, en  ser

### Pàgina 27

més grans que la RAM disponible, no s'obtenen beneficis per la penalització de la  paginació.

Molt de compte amb els índexs multiclau perquè creixen fàcilment, i si el document s'ha de moure a disc, el canvi suposa haver de canviar tots els punts d'índex de l'array. Encara que sigui més responsabilitat d'un administrador de bases de dades (DBA), els desenvolupadors hem de saber si l'índex caurà en memòria. Si no hi caben és millor no fer-los servir.

Autoavaluació

Hem actualitzat un document amb una clau anomenada etiquetes que fa que el document  s'hagi de moure a disc. Suposem que el document conté 10.000 etiquetes i que  l'array etiquetes està indexada amb un índex multiclau.

Quants elements s'han d'actualitzar a l'índex per acomodar el moviment?

Forçant índexs

Si en algun moment volem forçar l'ús d'un determinat índex en fer una consulta,  necessitarem

fer servir el mètode hint({camp:1}

Si volem que utilitzeu l'índex associat a la propietat twitter:

```text
db.iabd.find({nombre:"Bob", twitter:"bob"}).hint({twitter:1})
```

Si per algun motiu no volem fer servir índexs i forçar un escaneig de tota la col·lecció,

passarem l'operador $natural al mètode hint().

```text
db.iabd.find({nombre:"Bob", twitter:"bob"}).hint({$natural:1})
```

Si fem servir un hint sobre un índex sparse i no hi ha documents a tornar amb aquest índex perquè tots els seus camps són nuls, la consulta no tornarà res, encara que hi hagi  documents que sense aquest índex si compleixen els criteris.

Un cas particular que cal destacar és quan utilitzem els operadors $gt, $lt, $ne…, els quals provoquen un ús ineficient dels índexs, en haver de recórrer tota la col·lecció d'índexs. Si  fem una consulta sobre diversos atributs i en un d'ells fem servir $gt, $lto similar, és millor  fer un

### Pàgina 28

hint sobre la resta d'atributs que sí que tenen una selecció directa.

Per exemple, suposem que a la col·lecció de zips voldríem obtenir les poblacions de l'estat d'Alabama ( AL) que tenen una població compresa entre 10000 i 50000:

```text
db.zips.find({ "pop":{$gt:10000, $lte:50000}, "state":"AL" })
```

Per a aquesta consulta, suposant que tenim un índex tant a pop com a state, seria convenient fer el hint sobre el state:

```text
db.zips.find({ "pop":{$gt:10000, $lte:50000}, "state":"AL" }).hint({"state":1})
```

### Pàgina 29

**Col·leccions limitades**

Una col·lecció limitada (capped collection) és una col·lecció de mida fixa (per quantitat de documents o mida de la col·lecció), on es garanteix l'ordre natural de les dades, és a dir, l'ordre en què es van inserir.

Un cop s'omple la col·lecció, s'eliminen les dades més antigues, i les dades més recents s'afegeixen al final, de manera similar a un buffer circular, assegurant que l'ordre natural de  la col·lecció segueix el que es van inserir els registres.

Aquest tipus de col·leccions s'utilitzen per a logs i autoguardat d'informació, ja que el seu rendiment és molt alt per a insercions, permetent obtenir dades similars a "logs de l'última hora".

Es creen de manera explícita mitjançant el mètode createCollection, passant-li la mida  en bytes de la col·lecció i valor cappeda true. Per exemple, si volem crear una col·lecció per auditar dades de 20 KB faríem:

```text
db.createCollection("auditoria", {capped:true, size:20480})
```

Els documents que s'afegeixen a una col·lecció limitada es poden modificar, però no poden créixer en mida. Si passa, la modificació fallarà. A més, tampoc no es poden eliminar documents de la col·lecció. Per fer-ho, cal esborrar tota la col·lecció (drop) i tornar-la a  crear.

També podem limitar el nombre d'elements que es poden afegir a la col·lecció mitjançant el

paràmetre max en la creació de la col·lecció. Tanmateix, cal assegurar-se de disposar de  prou espai a la col·lecció per als elements que volem afegir. Si la col·lecció s'omple abans  que s'arribi al nombre d'elements, s'eliminarà l'element més antic de la col·lecció.

Si reprenem l'exemple anterior, però fixem el màxim a 100 elements, crearíem la col·lecció  de

la següent manera:

```text
db.createCollection("auditoria", {capped:true, size:20480, max:100})
```

L'intèrpret d'ordres de MongoDB ofereix la utilitat validate() per comprovar la consistència de la col·lecció, ja sigui limitada o no. Per comprovar l'estat de la col·lecció anterior faríem:

### Pàgina 30

```text
> db.auditoria.validate()
< {
ns: 'iabd.auditoria',
nInvalidDocuments: 0,
nNonCompliantDocuments: 0,
nrecords: 10,
nIndexes: 1,
keysPerIndex: { _id_: 10 },
indexDetails: { _id_: { valid: true } },
valid: true,
repaired: false,
warnings: [],
errors: [],
extraIndexEntries: [],
missingIndexEntries: [],
corruptRecords: [],
ok: 1
}
```

Si voleu consultar les dades d'una col·lecció limitada, els resultats  apareixeran a l'ordre d'inserció. Si volem obtenir-los en ordre invers, hem de passar  l'operador $natural al mètode sort():

```text
db.auditoria.find() // ordre natural
db.auditoria.find().sort({ $natural:-1 }) // ordre invers
```

Finalment, si volem esbrinar si una col·lecció és limitada, disposem del mètode isCapped():

```text
db.auditoria.isCapped() // true
```

Alternativament, podríem utilitzar un índex TTL dins d'una col·lecció ordinària, però  perdríem

part de les prestacions que ofereixen les col·leccions capped.

### Pàgina 31

**Profiling**

Treballant en local

Per poder treballar el profiling, no podem fer-ho mitjançant MongoDB Atlas. Per això, es recomana utilitzar una instal·lació en local o mitjançant un contenidor Docker.

MongoDB incorpora diverses eines per al control del rendiment.

Per exemple, la col·lecció db.system.profile auditarà les consultes executades. Podem  indicar el nivell de les consultes a auditar mitjançant tres nivells: 0(cap), 1(consultes  lentes), 2(totes les consultes)

Si volem que s'auditin totes les consultes, ho indicarem de la següent manera:

```text
> db.setProfilingLevel(2)
< { was: 0, slowms: 100, sampleRate: 1, ok: 1 }
```

El mètode setProfilingLevel() també admet un segon paràmetre per indicar el nombre  mínim de mil·lisegons de les consultes per ser auditades.

Per defecte, MongoDB automàticament escriu al log les consultes que triguen més de  100ms. Si volem indicar aquestes propietats en arrencar el dimoni, us passarem els  paràmetres --profilei/o --slowms:

mongod --profile=1 --slowms=15

Si en algun moment volem consultar l'estat del profiling podem utilitzar lo db.getProfilingStatus().

```text
> db.getProfilingStatus()
< { was: 2, slowms: 100, sampleRate: 1, ok: 1 }
```

Sobre les dades auditades, podem fer find sobre db.system.profile i filtrar pels camps

mostrats:

```text
db.system.profile.find({ millis : { $gt : 1000 } }).sort({ts : -1})
db.system.profile.find().limit(10).sort( { ts : -1 } ).pretty()
```

### Pàgina 32

Dins aquestes consultes alguns camps significatius són:

- op: tipus d'operació, ja sigui command, query, insert, …

- millis: temps emprat en l'operació

- ts: timestamp de l'operació

Podeu consultar tots els camps disponibles a http://docs.mongodb.org/manual/reference/database-profiler/ Altres eines per controlar el rendiment que s'executen en un terminal són:

- mongotop: similar a l'eina topde UNIX, mostra el temps emprat per MongoDB a les

diferents col·leccions, indicant tant el temps emprat en lectura com en  escriptures. Per això, si volem s'executi cada tres segons, en un terminal:

mongotop 3

```text
ns total read write 2024-10-12T11:00:17Z admin.atlascli 0ms 0ms 0ms
admin.system.version 0ms 0ms 0ms
config.collections 0ms 0ms 0ms
config.system.sessions 0ms 0ms 0ms
config.transactions 0ms 0ms 0ms
```

```text
iabd.auditoria 0ms 0ms 0ms
iabd.contacte 0ms 0ms 0ms
iabd.restaurants 0ms 0ms 0ms
iabd.system.profile 0ms 0ms 0ms
iabd.usuari 0ms 0ms 0ms
```

- mongostat: mostra el nombre d'operacions per cada tipus que es fan per segon  a

nivell de servidor, cosa que ens dóna una instantània dels que està fent el  servidor.

mongostat 5

```text
insert query update delete getmore command dirty used flushes vsize res qrw arw
net_in net_out conn time *0 *0 *0 *0 0 0|0 0.0% 7.6% 0 2.75G 399M 0|0 0|0 111b
59.8k 21 Oct 11 18:46:20.551 *0 1 *0 *0 0 2|0 0.1% 7.6% 0 2.75G 399M 0|0 0|0 329b
64.3k 21 Oct 11 18:46:25.550 *0 *0 *0 *0 0 1|0 0.1% 7.6% 0 2.75G 399M 0|0 0|0 259b
60.1k 21 Oct 11 18:46:30.550 *0 *0 *0 *0 0 2|0 0.1% 7.6% 0 2.75G 399M 0|0 0|0 289b
61.9k 21 Oct 11 18:46:35.540 *0 *0 *0 *0 0 3|0 0.1% 7.6% 0 2.75G 399M 0|0 0|0 353b
60.3k 21 Oct 11 18:46:40.547 *0 *0 *0 *0 0 2|0 0.1% 7.6% 0 2.75G 399M 0|0 0|0 246b
60.2k 21 Oct 11 18:46:45.547 *0 *0 *0 *0 0 1|0 0.1% 7.6% 0 2.75G 399M 0|0 0|0 112b
59.9k 21 Oct 11 18:46:50.545
```

### Pàgina 33

**Referències**

- Curs M201: MongoDB Performance de MongoDB University
- Llibre MongoDB: The Definitive Guide, 3rd Edition de Shannon Bradshaw , Eoin

Brazil i Kristina Chodorow.
- Llibre Mastering MongoDB 6.x-Third Edition d' Alex Giamas.
- Apunts Aitor Medrano (Curs IABD)

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
