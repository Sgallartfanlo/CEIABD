# MongoDB: introducció

> M5074 · Sistemes de Big Data · NoSQL  

## Com utilitzar aquests apunts

La primera part és una guia complementària amb explicacions i exemples didàctics. La segona conserva el desenvolupament del PDF, ordenat per pàgines i blocs de contingut, incloent-hi les consultes i els resultats textuals disponibles. Els resultats del material són exemples, no mesures noves. Les credencials de connexió s’han substituït per marcadors quan s’han detectat.

## Guia d'estudi ampliada

MongoDB organitza la informació en bases de dades, col·leccions i documents BSON. Una col·lecció no obliga tots els documents a tenir els mateixos camps; això no significa que no calgui dissenyar un esquema. La validació permet imposar restriccions. El límit de mida per document és de 16 MiB.

| SQL | MongoDB |
|---|---|
| Taula | Col·lecció |
| Fila | Document |
| Columna | Camp |
| SELECT | find() |
| INSERT | insertOne() / insertMany() |
| UPDATE | updateOne() / updateMany() |
| DELETE | deleteOne() / deleteMany() |

### Laboratori CRUD (exemple complementari)

```javascript
use iabd
 db.alumnes.insertMany([{nom:"Anna", edat:22, notes:[7,9]}, {nom:"Pau", edat:19, notes:[5,8]}])
 db.alumnes.find({edat:{$gte:20}}, {_id:0,nom:1})
 db.alumnes.updateOne({nom:"Anna"}, {$push:{notes:10}})
 db.alumnes.find({notes:{$elemMatch:{$gte:9,$lte:10}}})
 db.alumnes.find().sort({edat:1,_id:1}).limit(5)
 db.alumnes.deleteOne({nom:"Pau"})
```

La projecció selecciona camps, el filtre selecciona documents. `$elemMatch` exigeix que un mateix element compleixi totes les condicions. `$set` modifica camps sense reemplaçar tot el document. `$push` afegeix un element i `$addToSet` evita afegir-lo si ja existeix. El cursor permet recuperar resultats progressivament; no convé convertir col·leccions enormes en arrays.

### Repàs resolt

- Per què `"18"` i `18` no són equivalents? Perquè són tipus diferents.
- Què passa amb `_id`? Identifica el document i normalment es genera automàticament si no s'indica.
- Com es compten documents filtrats? `countDocuments(filtre)`.
- Per què limitar l'accés de xarxa? Una instància de laboratori sense autenticació no s'ha d'exposar públicament.

---

## Desenvolupament del material original

### Pàgina 2 — Objectius

- Entendre el model documental de MongoDB: bases de dades,

col·leccions i documents BSON

- Posar en marxa MongoDB amb Docker o Mongo Atlas i connectar-s'hi

amb mongosh

- Conèixer les eines de MongoDB: Database Tools, Compass i

l'extensió de VS Code

- Recuperar dades amb find: criteris, operadors, projeccions, arrays,

dates i cursors

- Modificar i esborrar documents amb els operadors d'actualització i

d'arrays

### Pàgina 3 — Què és MongoDB?

Una de les bases de dades NoSQL més conegudes. Segueix un model documental on els documents es basen en JSON (mongodb.com).

Esquemes dinàmics

Documents d'una mateixa col·lecció poden tenir atributs diferents. L'esquema creix a mesura que s'insereixen dades.

Joins amb $lookup

Inicialment el suport de joins era limitat; des de la versió 5.1, $lookup també funciona amb col·leccions particionades.

Atomicitat per document

Inserir o actualitzar un document sencer és una sola operació atòmica. Les transaccions entre documents les gestiona el driver.

huMONGOus: el nom ve de la paraula anglesa humongous, que significa gegantí o enorme.

### Pàgina 4 — Conceptes: base de dades, col·lecció, document

Base de dades

Col·leccions

Documents

Clau : valor

Elements de MongoDB

```text
MongoDB
Equivalent
relacional
Descripció
```

```text
Base de dades
Base de dades
Contenidor d'alt nivell (0 o més
per instància)
```

```text
Col·lecció
Taula
```

```text
Normal o capped (mida fixa,
sobreescriu les dades
antigues)
```

```text
Document
Fila / registre
Sense esquema fix
```

```text
Camp
Columna
Parella clau/valor
```

També suporta índexs, com qualsevol SGBDR. Tota consulta torna un cursor que permet comptar, ordenar, limitar o saltar documents.

