# Agregacions amb MongoDB

> M5074 · Sistemes de Big Data · NoSQL  

## Com utilitzar aquests apunts

La primera part és una guia complementària amb explicacions i exemples didàctics. La segona conserva el desenvolupament del PDF, ordenat per pàgines i blocs de contingut, incloent-hi les consultes i els resultats textuals disponibles. Els resultats del material són exemples, no mesures noves. Les credencials de connexió s’han substituït per marcadors quan s’han detectat.

## Guia d'estudi ampliada

Un pipeline transforma un conjunt de documents fase a fase. Les expressions com `"$precio"` referencien un camp; `$sum: 1` compta entrades del grup. El resultat de `$group` conté la clau agrupadora a `_id`, que pot ser un objecte compost o `null` per agrupar-ho tot.

| Fase | Funció | Equivalent aproximat SQL |
|---|---|---|
| `$match` | Filtrar | WHERE / HAVING segons posició |
| `$group` | Agrupar | GROUP BY |
| `$project` | Transformar camps | SELECT |
| `$sort` | Ordenar | ORDER BY |
| `$skip`, `$limit` | Paginar | OFFSET, LIMIT |
| `$unwind` | Expandir array | Expansió de files |
| `$lookup` | Afegir coincidències | LEFT JOIN |
| `$out`, `$merge` | Persistir | Escriptura de resultats |

### Exercici resolt complementari

```javascript
db.productos.aggregate([
  {$match:{precio:{$gte:100}}},
  {$group:{_id:"$fabricante", total:{$sum:1}, mitjana:{$avg:"$precio"}}},
  {$sort:{total:-1,_id:1}},
  {$limit:5}
])
```

Primer es descarten els productes barats, després es compten i es calcula la mitjana per fabricant, s'ordena i es limita. Si el filtre es posa després de l'agrupació, els camps originals poden haver desaparegut. `$first` i `$last` requereixen ordre explícit per tenir un significat previsible. Dos `$unwind` sobre arrays independents de longitud 3 i 4 poden produir 12 documents. `$lookup` retorna un array de coincidències, que es pot expandir amb `$unwind`.

### Repàs resolt

- Diferència `$push` / `$addToSet`? El segon elimina duplicats del conjunt acumulat.
- `$out` o `$merge`? El primer substitueix la col·lecció de sortida; el segon permet integrar resultats segons una clau.
- Per què filtrar aviat? Redueix dades processades i pot aprofitar índexs.
- Matís tècnic: l'afirmació del material sobre un nombre il·limitat de fases és una simplificació; MongoDB imposa límits segons versió (habitualment 1.000 fases).

---

## Desenvolupament del material original

### Pàgina 2 — Objectius

- Entendre el pipeline d'agregació: fases encadenades on la sortida

d'una és l'entrada de la següent

- Agrupar documents amb $group i calcular valors amb els

acumuladors

- Filtrar, projectar, ordenar i paginar amb $match, $project, $sort,

$skip i $limit

- Desenrotllar arrays amb $unwind i unir col·leccions amb $lookup

- Persistir resultats amb $out i $merge i traduir consultes SQL al

pipeline

- Construir i exportar pipelines amb MongoDB Compass

### Pàgina 3 — Com agregar dades a MongoDB?

Map-reduce

```text
mapReduce(): obsolet
(deprecated) des de
MongoDB 5.0.
```

JavaScript

```text
$function i $accumulator:
expressions d'agregació
definides en JavaScript.
```

Operacions simples

```text
count() i distinct():
agrupacions senzilles i
ràpides.
```

Aggregation Framework

```text
Basat en pipelines: el més
eficient i usable. És el que
estudiarem.
```

Primer exemple: productes per fabricant

```text
db.productos.aggregate([
{ $group: { _id: "$fabricante",
numProductos: { $sum: 1 } } },
{ $sort: { numProductos: -1 } }
])
```

Com es llegeix?

- aggregate rep un array de fases

- Fase 1: agrupa per fabricant i compta

- Fase 2: ordena de més a menys productes

### Pàgina 4 — Pipeline d'agregació

**Fases encadenades: la sortida d'una és l'entrada de la següent**

### Pàgina 5 — Com funciona el pipeline

```text
db.orders.aggregate([ { $match: { status: "A" } },  { $group: { _id: "$cust_id", total: { $sum: "$amount" } } } ])
```

orders

```text
cust_id: "A123"
amount: 500
status: "A"
```

```text
cust_id: "A123"
amount: 250
status: "A"
```

```text
cust_id: "B212"
amount: 200
status: "A"
```

```text
cust_id: "A123"
amount: 300
status: "D"
```

$match

status = "A"

```text
cust_id: "A123"
amount: 500
status: "A"
```

```text
cust_id: "A123"
amount: 250
status: "A"
```

```text
cust_id: "B212"
amount: 200
status: "A"
```

$group

Resultat

```text
_id: "A123"
total: 750
```

```text
_id: "B212"
total: 200
```

```text
A123: 500 + 250 = 750
La comanda amb status "D" queda fora.
```

### Pàgina 6 — L'ordre importa

Fases encadenades

- db.coleccio.aggregate([op1, op2, …

opN])

- No hi ha límit de fases i es poden

repetir operadors.

L'ordre importa

- Cada fase transforma la sortida de

l'anterior.

- Canviar l'ordre pot canviar el resultat.

Optimització

- Filtra amb $match com més aviat

millor.

- Menys documents a processar a les

fases següents.

Compte amb la mida

Cada document del resultat és un document BSON: no pot superar els 16 MB.

Pensa el pipeline com una cadena de muntatge: cada fase fa una sola feina.

### Pàgina 7 — Operadors del pipeline

```text
Operador
Descripció
Cardinalitat
```

$project Projecció de camps: seleccionar, reanomenar, calcular o crear subdocuments (reshape) 1:1

```text
$match
Filtrar documents, similar a WHERE
N:1
```

```text
$group
Agrupar les dades, similar a GROUP BY
N:1
```

```text
$sort
Ordenar
1:1
```

```text
$skip
Saltar documents
N:1
```

```text
$limit
Limitar el nombre de resultats
N:1
```

$unwind Separar en documents els elements d'un array 1:N

Més operadors ($lookup, $out, $merge, $sample, $sortByCount…) a la documentació oficial de MongoDB.

### Pàgina 8 — Preparant els exemples

Un document de productos

```text
db.productos.findOne()
{
_id: ObjectId("5345afc1176f38ea4eda4787"),
nombre: "iPad 16GB Wifi",
fabricante: "Apple",
categoria: "Tablets",
precio: 499
}
```

Des del terminal

```text
mongosh "mongodb+srv://<usuari>:<contrasenya>@<cluster>/iabd" <
productos.js
```

Ja connectats a mongosh

```text
use iabd
load("productos.js")
```

Dades d'exemple: 10 productes

- Apple 4 (3 tablets + 1 portàtil) · Samsung 2 · Amazon 2 · Sony 1 · Google 1

- Categories: Tablets, Portátiles i Smartphones

Pots descarregar la base de dades de productes.js des d’aquest enllaç

### Pàgina 9 — $group i acumuladors

**Agrupar documents i calcular valors agregats**

### Pàgina 10 — $group: agrupar per un camp

Productes per fabricant

```text
db.productos.aggregate([
{ $group: {
_id: "$fabricante",
total: { $sum: 1 }
} }
])
```

Resultat

```text
{ _id: 'Apple',   total: 4 }
{ _id: 'Samsung', total: 2 }
{ _id: 'Sony',    total: 1 }
{ _id: 'Google',  total: 1 }
{ _id: 'Amazon',  total: 2 }
```

Sempre _id

```text
Cada $group ha d'especificar un camp
_id: és la clau d'agrupació.
```

Referència a camps

```text
"$camp" amb $ i entre cometes.
Subcamps: "$_id.empresa".
```

Sortida desordenada

```text
$group no garanteix cap ordre: si el
necessites, afegeix $sort.
```

### Pàgina 11 — _id com a objecte i _id compost

_id com a objecte

```text
db.productos.aggregate([
{ $group: { _id: { empresa: "$fabricante" },
total: { $sum: 1 } } }
])
```

Resultat