### Pàgina 5 — BSON: Binary JSON

Especificació BSON (bsonspec.org)

Internament, MongoDB emmagatzema els documents en BSON, un format binari que és un superset de JSON:

Dades binàries

```text
Permet emmagatzemar
dades en binari (BinData).
```

Tipus nous

```text
ObjectId, Date, Timestamp,
Decimal128…
```

Restriccions d'un document

Màxim 16 MB · _id reservat a la clau primària · des de 5.0 els noms poden contenir $ i ., però millor evitar-ho

### Pàgina 6 — Un document BSON

Objecte JavaScript a mongosh

```text
var jo = {
nom: "Francesc",
cognoms: "Barragan",
dataNaix: new Date("Aug 1, 1975"),
aficions: ["programació",
"videojocs", "bàsquet"],
casat: true,
fills: 1,
contacte: {
twitter: "@francescbarragan",
email: "fbarragan@sapalomera.cat"
},
dataCreacio: new Timestamp()
}
```

A més, MongoDB:

No garanteix l'ordre dels camps

És sensible als tipus de dades

És sensible a les majúscules

Tres documents diferents

{"edat": "18"}  {"edat": 18}  {"Edat": 18}

### Pàgina 7 — Posada en marxa

**Instal·lació, connexió i eines**

### Pàgina 8 — Tres productes

Mongo Atlas

```text
Plataforma cloud amb un clúster
gratuït de 512 MB (3 nodes
compartits).
```

Community Edition

```text
Versió gratuïta on-premise per a
Windows, macOS i Linux.
```

Enterprise Advanced

```text
Versió de pagament: suport,
monitorització i seguretat avançades,
administració automatitzada.
```

Descàrrega de la versió Community: mongodb.com/try/download/community. El dimoni escolta per defecte al port 27017.

### Pàgina 9 — Instal·lació amb Docker

Arrencar el contenidor

```text
docker run -p 127.0.0.1:27017:27017 \
--name iabd-mongo -d mongo
```

Descarregar les dades d'exemple

curl https://atlas-education.s3.amazonaws.com/sampledata.archive \ -o sampledata.archive docker cp sampledata.archive iabd-mongo:/tmp

Entrar al contenidor i restaurar

```text
docker exec -it iabd-mongo bash
mongorestore --archive=/tmp/sampledata.archive
mongosh
show dbs
```

Portàtil sense suport AVX?

Cal una versió anterior a la 5.0:

mongo:4.4

Resultat

```text
show dbs mostra sample_airbnb,
sample_mflix, sample_training…
```

### Pàgina 10 — Mongo Atlas

Elecció del clúster gratuït (Shared)

1. Registre i qüestionari d'ús

2. Crear el clúster gratuït: AWS, regió de París (eu-west-3), nom
Cluster0

3. Usuari i contrasenya (Security → Database Access) i accés des
de qualsevol IP 0.0.0.0 (Network Access)

4. Load Sample Dataset des del menú … i Browse Collections

5. Connect → cadena de connexió

Format de la cadena de connexió

mongodb+srv://<usuari>:<contrasenya>@host/basededades

### Pàgina 11 — L'intèrpret mongosh

Client de línia d'ordres que fa servir JavaScript per interactuar amb la base de dades (abans s'anomenava mongo).

Sense paràmetres es connecta a la base de dades test de localhost.

Local (Docker)

```text
docker exec -it iabd-mongo bash
mongosh sample_training
```

Mongo Atlas

```text
mongosh "mongodb+srv://cluster0.xxxx.mongodb.net/" \
--apiVersion 1 --username iabd
```

show dbs

```text
sample_training> show dbs
admin                40.00 KiB
config              108.00 KiB
local                40.00 KiB
sample_airbnb        52.08 MiB
sample_analytics      9.39 MiB
sample_geospatial   976.00 KiB
sample_mflix         94.77 MiB
sample_restaurants    5.63 MiB
sample_training      40.54 MiB
sample_weatherdata    2.38 MiB
```

Només l'intèrpret: mongodb.com/try/download/shell

### Pàgina 12 — MongoDB Database Tools

```text
Eina
Per a què serveix
Exemple
```

```text
mongoimport
Importar JSON, CSV o TSV a una col·lecció
mongoimport -d iabd -c gent --file gent.json
```

CSV/TSV amb capçalera mongoimport --type tsv -d test -c poblacio --headerline --drop pob.tsv