{ _id: { empresa: 'Sony' },    total: 1 } { _id: { empresa: 'Apple' },   total: 4 } { _id: { empresa: 'Google' },  total: 1 } { _id: { empresa: 'Samsung' }, total: 2 } { _id: { empresa: 'Amazon' },  total: 2 }

_id compost (diversos camps)

```text
db.productos.aggregate([
{ $group: { _id: { empresa: "$fabricante",
tipus: "$categoria" },
total: { $sum: 1 } } }
])
```

Resultat

{ _id: { empresa: 'Apple',   tipus: 'Tablets' },     total: 3 } { _id: { empresa: 'Apple',   tipus: 'Portátiles' },  total: 1 } { _id: { empresa: 'Sony',    tipus: 'Portátiles' },  total: 1 } { _id: { empresa: 'Samsung', tipus: 'Smartphones' }, total: 1 } { _id: { empresa: 'Samsung', tipus: 'Tablets' },     total: 1 } { _id: { empresa: 'Amazon',  tipus: 'Tablets' },     total: 2 } { _id: { empresa: 'Google',  tipus: 'Tablets' },     total: 1 }

### Pàgina 12 — Acumuladors

```text
Acumulador
Què retorna
Exemple
```

$sum La suma dels valors del grup (o el recompte amb $sum: 1) Total facturat

```text
$avg
La mitjana dels valors del grup
Preu mitjà
```

```text
$max / $min
El valor més gran / més petit del grup
Preu màxim
```

$push Un array amb tots els valors del grup (amb repeticions) Llista de categories

$addToSet Un array amb els valors únics del grup (sense repeticions) Categories diferents

$first / $last El primer / últim valor del grup; s'usa després d'ordenar El més venut

Sintaxi: nomCamp: { $acumulador: "$camp" }. Ex.: precioMedio: { $avg: "$precio" }

### Pàgina 13 — $sum i $avg

$sum: import total per fabricant

```text
db.productos.aggregate([
{ $group: { _id: { empresa: "$fabricante" },
totalPrecio: { $sum: "$precio" } } }
])
```

Resultat

{ _id: { empresa: 'Apple' },   totalPrecio: 2296 } { _id: { empresa: 'Samsung' }, totalPrecio: 1014.98 } { _id: { empresa: 'Sony' },    totalPrecio: 499 } { _id: { empresa: 'Google' },  totalPrecio: 199 } { _id: { empresa: 'Amazon' },  totalPrecio: 328 }

$avg: preu mitjà per categoria

```text
db.productos.aggregate([
{ $group: { _id: { categoria: "$categoria" },
precioMedio: { $avg: "$precio" } } }
])
```

Resultat

{ _id: { categoria: 'Smartphones' }, precioMedio: 563.99 } { _id: { categoria: 'Portátiles' },  precioMedio: 499 } { _id: { categoria: 'Tablets' },     precioMedio: 396.427… }

### Pàgina 14 — $addToSet i $push

$addToSet: categories sense repetir

```text
db.productos.aggregate([
{ $group: { _id: { fabricante: "$fabricante" },
categorias: { $addToSet: "$categoria" } } }
])
```

Resultat

{ _id: { fabricante: 'Apple' },   categorias: ['Portátiles', 'Tablets'] } { _id: { fabricante: 'Amazon' },  categorias: ['Tablets'] } { _id: { fabricante: 'Samsung' }, categorias: ['Tablets', 'Smartphones'] } …

$push: categories amb repeticions

```text
db.productos.aggregate([
{ $group: { _id: { empresa: "$fabricante" },
categorias: { $push: "$categoria" } } }
])
```

Resultat

{ _id: { empresa: 'Apple' }, categorias: ['Tablets', 'Tablets', 'Tablets', 'Portátiles'] } { _id: { empresa: 'Amazon' },  categorias: ['Tablets', 'Tablets'] } …

$addToSet ≈ conjunt (valors únics, sense ordre garantit) · $push ≈ llista (tots els valors).

### Pàgina 15 — $max i $min

Producte més car i més barat

```text
db.productos.aggregate([
{ $group: {
_id: { empresa: "$fabricante" },
precioMaximo: { $max: "$precio" },
precioMinimo: { $min: "$precio" }
} }
])
```

```text
Empresa
precioMaximo
precioMinimo
```

Amazon

Sony

```text
Samsung
563.99
450.99
```

Google

Apple

Un mateix $group pot calcular tants camps com calgui, cadascun amb el seu acumulador.

Si un fabricant només té un producte, el màxim i el mínim coincideixen (Sony, Google).

### Pàgina 16 — Doble $group

Preu mitjà dels preus mitjans per empresa

```text
db.productos.aggregate([
{ $group: {
_id: { empresa: "$fabricante",
categoria: "$categoria" },
precioMedio: { $avg: "$precio" }
} },
{ $group: {
_id: "$_id.empresa",
precioMedio: { $avg: "$precioMedio" }
} }
])
```

Resultat

```text
{ _id: 'Google',  precioMedio: 199 }
{ _id: 'Sony',    precioMedio: 499 }
{ _id: 'Samsung', precioMedio: 507.49 }
{ _id: 'Apple',   precioMedio: 549 }
{ _id: 'Amazon',  precioMedio: 164 }
```

Clau

- La sortida del 1r $group és l'entrada del 2n.

- L'_id compost s'accedeix amb "$_id.empresa".

- Mitjana de mitjanes ≠ mitjana global.

### Pàgina 17 — $first i $last

La categoria principal de cada empresa

```text
db.productos.aggregate([
{ $group: {
_id: { empresa: "$fabricante", tipo: "$categoria" },
total: { $sum: 1 }
} },
{ $sort: { total: -1 } },
{ $group: {
_id: "$_id.empresa",
producto: { $first: "$_id.tipo" },
cantidad: { $first: "$total" }
} }
])
```

Resultat

{ _id: 'Sony',    producto: 'Portátiles', cantidad: 1 } { _id: 'Samsung', producto: 'Tablets',    cantidad: 1 } { _id: 'Amazon',  producto: 'Tablets',    cantidad: 2 } { _id: 'Apple',   producto: 'Tablets',    cantidad: 3 } { _id: 'Google',  producto: 'Tablets',    cantidad: 1 }

Compte

- $first / $last només tenen sentit després d'un $sort.

- El nom del camp és sensible a majúscules: total ≠ Total.
Per a cada fabricant, et diu quina és la
categoria amb més ‘productos’ i quants
en té

### Pàgina 18 — Filtrar, projectar i ordenar

**$project, $match, $sort, $skip i $limit**

### Pàgina 19 — $project

Per a què serveix

- Seleccionar i reanomenar camps

- Camps calculats: $add, $subtract, $multiply,

$divide, $mod

- Cadenes: $toUpper, $toLower, $concat,

$substr

- Valors condicionals amb expressions lògiques i

de comparació

- Crear subdocuments (reshape)

Projecció amb camps calculats

```text
db.productos.aggregate([
{ $project: {
_id: 0,
empresa: { $toUpper: "$fabricante" },
detalls: { categoria: "$categoria",
precio: { $multiply: ["$precio", 1.1] } },
element: "$nombre"
} }
])
```

Resultat

{ empresa: 'APPLE', detalls: { categoria: 'Tablets', precio: 548.9000000000001 }, element: 'iPad 16GB Wifi' } …

### Pàgina 20 — $match

Només les tablets

```text
db.productos.aggregate([{ $match: { categoria: "Tablets" } }])
```

Operadors de consulta habituals

- Igualtat de camps i $gt, $gte, $lt, $lte, $in, $ne…

- La mateixa sintaxi que el filtre de find().

Primera fase = índexs

Si $match és la primera fase, pot aprofitar els índexs de la col·lecció.

Tablets de menys de 500 € per empresa

```text
db.productos.aggregate([
{ $match: { categoria: "Tablets",
precio: { $lt: 500 } } },
{ $group: { _id: { empresa: "$fabricante" },
cantidad: { $sum: 1 } } }
])
```

Resultat

{ _id: { empresa: 'Samsung' }, cantidad: 1 } { _id: { empresa: 'Amazon' },  cantidad: 2 } { _id: { empresa: 'Google' },  cantidad: 1 } { _id: { empresa: 'Apple' },   cantidad: 1 }