mongoexport Exportar una col·lecció a JSON/CSV mongoexport -d iabd -c gent -o gent.json

mongodump Còpia binària (BSON) de la base de dades mongodump --db=iabd --out=dump/

```text
mongorestore
Restaurar una còpia BSON
mongorestore --db=iabd dump/iabd
```

```text
bsondump
Convertir BSON a JSON llegible
bsondump fitxer.bson > fitxer.json
```

Per treballar des d'una aplicació cal un driver: MongoDB en té d'oficials per a gairebé tots els llenguatges (al curs, Python).

### Pàgina 13 — Eines gràfiques i monitorització

MongoDB Compass: esquema d'una col·lecció

MongoDB Compass

IDE oficial: explorar dades, esquemes, agregacions, índexs i un panell mongosh integrat.

MongoDB for VS Code

Extensió per recórrer col·leccions i provar ordres en un playground.

mongostat i mongotop

Estat i estadístiques de rendiment del servidor. A Atlas, integrades al panell.

### Pàgina 14 — Hola MongoDB

**Primeres ordres amb mongosh**

### Pàgina 15 — La primera inserció

use iabd

Canvia (o crea) la base de dades activa

```text
db.people.insertOne({nom:"Bob", edat:30, professio:"Mecànic"})
```

Crea la col·lecció i hi insereix un document

```text
db.people.findOne()
```

Recupera un document per comprovar-ho

Resposta de insertOne

```text
{
acknowledged: true,
insertedId: ObjectId('68e61b2a98979cba8fce5f47')
}
```

Resultat de findOne

{ _id: ObjectId('68e61b2a98979cba8fce5f47'), nom: 'Bob', edat: 30, professio: 'Mecànic' }

Totes les instruccions segueixen el patró db.nomCol·lecció.operació()

### Pàgina 16 — Ordres útils de l'intèrpret

```text
Ordre
Funció
```

```text
show dbs
Bases de dades existents
```

```text
show collections
Col·leccions de la BD actual
```

```text
db
Base de dades en ús
```

```text
db.dropDatabase()
Elimina la BD actual
```

```text
db.help()
Ordres disponibles
```

```text
db.version()
Versió del servidor
```

Esquema flexible

jo = { nom: "Anna", edat: 30 } db.people.insertOne(jo) jo.professio = "Informàtica" delete jo._id ** No necessari amb el nou mongosh db.people.insertOne(jo) db.people.find() db.people.countDocuments()

Dos documents de la mateixa col·lecció amb esquemes diferents, sense haver definit res abans.

### Pàgina 17 — Utilitzant JavaScript

Executar un script des de mongosh

```text
load("scripts/dades.js")
load("/data/db/scripts/dades.js")
```

Des de la línia d'ordres

```text
mongosh iabd dades.js
```

Compte

Les rutes relatives es resolen des d'on s'ha llançat mongosh.

A Compass no es pot usar load().

Instruccions en diverses línies

```text
for (var i = 0; i < 10; i++) {
db.espies.insertOne({
"nom": "James Bond " + i,
"agent": "00" + i
});
}
```

```text
> db.espies.find()
[ { _id: ObjectId("6317…2d8"),
nom: 'James Bond 0', agent: '000' },
{ _id: ObjectId("6317…2d9"),
nom: 'James Bond 1', agent: '001' },
… ]
```

### Pàgina 18 — ObjectId

L'atribut _id és únic dins la col·lecció i fa de clau primària. Per defecte és un ObjectId, un tipus BSON de 12 bytes:

```text
4 bytes
timestamp
```

```text
5 bytes
valor aleatori per màquina i procés
```

```text
3 bytes
comptador
```

Data de creació del document

```text
> db.people.findOne()._id
< ObjectId("6316fc938cc2bc168bfed066")
> db.people.findOne()._id.getTimestamp()
< ISODate("2025-09-06T07:53:55.000Z")
```

Global, únic i immutable

Un cop un document té _id, no es pot modificar. Si no l'indiquem, MongoDB en crea un automàticament.

No l'utilitzis per ordenar: els ObjectId els genera el driver, no el servidor.

### Pàgina 19 — _id personalitzat i tipus de dades

Identificador explícit

```text
> db.people.insertOne({_id: 4, nom: "Marina", edat: 18})
< { acknowledged: true, insertedId: 4 }
```

Un document com a _id