### Pàgina 21 — $sort i $sortByCount

Import de tablets per empresa, ordenat

```text
db.productos.aggregate([
{ $match: { categoria: "Tablets" } },
{ $group: { _id: { empresa: "$fabricante" },
totalPrecio: { $sum: "$precio" } } },
{ $sort: { totalPrecio: -1 } }
])
```

Resultat

{ _id: { empresa: 'Apple' },   totalPrecio: 1797 } { _id: { empresa: 'Samsung' }, totalPrecio: 450.99 } { _id: { empresa: 'Amazon' },  totalPrecio: 328 } { _id: { empresa: 'Google' },  totalPrecio: 199 }

Equivalents

{ $group: { _id: "$fabricante", count: { $sum: 1 } } }, { $sort: { count: -1 } } ⇕ { $sortByCount: "$fabricante" }

Resultat de $sortByCount

{ _id: 'Apple', count: 4 }  { _id: 'Samsung', count: 2 } { _id: 'Amazon', count: 2 }  { _id: 'Sony', count: 1 } …

1 ascendent · -1 descendent. Ordena en memòria: posa'l al final.

### Pàgina 22 — $skip i $limit: l'ordre importa

[{$skip: 2}, {$limit: 3}]

3 documents: el límit fixa la quantitat

[{$limit: 3}, {$skip: 2}]

1 document: límit − salt = 3 − 2

$limit

```text
db.productos.aggregate([{ $limit: 3 }])
```

```text
No modifica documents: només deixa
passar els N primers.
```

$skip

```text
db.productos.aggregate([{ $skip: 3 }])
```

Salta els N primers documents.

$sample

```text
db.productos.aggregate([{ $sample: {
size: 3 } }])
```

Mostra aleatòria: provar consultes sobre datasets grans.

### Pàgina 23 — Arrays i joins

**$unwind i $lookup**

### Pàgina 24 — $unwind

Un enllaç amb 6 etiquetes

```text
db.enlaces.insertOne({
titulo: "www.google.es",
tags: ["mapas", "videos", "blog", "calendario", "email", "mapas"] })
```

Desenrotllar l'array

```text
db.enlaces.aggregate([
{ $match: { titulo: "www.google.es" } },
{ $unwind: "$tags" } ])
```

1 document amb un array de 6 → 6 documents amb el mateix _id.

Resultat

{ _id: ObjectId("6355…f3"), titulo: 'www.google.es', tags: 'mapas' } { _id: ObjectId("6355…f3"), titulo: 'www.google.es', tags: 'videos' } { _id: ObjectId("6355…f3"), titulo: 'www.google.es', tags: 'blog' } { _id: ObjectId("6355…f3"), titulo: 'www.google.es', tags: 'calendario' } { _id: ObjectId("6355…f3"), titulo: 'www.google.es', tags: 'email' } { _id: ObjectId("6355…f3"), titulo: 'www.google.es', tags: 'mapas' }

### Pàgina 25 — $unwind + $group: comptar elements d'arrays

Les 3 etiquetes més freqüents

```text
db.enlaces.aggregate([
{ $unwind: "$tags" },
{ $group: { _id: "$tags",
total: { $sum: 1 } } },
{ $sort: { total: -1 } },
{ $limit: 3 }
])
```

Resultat

{ _id: 'mapas', total: 2 }  { _id: 'blog', total: 1 }  { _id: 'calendario', total: 1 }

$unwind

1 document per etiqueta

$group

compta per etiqueta

$sort

de més a menys

$limit

es queda les 3 primeres

### Pàgina 26 — Doble $unwind: producte cartesià

Inventari de roba

```text
db.inventario.insertOne({ nombre: "Camiseta",
tallas: ["S", "M", "L"],
colores: ["azul", "blanco", "naranja", "rojo"] })
// … i també "Jersey" i "Pantalones"
```

Parells talla/color

```text
db.inventario.aggregate([
{ $unwind: "$tallas" },
{ $unwind: "$colores" },
{ $group: { _id: { talla: "$tallas", color: "$colores" },
total: { $sum: 1 } } } ])
```

```text
Producte
Talles
Colors
Documents
```

```text
Camiseta
3 × 4 = 12
```

```text
Jersey
4 × 4 = 16
```

```text
Pantalones
3 × 4 = 12
```

Total

Compte amb la mida

- Cada $unwind multiplica els documents.

- Amb arrays grans el resultat creix molt de pressa: filtra

abans amb $match.

### Pàgina 27 — $lookup: unir col·leccions

Què fa?

- Un left outer join amb una col·lecció de la mateixa base

de dades.

- Afegeix a cada document un array amb els documents

coincidents.

Sintaxi

```text
{ $lookup: {
from: "<col·lecció a unir>",
localField: "<camp d'entrada>",
foreignField: "<camp de from>",
as: "<array de sortida>"
} }
```

```text
Paràmetre
Significat
```

```text
from
Col·lecció amb la qual es fa el join
```

localField Camp dels documents d'entrada (fa de clau aliena)

foreignField Camp de la col·lecció from (fa de clau primària)

as Nom de l'array amb els documents enllaçats

Sense coincidències, l'array queda buit però el document es manté (left outer join).

### Pàgina 28 — Preparant les dades: zips i states

sample_training.zips

{ _id: ObjectId("5c8eccc1caa187d17ca6ed18"), city: "ACMAR", zip: "35004", loc: { y: 33.584132, x: 86.51557 }, pop: 6055, state: "AL" }

states (states.js)

```text
db.states.insertMany([
{ name: "Alabama", abbreviation: "AL" },
{ name: "Alaska",  abbreviation: "AK" },
…
])
```

zips.state = "AL"

states.abbreviation = "AL"

Clau del join: l'abreviatura de l'estat.

### Pàgina 29 — $lookup pas a pas

Els 3 estats més poblats, amb el nom

```text
db.zips.aggregate([
{ $group: { _id: "$state",
totalPoblacion: { $sum: "$pop" } } },
{ $sort: { totalPoblacion: -1 } },
{ $limit: 3 },
{ $lookup: {
from: "states",
localField: "_id",
foreignField: "abbreviation",
as: "estados" } }
])
```

Resultat: un array per document

```text
{ _id: 'CA', totalPoblacion: 29760021,
estados: [ { _id: ObjectId("6356…d5"),
name: 'California',
abbreviation: 'CA' } ] }
{ _id: 'NY', totalPoblacion: 17990455,
estados: [ { … name: 'New York' … } ] }
{ _id: 'TX', totalPoblacion: 16986510,
estados: [ { … name: 'Texas' … } ] }
```

$lookup sempre produeix un array, encara que sigui d'un element.

### Pàgina 30 — Després del $lookup: $unwind i $project

Fases que hi afegim

```text
…
{ $lookup: { from: "states",
localField: "_id",
foreignField: "abbreviation",
as: "estados" } },
{ $unwind: "$estados" },
{ $project: {
estado: "$estados.name",
poblacion: "$totalPoblacion"
} }
])
```

Resultat final

{ _id: 'CA', estado: 'California', poblacion: 29760021 } { _id: 'NY', estado: 'New York',   poblacion: 17990455 } { _id: 'TX', estado: 'Texas',      poblacion: 16986510 }

$unwind

array d'un element → subdocument

$project

camps finals amb nom clar

### Pàgina 31 — Persistència, SQL i límits

**$out, $merge, equivalències amb SQL i limitacions**

### Pàgina 32 — Persistint els resultats: $out i $merge

$out

- Desa els documents en una col·lecció i substitueix el

contingut que tingués.

$merge

- Incorpora els resultats a una col·lecció (pot ser existent).

- Decideix què fer si el document ja hi és: fusionar, substituir,

mantenir, error…

Totes dues han de ser l'última fase del pipeline.

Població de tots els estats a states_population

```text
db.zips.aggregate([
{ $group: { _id: "$state",
totalPoblacion: { $sum: "$pop" } } },
{ $lookup: { from: "states", localField: "_id",
foreignField: "abbreviation", as: "estados" } },
{ $unwind: "$estados" },
{ $project: { estado: "$estados.name",
poblacion: "$totalPoblacion" } },
{ $out: "states_population" }
])
```