```text
> db.people.insertOne({
_id: {nom: 'Bob', cognoms: 'Bob', twitter: '@bob'},
ciutat: 'Blanes'})
< { acknowledged: true,
insertedId: { nom: 'Bob', cognoms: 'Bob',
twitter: '@bob' } }
```

Si posem _id nosaltres

MongoDB no hi afegeix cap ObjectId. Hem d'assegurar que sigui únic (números, cadenes, documents…).

Compte amb els tipus

edat: 14 (enter) no és el mateix que edat: "14" (text).

### Pàgina 20 — Recuperant dades

**find, operadors, projeccions, arrays, dates i cursors**

### Pàgina 21 — find i findOne

Tots els documents (cursor)

```text
db.people.find()
```

Només un document

```text
db.people.findOne()
```

El cursor

find() torna un cursor: la consola en mostra 20 documents i amb ‘it’ continua iterant.

Dades d'exemple: sample_training.trips, 10.000 viatges de Citi Bike (Nova York).

use sample_training · db.trips.findOne()

### Pàgina 22 — Criteris i operadors de comparació

Diversos criteris (AND)

```text
db.trips.find({'start station id': 405, 'end station id': 146})
```

Sintaxi

```text
db.<col·lecció>.find({ <camp>: { <operador>: <valor> } })
```

Exemples

// menys de 5 minuts db.trips.find({ tripduration: {$lt: 300} }) // entre 3 i 5 minuts db.trips.find({ tripduration: {$gt: 180, $lte: 300} }) // no subscriptors db.trips.find({ usertype: {$ne: "Subscriber"} }) // operadors en camps diferents db.trips.find({ tripduration: {$lt: 90}, usertype: {$ne: "Subscriber"} })

```text
Comparador
Operador
```

```text
igual
$eq
```

```text
diferent
$ne
```

```text
menor que (<)
$lt
```

```text
menor o igual (≤)
$lte
```

```text
més gran que (>)
$gt
```

```text
més gran o igual (≥)
$gte
```

```text
Les cadenes es comparen en ordre UTF-8:
majúscules i minúscules no són iguals.
```

### Pàgina 23 — $exists, $not i polimorfisme

El camp existeix (≈ NOT NULL)

```text
db.people.find({ edat: {$exists: true} })
```

Edat que NO és múltiple de 5

```text
db.people.find({ edat: {$not: {$mod: [5, 0]}} })
```

Per què $exists?

Amb esquema flexible, un document pot tenir un camp i un altre no. $exists és l'equivalent a la condició de valor no nul.

Polimorfisme: antipatró

No desis en un mateix camp enters i cadenes: en comparar per recuperar dades, no es poden barrejar tipus.

### Pàgina 24 — Expressions regulars i cerca de text

Estacions que contenen «Central Park»

```text
db.trips.find({"start station name": /Central Park/}).count()
db.trips.find({"start station name": /central park/i}).count()
db.trips.find({"start station name":
{$regex: /central park/i}}).count()
```

Mongo Atlas Search

```text
Producte per a cerques intensives de
text: més rendiment i funcionalitat que
les expressions regulars.
```

On-premise

Índexs de text i l'operador $text.

Operadors de text

- /patró/: forma curta

- $regex: forma explícita

- /…/i: sense distingir majúscules

- $text: cerca amb índex de text

### Pàgina 25 — $expr, $type i $where

$expr: viatges que comencen i acaben a la mateixa estació

```text
db.trips.find({ $expr: {
$eq: ["$end station id", "$start station id"] } })
```

Amb $ davant el nom d'un camp en referenciem el valor: "$end station id". Permet comparar camps d'un mateix document.

$type: filtra pel tipus del camp

```text
db.trips.find({"start station name": {$type: "string"}})
```

$expr

Expressions d'agregació dins d'una consulta: variables, condicions, comparació entre camps.

$where

```text
Expressió JavaScript. No recomanat: no
aprofita els índexs.
```

### Pàgina 26 — Projecció de camps

Mostra tripduration (i _id per defecte)

```text
> db.trips.find({'start station id': 405,
'end station id': 146}, {tripduration: 1})
< { _id: ObjectId("572bb8222b288919b68ad191"),
tripduration: 1143 }
```

Amagant _id

```text
> db.trips.find({'start station id': 405,
'end station id': 146}, {tripduration: 1, _id: 0})
< { tripduration: 1143 }
```

Segon paràmetre de find

Document amb els camps a mostrar (1/true) o a amagar (0/false).

_id es mostra sempre si no diem el contrari.

No barregis 1 i 0 (excepte per a _id)

```text
db.<col·lecció>.find({ <consulta> }, { <camp1>: 1, <camp2>: 1 })   // inclusió
db.<col·lecció>.find({ <consulta> }, { <camp1>: 0, <camp2>: 0 })   // exclusió
```

### Pàgina 27 — Condicions compostes: $and, $or, $nor, $in

Operadors prefix amb un array de condicions

```text
db.trips.find({ $or: [{'start station id': 405},
{'start station id': 146}] })
db.trips.find({ $or: [{tripduration: {$lte: 70}},
{tripduration: {$gte: 3600}}] })
// equivalents:
db.trips.find({'start station id': 405, 'end station id': 146})
db.trips.find({ $and: [{'start station id': 405},
{'end station id': 146}] })
```

$in (i la negació $nin)

```text
db.trips.find({ "birth year": {$in: [1977, 1980]} })
```

$nor és la negació de $or: torna els documents que no compleixen cap condició. $and gairebé no cal: n'hi ha prou de posar els criteris junts.

Consell de rendiment

AND (conjuntiva): filtra primer el conjunt més petit

OR (disjuntiva): filtra primer el conjunt més gran

Ordre de filtratge dels criteris A, B i C

### Pàgina 28 — Documents imbricats