Consultar el resultat

```text
db.states_population.findOne()
{ _id: 'WY', estado: 'Wyoming', poblacion: 453588 }
```

### Pàgina 33 — De SQL al pipeline d'agregació

```text
SQL
Pipeline d'agregació
```

```text
WHERE
$match
```

```text
GROUP BY
$group
```

```text
HAVING
$match (després del $group)
```

```text
SELECT
$project
```

```text
ORDER BY
$sort
```

```text
LIMIT
$limit
```

```text
SUM()
$sum
```

```text
COUNT()
$sum: 1 / $sortByCount
```

```text
JOIN
$lookup
```

SQL

```text
SELECT fabricante, COUNT(*) AS total
FROM productos
GROUP BY fabricante
HAVING COUNT(*) > 1
ORDER BY total DESC;
```

Pipeline

```text
db.productos.aggregate([
{ $group: { _id: "$fabricante", total: { $sum: 1 } } },
{ $match: { total: { $gt: 1 } } },
{ $sort: { total: -1 } }
])
```

mongodb.com/docs/manual/reference/sql-aggregation-comparison/

### Pàgina 34 — Limitacions

**16 MB**

màxim per document del resultat

**100 MB**

de memòria per fase

**6.0**

disc temporal per defecte en superar el

límit

Abans de MongoDB 6.0

- Superar els 100 MB en una fase provocava un error…

- …llevat que s'activés el disc a cada consulta: { allowDiskUse:

true }

Abans de la versió 2.6

- Cada fase retornava un únic objecte BSON: tot el resultat

limitat a 16 MB.

- Ara només cada document del resultat ha de ser < 16 MB.

Més informació: mongodb.com/docs/manual/core/aggregation-pipeline-limits/

### Pàgina 35 — Agregacions amb MongoDB Compass

Pestanya Aggregations

Obre sample_training.zips i ves a Aggregations.

Add Stage

Tria l'operador ($group) i escriu l'expressió de la fase.

Previsualització

Compass mostra una mostra de documents de sortida de cada fase.

Fase a fase

Afegeix $lookup, $unwind i $project comprovant cada resultat.

Export to Language

Genera el codi per a Python (PyMongo), Java, C# o Node.js.

Export to Language: PyMongo

```text
from pymongo import MongoClient
```

client = MongoClient("mongodb://localhost:27017/") result = client["sample_training"]["zips"].aggregate([ {"$group": {"_id": "$state", "totalPoblacion": {"$sum": "$pop"}}}, {"$lookup": { … }}, … ])

Per què Compass?

Depurar un pipeline llarg fase a fase és molt més fàcil que escriure'l sencer de cop.

### Pàgina 36 — Punts clau per recordar

Pipeline

Fases encadenades: la sortida d'una és l'entrada de la següent

$group

Sempre amb _id; acumuladors $sum, $avg, $max, $min, $push, $addToSet…

$match aviat

Redueix documents i aprofita índexs; $sort cap al final

$unwind

1 document per element de l'array; dos $unwind = producte cartesià

$lookup

Left outer join que sempre retorna un array

$out / $merge

Persisteixen el resultat; sempre l'última fase

Consell final: construeix el pipeline fase a fase i comprova la sortida de cada fase.

### Pàgina 37 — Referències

- Aggregation Framework (documentació oficial)

https://www.mongodb.com/docs/manual/aggregation/

- Aggregation Pipeline Stages

https://www.mongodb.com/docs/manual/reference/operator/aggregation-pipeline/

- SQL to Aggregation Mapping Chart

https://www.mongodb.com/docs/manual/reference/sql-aggregation-comparison/

- Aggregation Pipeline Limits

https://www.mongodb.com/docs/manual/core/aggregation-pipeline-limits/

- Compass: Aggregation Pipeline Builder

https://www.mongodb.com/docs/compass/current/create-agg-pipeline/

- Llibre Practical MongoDB Aggregations

https://www.practical-mongodb-aggregations.com/

- MongoDB University

https://learn.mongodb.com/

Basat en els apunts d'Aitor Medrano (curs IABD).

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