sample_training.posts (500 missatges d'un blog)

```text
> db.posts.findOne()
< { _id: ObjectId("50ab0f8bbcf1bfe2536dc3f9"),
body: 'Amendment I\n<p>Congress shall …',
permalink: 'aRjNnLZkJkTyspAIoRGe',
author: 'machine',
title: 'Bill of Rights',
tags: ['santa', 'xylophone', 'math',
'dream', 'action'],
comments: [
{ body: 'Lorem ipsum dolor …',
email: 'HvizfYVx@pKvLaagH.com',
author: 'Santiago Dollins' },
… ],
date: 2012-11-20T05:05:15.231Z }
```

Notació punt

Per accedir a un camp d'un subdocument: comments.author. No importa el nivell ni l'ordre dels camps.

Missatges amb un comentari de l'autor

```text
db.posts.find({
title: 'Bill of Rights',
"comments.author": 'Santiago Dollins' })
```

El nom amb punt ha d'anar entre cometes.

### Pàgina 29 — Consultes sobre arrays

```text
Operador
Funció
```

```text
$all
Conté tots els valors (qualsevol ordre)
```

```text
$in / $nin
Conté algun / cap dels valors
```

$elemMatch Algun element compleix tots els criteris

```text
$size
Nombre d'elements de l'array
```

```text
$slice
Projecció: només n elements
```

Exemples sobre posts

```text
db.posts.find({tags: {$all: ["dream", "action"]}})
db.posts.find({tags: {$in:  ["dream", "action"]}})
```

```text
db.posts.find({comments: {$elemMatch: {
author: "Santiago Dollins",
email: "xnZKyvWD@jHfVKtUh.com"}}})
```

```text
db.posts.find({tags: {$size: 10}})
```

// 3 etiquetes i 2 comentaris db.posts.find({title: "US Constitution"}, {comments: {$slice: 2}, tags: {$slice: 3}})

Per veure només els comentaris d'un autor, repeteix el $elemMatch també a la projecció.

### Pàgina 30 — Parlem de dates

Date, Timestamp i ISODate

var dates = { avui: new Date(), aniversari: new Date("Oct 3, 1977"), iniciCurs: new Date("2025-10-01"), ara: new Timestamp(), araISO: ISODate(), capDany: ISODate("2025-12-31T00:00:00.000Z") }

Ordenar i filtrar per rang

```text
db.posts.find({author: "machine"}, {date: 1})
.sort({date: 1}).limit(3)
```

```text
db.posts.countDocuments({author: "machine",
date: {$gt:  ISODate("2012-11-20T05:05:00Z"),
$lte: ISODate("2012-11-20T05:05:16Z")}})
// 229
```

$dateToString en projectar

```text
db.posts.findOne({author: "machine"}, {
title: 1,
data: { $dateToString:
{ date: "$date", format: "%Y-%m-%d" } }
})
< { _id: ObjectId("50ab0f8b…"),
title: 'Bill of Rights',
data: '2012-11-20' }
```

Les dates es consulten com qualsevol tipus

$gt, $lte, sort… funcionen igual.

### Pàgina 31 — Valors diferents: distinct

Tots els valors diferents d'un camp

```text
> db.trips.distinct('usertype')
< [ 'Customer', 'Subscriber' ]
```

Amb un criteri de filtratge

```text
> db.trips.distinct('usertype', {"birth year": {$gt: 1990}})
< [ 'Subscriber' ]
```

Paràmetres

- 1r: nom del camp

- 2n (opcional): consulta que filtra els documents

Torna un array, no un cursor: no s'hi poden encadenar sort ni limit.

### Pàgina 32 — Cursors

```text
Mètode
Ús
On s'executa
```

```text
cur.hasNext()
Queden elements?
Client
```

```text
cur.next()
Següent document
Client
```

```text
cur.limit(n)
Limita a n resultats
Servidor
```

```text
cur.sort({camp: 1})
Ordena: 1 asc., -1 desc.
Servidor
```

```text
cur.skip(n)
Salta n elements
Servidor
```

La consulta no s'executa fins que el cursor fa next() o hasNext().

Encadenant find, sort, skip i limit

```text
// els 3 viatges més llargs
db.trips.find()
.sort({tripduration: -1})
.limit(3)
```

```text
// filtrant abans
db.trips.find({usertype: "Customer"})
.sort({tripduration: -1})
.limit(3)
```

```text
// paginació: 3a pàgina de 10
db.trips.find({usertype: "Customer"})
.sort({tripduration: -1})
.skip(20).limit(10)
```

### Pàgina 33 — Comptant documents

countDocuments

{"birth year": 1977}

countDocuments

```text
{"birth year": 1977,
tripduration: {$lt: 600}}
```

**10.000**

estimatedDocumentCount

()  sense filtre

estimatedDocumentCount()

Fa servir les metadades de la col·lecció: molt ràpid, però no admet filtre i torna el total.

count(): deprecated

```text
db.trips.find({"birth year": 1977,
tripduration: {$lt: 600}}).count()
```

### Pàgina 34 — Modificant i esborrant documents

**insert, update, replace, delete**

### Pàgina 35 — Inserir i actualitzar

insertMany: un array de documents

```text
db.people.insertMany([
{nom: "Francesc Barragan", edat: 45, professio: "Professor"},
{nom: "Albert Barragan, edat: 45, professio: "Professor"},
{nom: "Josep Barragan", edat: 12, professio: "Estudiant"}])
```

updateOne / updateMany (criteri, canvis)

```text
db.people.updateOne({nom: "Bob"},
{$set: {nom: "Alice", professio: "Estudiant", salari: 123456}})
```

Resposta

{ acknowledged: true, insertedId: null, matchedCount: 1, modifiedCount: 1, upsertedCount: 0 }

Operadors obligatoris

Abans es podia passar un document que reemplaçava tots els camps. Ara updateOne/updateMany exigeixen operadors com $set.

upsert = update + insert

```text
db.people.updateOne({nom: "Bob Alice"},
{$set: {nom: "Alice Bob", twitter: "@bobalice"}},
{upsert: true})
```

Si no troba cap document, sense upsert no fa res.

### Pàgina 36 — Operadors d'actualització

```text
Operador
Funció
```

```text
$set
Modifica (o crea) camps
```

```text
$inc
Incrementa o decrementa
```

```text
$unset
Elimina un camp
```

```text
$rename
Reanomena camps
```

```text
$mul
Multiplica
```

```text
$min / $max
Actualitza si és menor / major
```

```text
$currentDate
Posa la data actual
```

Exemples

```text
db.people.updateOne({nom: "Bob"},
{$set: {salari: 1000000}})
```

```text
db.people.updateOne({nom: "Alice"},
{$inc: {salari: 1000}})
db.people.updateOne({nom: "Bob"},
{$inc: {salari: -500}})
```

```text
db.people.updateOne({nom: "Alice"},
{$unset: {twitter: ''}})
```

```text
db.people.updateMany({_id: 1},
{$rename: {'nickname': 'alias',
'cell': 'mobil'}})
```

### Pàgina 37 — Reemplaçar i control de concurrència

replaceOne: substitueix tot el document

```text
db.people.replaceOne({nom: "Bob"},
{nom: "Bob",
cognoms: "Bob",
aficions: ["bàsquet", "videojocs", "spiderman"]})
```

Actualitzacions múltiples

- No són atòmiques en conjunt (excepte amb transaccions des del

driver): hi pot haver pauses (yielding).

- Cada document, però, és atòmic: cap quedarà a mitges.

findAndModify: cercar i modificar atòmicament

```text
db.people.findAndModify({
query: {nom: "Alice"},
update: {$inc: {salari: 100, edat: -30}},
new: true
})
```

Opció new

- Per defecte torna el document abans del canvi.

- new: true torna el document modificat.

- Ús típic: comptadors.

### Pàgina 38 — Actualitzacions sobre arrays

```text
Operador
Propòsit
```

```text
$push
Afegeix un o més elements
```

```text
$addToSet
Afegeix sense duplicats
```

```text
$pull
Elimina un element
```

```text
$pullAll
Elimina diversos elements
```

```text
$pop
Elimina el primer (-1) o l'últim (1)
```

Document de partida

```text
db.enllacos.insertOne({
titol: "www.google.es",
tags: ["mapes", "videos"]})
```

Exemples sobre la col·lecció enllacos

const q = {titol: "www.google.es"} db.enllacos.updateMany(q, {$push: {tags: "blog"}}) db.enllacos.updateMany(q, {$push: {tags: {$each: ["calendari", "email", "mapes"]}}}) // tags: [mapes, videos, blog, calendari, email, mapes]

```text
db.enllacos.updateMany(q, {$addToSet: {tags: "cercador"}})
db.enllacos.updateMany(q,
{$addToSet: {tags: {$each: ["drive", "traductor"]}}})
```

```text
db.enllacos.updateMany(q, {$pull: {tags: "traductor"}})
db.enllacos.updateMany(q,
{$pullAll: {tags: ["calendari", "email"]}})
db.enllacos.updateMany(q, {$pop: {tags: -1}})
```

### Pàgina 39 — Operador posicional

Canviar el 80 per 82

{ _id: 1, notes: [80, 85, 90] }

```text
db.students.updateOne({_id: 1, notes: 80},
{$set: {"notes.$": 82}})
```

Camp d'un document dins un array

{ _id: 4, notes: [ {nota: 80, mitja: 75}, {nota: 85, mitja: 90}, {nota: 90, mitja: 85} ] }

```text
db.students.updateOne({_id: 4, "notes.nota": 85},
{$set: {"notes.$.mitja": 89}})
```

```text
$
Primer element que compleix el filtre
```

```text
$[]
Tots els elements de l'array
```

$[id] Els elements que compleixen arrayFilters

Documentació: docs.mongodb.com/manual/reference/operator/update-array/

### Pàgina 40 — Esborrant documents

deleteOne / deleteMany (criteri)

```text
db.people.deleteOne({nom: "Bob"})
db.people.deleteMany({nom: "Alice"})
```

Esborrar tota la col·lecció (i els índexs)

```text
db.people.drop()
```

Esborrar la base de dades actual

```text
db.dropDatabase()
```

Sense paràmetres

deleteOne esborra el primer document; deleteMany tota la col·lecció.

Referències òrfenes

Les referències al document esborrat continuen existint: cal eliminar-les o modificar-les a mà.

Eliminar un camp no és un esborrament: és una actualització amb $unset.

### Pàgina 41 — Punts clau per recordar

Model BD → col·leccions → documents BSON (màx. 16 MB) amb esquema dinàmic

_id Clau primària única i immutable; per defecte un ObjectId de 12 bytes

find Criteris amb operadors ($gt, $in, $or, $elemMatch…), projecció i cursor

Cursor sort, skip i limit s'executen al servidor abans de recórrer-lo

update Sempre amb operadors ($set, $inc, $push…); upsert per inserir si no existeix

delete deleteOne/deleteMany; drop per a tota la col·lecció

### Pàgina 42 — Referències

- Manual de MongoDB
https://www.mongodb.com/docs/manual/

- Cheatsheet oficial de mongosh
https://www.mongodb.com/developer/products/mongodb/cheat-sheet/

- Comparació entre SQL i MongoDB
https://www.mongodb.com/docs/manual/reference/sql-comparison/

- Especificació BSON
https://bsonspec.org/

- Cursos gratuïts de MongoDB University
https://learn.mongodb.com/

- Consultes resoltes sobre sample_restaurants (w3resource)
https://www.w3resource.com/mongodb-exercises/

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
