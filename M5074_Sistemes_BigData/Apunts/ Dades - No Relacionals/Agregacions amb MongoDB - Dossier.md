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

### Pàgina 2

**Índex**

Agregacions amb MongoDB 1 Introducció a les agregacions a MongoDB 3 Pipeline d'agregació 4 Operadors del pipeline 5 $group 6 Acumuladors 7 $project 12 $match 13 $sort 14 $skip i $limit 15 $unwind 16 Doble $unwind 17 $lookup 19 Persistint els resultats 23 De SQL al Pipeline d' agregacions 24 Limitacions 24 Agregacions amb Compass 25 Referències 28

### Pàgina 3

**Introducció a les agregacions a MongoDB**

Per poder agrupar dades i realitzar càlculs sobre aquests, MongoDB ofereix diferents alternatives:

1. Mitjançant operacions Map-reduce amb l'operació mapreduce() l'ús de la qual està

deprecated des de MongoBD 5.0.

2. Mitjançant l'ús conjunt de $function i $accumulator que permeten definir expressions

d'agregació mitjançant JavaScript.

3. Mitjançant operacions d'agrupació senzilla, com poden ser les operacions count() o

distinct().

4. Mitjançant l'ús de l'Aggregation Framework, basat en l'ús de pipelines, el qual permet

realitzar diverses operacions sobre les dades. Aquest framework és el mecanisme més eficient i usable per a la realització d'agregacions, i per tant, en el qual ens anem a centrar en aquesta sessió.

Per a això, a partir d'una col·lecció, mitjançant el mètode aggregate li passarem un array amb les fases a realitzar:

```text
db.productos.aggregate([
{$group:
{_id:"$fabricante", numProductos:{$sum:1}}
},
{$sort: {numProductos:-1}}
])
```

### Pàgina 4

**Pipeline d'agregació**

Les agregacions fan servir un pipeline, conegut com a Aggregation Pipeline, d'aquí que el mètode aggregate usi un array amb [ ] on cada element és una fase del pipeline, de manera que la sortida d'una fase és l'entrada de la següent:

```text
db.coleccion.aggregate([op1, op2, ... opN])
```

Compte! amb la mida

Cada document de resultat no pot superar els 16MB.

En la següent imatge es resumeixen els passos d'una agrupació on primer s'escullen els elements que anem a agrupar mitjançant $match, el resultat sortint s'agrupen amb $group, i sobre els agrupats mitjançant $sum es calcula el total:

Il·lustració 1: Exemple de pipeline amb $match i $group

En realitzar un pipeline dividim les consultes en fases, on cada fase utilitza un operador per realitzar una transformació. Tot i que no hi ha límit en el nombre de fases en una consulta, és important destacar que l'ordre importa, i que hi ha optimitzacions per ajudar que el pipeline tingui un millor rendiment (per exemple, fer un $match al principi per reduir la quantitat de dades)

### Pàgina 5

**Operadors del pipeline**

Abans de res, cal destacar que les fases es poden repetir, per la qual cosa una consulta pot repetir operadors per encadenar diferents accions.

A continuació anem a estudiar tots aquests operadors:

Operador Descripció Cardinalitat

$project Projecció de camps, és a dir, propietats en les quals estem interessats. També ens permet modificar un document, o crear un subdocument (reshape)

1:1

$match Filtrat de documents, similar a where N: 1

$group Per agrupar les dades, similar a group by N: 1

$sort Ordenar 1:1

$skip Saltar N: 1

$limit Limitar els resultats N: 1

$unwind Separa les dades que hi ha dins d’un array 1: N

Preparant els exemples

Per als següents exemples, anem a  utilitzar una col·lecció de productes (productos.js) d'una botiga d'electrònica amb les característiques i preus d'aquests.

Un exemple d'un producte seria:

```text
> db.productos.findOne()
{
"_id" : ObjectId("5345afc1176f38ea4eda4787"),
"nombre" : "iPad 16GB Wifi",
"fabricante" : "Apple",
"categoria" : "Tablets",
"precio" : 499
}
Per carregar aquest arxiu des de la consola ens podem connectar al nostre cluster i realitzar
la càrrega:
```

```text
mongosh mongodb+srv://<usuari>:<contrasenya>@cluster0.dfaz5er.mongodb.net/iabd < productos.js
```

O si ja ens hem connectat prèviament, carregar-lo mitjançant load:

```text
load("productos.js")
```

### Pàgina 6

O copiar el contingut i enganxar-lo directament al shell de MongoDB Compass (són poques dades).

**$group**

La fase group agrupa els documents amb el propòsit de calcular valors agregats d'una col·lecció de documents. Per exemple, podem fer servir $group per calcular la mitjana de pàgines visitades de manera diària.

Compte! La sortida de $group està desordenada

La sortida de $group depèn de com es defineixin els grups. Es comença especificant un identificador (per exemple, un camp _id) per al grup que creem amb el pipeline. Per a aquest camp _id, podem especificar diverses expressions, incloent-hi un únic camp provinent d'un document del pipeline, un valor calculat d' una fase anterior, un document amb molts camps i altres expressions vàlides, com ara constants o camps de subdocuments. També podem fer servir operadors de $project per al camp _id.

Quan referenciem al valor d'un camp el farem posant entre cometes un $ davant del nom del camp. Així doncs, per referenciar el fabricant d'un producte ho farem mitjançant $fabricante.

```text
> db.productos.aggregate([
{ $group: {
_id: "$fabricante",
total: { $sum:1 }
}
}])
< { _id: 'Apple', total: 4 }
{ _id: 'Samsung', total: 2 }
{ _id: 'Sony', total: 1 }
{ _id: 'Google', total: 1 }
{ _id: 'Amazon', total: 2 }
```

Si el que volem és que el valor de l'identificador contingui un objecte, el podem indicar com a valor:

```text
> db.productos.aggregate([
{ $group: {
_id: { "empresa": "$fabricante" },
total: { $sum:1 }
}
}])
<
{ _id: { empresa: 'Sony' }, total: 1 }
{ _id: { empresa: 'Apple' }, total: 4 }
{ _id: { empresa: 'Google' }, total: 1 }
{ _id: { empresa: 'Samsung' }, total: 2 }
{ _id: { empresa: 'Amazon' }, total: 2 }
```

### Pàgina 7

També podem agrupar més d'un atribut, de manera que tinguem un _id compost. Per exemple:

```text
> db.productos.aggregate([
{ $group: {
_id: {
"empresa": "$fabricante",
"tipus": "$categoria" },
total: {$sum:1}
}
}])
< { _id: { empresa: 'Apple', tipus: 'Tablets' }, total: 3 }
{ _id: { empresa: 'Sony', tipus: 'Portàtils' }, total: 1 }
{ _id: { empresa: 'Apple', tipus: 'Portàtils' }, total: 1 }
{ _id: { empresa: 'Samsung', tipus: 'Smartphones' }, total: 1 }
{ _id: { empresa: 'Amazon', tipus: 'Tablets' }, total: 2 }
{ _id: { empresa: 'Google', tipus: 'Tablets' }, total: 1 }
{ _id: { empresa: 'Samsung', tipus: 'Tablets' }, total: 1 }
Sempre _id! Cada expressió de $group ha d' especificar un camp _id.
```

**Acumuladors**

A més del camp _id, l' expressió $group pot incloure camps calculats. Aquests altres camps han d'utilitzar un dels acumuladors següents:

Nom Descripció

$addToSet Retorna un array amb tots els valors únics per als camps seleccionats entre cada document del grup (sense repeticions)

$first Retorna el primer valor del grup. Se sol fer servir després d'ordenar.

$last Retorna l'últim valor del grup. Se sol fer servir després d'ordenar.

$max Retorna el major valor d'un grup

$min Retorna el menor valor d' un grup.

$avg Retorna la mitjana de tots els valors d'un grup

$push Retorna un array amb tots els valors del camp seleccionat entre cada document del grup (hi pot haver repeticions)

$sum Retorna la suma de tots els valors del grup

A continuació anem a veure exemples de cadascun d'aquests acumuladors.

### Pàgina 8

$sum L'operador $sum acumula els valors i retorna la suma.

Per exemple, per obtenir el muntant total dels productes agrupats per fabricant, faríem:

```text
> db.productos.aggregate([{
$group: {
_id: {
"empresa": "$fabricante"
},
totalPrecio: {$sum:"$precio"}
}
}])
< { _id: { empresa: 'Apple' }, totalPrecio: 2296 }
{ _id: { empresa: 'Samsung' }, totalPrecio: 1014.98 }
{ _id: { empresa: 'Sony' }, totalPrecio: 499 }
{ _id: { empresa: 'Google' }, totalPrecio: 199 }
{ _id: { empresa: 'Amazon' }, totalPrecio: 328 }
```

$avg Mitjançant $avg podem obtenir la mitjana dels valors d' un camp numèric.

Per exemple, per obtenir el preu mitjà dels productes agrupats per categoria, faríem:

```text
> db.productos.aggregate([{
$group: {
_id: {
"categoria":"$categoria"
},
precioMedio: {$avg:"$precio"}
}
}])
< { _id: { categoria: 'Smartphones' }, precioMedio: 563.99 }
{ _id: { categoria: 'Portátiles' }, precioMedio: 499 }
{ _id: { categoria: 'Tablets' }, precioMedio: 396.4271428571428 }
```

$addToSet Mitjançant $addToSet obtindrem un array amb tots els valors únics per als camps seleccionats entre cada document del grup (sense repeticions).

Per exemple, per obtenir per a cada empresa les categories en què tenen productes, faríem:

```text
> db.productos.aggregate([{
$group: {
_id: {
"fabricante":"$fabricante"
},
categorias: {$addToSet:"$categoria"}
```

### Pàgina 9

```text
}
}])
< { _id: { fabricante: 'Apple' }, categorias: [ 'Portátiles',
'Tablets' ] }
{ _id: { fabricante: 'Amazon' }, categorias: [ 'Tablets'] }
{ _id: { fabricante: 'Sony'   }, categorias: [ 'Portátiles' ] }
{ _id: { fabricante: 'Google' }, categorias: [ 'Tablets'] }
{ _id: { fabricante: 'Samsung'}, categorias: [ 'Tablets',
'Smartphones' ] }
```

$push Mitjançant $push també obtindrem un array amb tots els valors per als camps seleccionats entre cada document del grup, però amb repeticions. És a dir, funciona de manera similar a $addToSet però permetent elements repetits.

Per això, si reescrivim la consulta anterior però fent ús de $push obtindrem categories repetides:

```text
> db.productos.aggregate([{
$group: {
_id: {
"empresa":"$fabricante"
},
categorias: {$push:"$categoria"}
}
}])
< { _id: { empresa: 'Sony' },    categorias: [ 'Portátiles' ] }
{ _id: { empresa: 'Apple' },   categorias: [ 'Tablets', 'Tablets',
'Tablets', 'Portátiles' ] }
{ _id: { empresa: 'Google' },  categorias: [ 'Tablets'] }
{ _id: { empresa: 'Samsung' }, categorias: [ 'Smartphones', 'Tablets' ] }
{ _id: { empresa: 'Amazon' },  categorias: [ 'Tablets', 'Tablets' ] }
```

$max i $min

Els operadors $max i $min permeten obtenir el major i el menor valor, respectivament, del camp pel qual s'agrupen els documents.

Per exemple, per obtenir el preu del producte més car i més barat que té cada empresa faríem:

```text
> db.productos.aggregate([
{
$group: {
_id: {
"empresa":"$fabricante"
},
```

### Pàgina 10

```text
precioMaximo: {$max:"$precio"},
precioMinimo: {$min:"$precio"},
}
}
])
{ "_id" : { "empresa" : "Amazon" }, "precioMaximo" : 199, "precioMinimo" : 129 }
{ "_id" : { "empresa" : "Sony" }, "precioMaximo" : 499, "precioMinimo" : 499 }
{ "_id" : { "empresa" : "Samsung" }, "precioMaximo" : 563.99, "precioMinimo" :
450.99 }
{ "_id" : { "empresa" : "Google" }, "precioMaximo" : 199, "precioMinimo" : 199 }
{ "_id" : { "empresa" : "Apple" }, "precioMaximo" : 699, "precioMinimo" : 499 }
```

Doble $group Si volem obtenir el resultat d'una agrupació podem aplicar l'operador $group sobre un altre $group.

Per exemple, per obtenir el preu mitjà dels preus mitjans dels tipus de producte per empresa faríem:

```text
> db.productos.aggregate([
{$group: {
_id: {
"empresa":"$fabricante",
"categoria":"$categoria"
},
precioMedio: {$avg:"$precio"}
}
},
{$group: {
_id: "$_id.empresa",
precioMedio: {$avg: "$PrecioMedio"}
}
}
])
< { _id: 'Google', precioMedio: 199 }
{ _id: 'Sony', preuMedio: 499 }
{ _id: 'Samsung', precioMedio: 507.49 }
{ _id: 'Apple', precioMedio: 549 }
{ _id: 'Amazon', precioMedio: 164 }
```

$first i $last Aquests operadors retornen el valor resultant d'aplicar l'expressió al primer ($first) i/o últim ($last) element d'un grup de documents que comparteixen el mateix grup per clau.

Per exemple, per obtenir per a cada empresa, quin és el tipus de producte que més té i la quantitat d'aquest tipus faríem:

### Pàgina 11

```text
> db.productos.aggregate([
{$group: {
_id: {
"empresa": "$fabricante",
"tipo" : "$categoria" },
total: {$sum:1}
}
},
{$sort: {"total":-1}},
{$group: {
_id:"$_id.empresa",
producto: {$first: "$_id.tipo"},
cantidad: {$first:"$total"}
}
}
])
< { _id: 'Sony', producto: 'Portàtils', cantidad: 1 }
{ _id: 'Samsung', producto: 'Tablets', cantidad: 1 }
{ _id: 'Amazon', producto: 'Tablets', cantidad: 2 }
{ _id: 'Apple', producto: 'Tablets', cantidad: 3 }
{ _id: 'Google', producto: 'Tablets', cantidad: 1 }
```

### Pàgina 12

**$project**

Si volem realitzar una projecció sobre el conjunt de resultats i quedar-nos amb un subconjunt dels camps farem servir l'operador $project. Com a resultat obtindrem el mateix nombre de documents, i en l'ordre indicat en la projecció.

La projecció dins del framework d'agregació és molt més potent que dins de les consultes normals. S'utilitza per:

- 
reanomenar camps.

- 
introduir camps calculats en el document resultant mitjançant $add, $substract,
$multiply, $divide o $mod

- 
transformar camps a majúscules $toUpper o minúscules $toLower, concatenar
camps mitjançant $concat o obtenir subcadenes amb $substr.

- 
transformar camps en base a valors obtinguts a partir d'una condició mitjançant
expressions lògiques amb els operadors de comparació vistos en les consultes.

```text
> db.productos.aggregate([
{$project:
{
_id: 0,
"empresa": { "$toUpper": "$fabricante" },
"detalles": {
'categoria': '$categoria',
"precio": { "$multiply": ["$precio", 1.1] }
},
"producto": "$nombre"
}
}
])
< { empresa: 'APPLE',
detalles: { categoria: 'Tablets', precio: 548.90000000000000001
},
Element: 'iPad 16GB Wifi' }
{ empresa: 'APPLE',
detalles: { categoria: 'Tablets', precio: 658.90000000000000001
},
producto: 'iPad 32GB Wifi' }
...
```

### Pàgina 13

**$match**

L'operador $match s'utilitza principalment per filtrar els documents que passaran a la següent etapa del pipeline o a la sortida final.

Per exemple, per seleccionar només les tablets faríem:

```text
db.productos.aggregate([{$match:{categoria:"Tablets"}}])
```

A banda d'igualar un valor a un camp, podem emprar els operadors usuals de consulta, com $gt, $lt, $in, etc...

Es recomana posar l' operador $match al principi del pipeline per limitar els documents a processar en següents fases. Si fem servir aquest operador com a primera fase podrem fer ús dels índexs de la col·lecció d'una manera eficient.

Així doncs, per obtenir la quantitat de tablets de menys de 500 euros que té cada empresa faríem:

```text
> db.productos.aggregate([
{$match:
```

```text
{categoria:"Tablets",
precio: {$lt: 500}}},
{$group:
```

```text
{_id: {"empresa":"$fabricante"},
cantidad: {$sum:1}}
}
])
< { _id: { empresa: 'Samsung' }, cantidad: 1 }
{ _id: { empresa: 'Amazon' }, cantidad: 2 }
{ _id: { empresa: 'Google' }, cantidad: 1 }
{ _id: { empresa: 'Apple' }, cantidad: 1 }
```

### Pàgina 14

**$sort**

L' operador $sort ordena els documents rebuts pel camp, i l'ordre indicat per l'expressió indicada al pipeline.

Per exemple, per ordenar els productes per preu descendentment faríem:

```text
db.productos.aggregate({$sort:{precio:-1}})
```

L' operador $sort' ordena les dades en memòria, per la qual cosa cal tenir cura de la mida de les dades. Per això, s'empra en les últimes fases del pipeline, quan el conjunt de resultats és el menor possible.

Si reprenem l'exemple anterior, i ordenem les dades pel preu total tenim:

```text
> db.productos.aggregate([
{$match:{categoria:"Tablets"}},
{$group:
{_id: {"empresa":"$fabricante"},
totalPrecio: {$sum:"$precio"}}
},
{$sort:{totalPrecio:-1}}
])
< { _id: { empresa: 'Apple' }, totalPrecio: 1797 }
{ _id: { empresa: 'Samsung' }, totalPrecio: 450.99 }
{ _id: { empresa: 'Amazon' }, totalPrecio: 328 }
{ _id: { empresa: 'Google' }, totalPrecio: 199 }
Un operador molt relacionat és $sortByCount. Aquest operador és similar a realitzar les
següents operacions:
```

{ $group: { _id: <expresion>, count: { $sum: 1 } } },

{ $sort: { count: -1 } }

Així doncs, podem reescriure la consulta que hem fet a l'operador $group:

```text
db.productos.aggregate([
{ $group: {
_id: "$fabricante",
total: { $sum:1 }
}
},
{$sort: {"total": -1}}
])
```

I fer-la amb:

```text
db.productos.aggregate([{$sortByCount: "$fabricante"}])
```

### Pàgina 15

Que ens donarà com a resultat:

```text
{ _id: 'Apple', count: 4 }
{ _id: 'Samsung', count: 2 }
{ _id: 'Amazon', count: 2 }
{ _id: 'Sony', count: 1 }
{ _id: 'Google', count: 1 }
```

### Pàgina 16

**$skip i $limit**

L'operador $limit únicament limita el nombre de documents que passen a través del pipeline.

L'operador rep un número com a paràmetre:

```text
db.productos.aggregate([{$limit:3}])
```

Aquest operador no modifica els documents, només restringeix qui passa a la següent fase.

De manera similar, amb l' operador $skip, saltem un nombre determinat de documents:

```text
db.productos.aggregate([{$skip:3}])
```

L'ordre en què emprem aquests operadors importa, i molt, ja que no és el mateix saltar i després limitar, on la quantitat d'elements la fixa $limit:

```text
db.productos.aggregate([{$skip:2}, {$limit:3}])
{ _id: ObjectId("635194b32e6059646a8e7fee"),
nombre: 'iPad 64GB Wifi',
categoria: 'Tablets',
fabricante: 'Apple',
precio: 699 }
{ _id: ObjectId("635194b32e6059646a8e7fef"),
nombre: 'Galaxy S3',
categoria: 'Smartphones',
fabricante: 'Samsung',
precio: 563.99 }
{ _id: ObjectId("635194b32e6059646a8e7ff0"),
nombre: 'Galaxy Tab 10',
categoria: 'Tablets',
fabricante: 'Samsung',
precio: 450.99 }
```

En canvi, si primer limitem i després saltem, la quantitat d'elements s'obté de la diferència entre el límit i el salt:

```text
db.productos.aggregate([{$limit:3}, {$skip:2}])
{ _id: ObjectId("635194b32e6059646a8e7fee"),
nombre: 'iPad 64GB Wifi',
categoria: 'Tablets',
fabricante: 'Apple',
precio: 699 }
```

$sample

Si tenim un dataset molt gran, i volem provar les consultes amb un nombre reduït de documents, podem emprar l'operador $sample i reduir la quantitat de documents de manera aleatòria:

### Pàgina 17

```text
db.productos.aggregate([ { $sample: { size: 3 } } ])
```

**$unwind**

L'operador $unwind és molt interessant i s'utilitza només amb camps de tipus array. En usar-lo amb un camp array de mida N en un document, el transforma en N documents amb el camp prenent el valor individual de cadascun dels elements de l'array.

Si sobre la base de dades IABD creem col·lecció d'enllaços i afegim un document amb la següent informació:

```text
db.enlaces.InsertOne({
titulo: 'www.google.es',
tags: [ 'mapas', 'videos', 'blog', 'calendario', 'email', 'mapas' ] })
```

Podem observar com el camp tags conté 6 valors dins l'array (amb un valor repetit). A continuació anem a desenrotllar l'array:

```text
db.enlaces.aggregate([
{$match:{titulo:"www.google.es"}},
{$unwind:"$tags"}
])
{ _id: ObjectId("635533668420cd585aac88f3"),
titulo: 'www.google.es', tags: 'mapas' }
{ _id: ObjectId("635533668420cd585aac88f3"),
titulo: 'www.google.es', tags: 'videos' }
{ _id: ObjectId("635533668420cd585aac88f3"),
titulo: 'www.google.es', tags: 'blog' }
{ _id: ObjectId("635533668420cd585aac88f3"),
titulo: 'www.google.es', tags: 'calendario' }
{ _id: ObjectId("635533668420cd585aac88f3"),
titulo: 'www.google.es', tags: 'email' }
{ _id: ObjectId("635533668420cd585aac88f3"),
titulo: 'www.google.es', tags: 'mapas' }
```

Així doncs hem obtingut 6 documents amb el mateix _id i títol, és a dir, un document per element de l'array. D'aquesta manera, podem realitzar consultes que sumin/comptin els elements de l'array. Per exemple, si volem obtenir les 3 etiquetes que més apareixen a tots els enllaços faríem:

```text
> db.enlaces.aggregate([
{"$unwind":"$tags"},
{"$group":
{"_id":"$tags",
"total":{$sum:1}
}
},
{"$sort":{"total":-1}},
{"$limit": 3}
])
< { _id: 'mapas', total: 2 }
```

### Pàgina 18

```text
{ _id: 'blog', total: 1 }
{ _id: 'calendario', total: 1 }
```

**Doble $unwind**

Si treballem amb documents que tenen diversos arrays, podem necessitar desenrotllar els dos arrays. En fer un doble unwind es crea un producte cartesià entre els elements dels 2 arrays.

Suposem que tenim les dades del següent inventari de roba:

```text
> db.inventario.drop();
> db.inventario.insertOne({'nombre':"Camiseta",
'tallas':["S", "M", "L"],
'colores':['azul', 'blanco', 'naranja', 'rojo']})
> db.inventario.insertOne({'nombre':"Jersey",
'tallas':["S", "M", "L", "XL"],
'colores':['azul', 'negro', 'naranja', 'rojo']})
> db.inventario.insertOne({'nombre':"Pantalones",
'tallas':["32x32", "32x30", "36x32"],
'colores':['azul', 'blanco', 'naranja', 'negro']})
```

Per obtenir un llistat de quantitat de parells talla/color faríem:

```text
> db.inventario.aggregate([
{$unwind: "$tallas"},
{$unwind: "$colores"},
{$group:
{ '_id': {'talla': '$tallas', 'color': '$colores'},
'total' : {'$sum': 1}
}
}
])
{ "_id" : { "talla" : "XL", "color" : "rojo" }, "total" : 1 }
{ "_id" : { "talla" : "XL", "color" : "negro" }, "total" : 1 }
{ "_id" : { "talla" : "L", "color" : "negro" }, "total" : 1 }
{ "_id" : { "talla" : "M", "color" : "negro" }, "total" : 1 }
...
```

### Pàgina 19

**$lookup**

Si necessitem unir les dades de dues col·leccions, emprarem l'operador $lookup, el qual realitza un left outer join a una col·lecció de la mateixa base de dades per filtrar els documents de la col·lecció joinejada.

El resultat és un nou camp camp de tipus array per a cada document d'entrada, el qual conté els documents que compleixen el criteri del join.

L' operador $lookup utilitza quatre paràmetres:

- 
from: col·lecció amb la qual es realitza el join.

- 
localField: camp de la col·lecció origen, la que ve de l'agregació db.origen.aggregate,
que fa la funció de clau aliena.

- 
foreignField: camp en la col·lecció indicada en from que permet la unió (seria la clau
primària de la col·lecció sobre la qual es realitza el join).

- 
as: nom de l’array que contindrà els documents enllaçats.

Preparant les dades

Anem a utilitzar la col·lecció zips emprada en anteriors sessions la qual té una estructura similar a:

```text
{ _id: ObjectId("5c8eccc1caa187d17ca6ed18"),
city: 'ACMAR',
zip: '35004',
loc: { y: 33.584132, x: 86.51557 },
pop: 6055,
state: 'AL' }
```

A continuació anem a crear una nova col·lecció anomenada states amb el nom dels estats (states.js), la qual carregarem a la base de dades sample_training:

```text
db.states.insertMany([
{
"name": "Alabama",
"abbreviation": "AL"
},
{
"name": "Alaska",
"abbreviation": "AK"
},
...
])
```

### Pàgina 20

Anem a estudiar com funciona l'operador $lookup mitjançant un exemple. Primer anem a recuperar els tres estats més poblats. Per a això, podríem fer la següent consulta agregada:

```text
db.zips.aggregate([
{$group: {
_id: "$state",
"totalPoblacion": {$sum:"$pop"}
}},
{$sort:{"totalPoblacion":-1}} ,
{$limit: 3}
])
```

Si ara volem recuperar el nom d'aquests tres estats, hi afegim una nova fase:

```text
db.zips.aggregate([
{$group: {
_id: "$state",
"totalPoblacion": {$sum:"$pop"}
}},
{$sort:{"totalPoblacion":-1}} ,
{$limit: 3},
{$lookup: {
```

```text
from: "states",
localField: "_id",
foreignField: "abbreviation",
as: "estados"}},
])
```

I ara obtenim per a cada document, un array amb els documents que coincideixen (en aquest cas és una relació 1:1, i per això cada array només conté un element):

```text
{ _id: 'CA',
totalPoblacion: 29760021,
estados:
[ { _id: ObjectId("63565cd82889ecee358e0cd5"),
name: 'California',
abbreviation: 'CA' } ] }
{ _id: 'NY',
totalPoblacion: 17990455,
estados:
[ { _id: ObjectId("63565cd82889ecee358e0cf4"),
name: 'New York',
abbreviation: 'NY' } ] }
{ _id: 'TX',
```

### Pàgina 21

```text
totalPoblacion: 16986510,
estados:
[ { _id: ObjectId("63565cd82889ecee358e0d02"),
name: 'Texas',
abbreviation: 'TX' } ] }
```

Com que la relació sempre provocarà la creació d'un array, mitjançant $unwind, el podem desfer:

```text
db.zips.aggregate([
{$group: {
_id: "$state",
"totalPoblacion": {$sum:"$pop"}
}},
{$sort:{"totalPoblacion":-1}} ,
{$limit: 3},
{$lookup: {
from: "states",
localField: "_id",
foreignField: "abbreviation",
as: "estados"
}},{$unwind:"$estados"}
])
```

Així doncs, per finalment obtenir el nom de cada estat, mitjançant $project recuperem el camp name:

```text
db.zips.aggregate([
{$group: {
_id: "$state",
"totalPoblacion": {$sum:"$pop"}
}},
{$sort:{"totalPoblacion":-1}} ,
{$limit: 3},
{$lookup: {
from: "states",
localField: "_id",
foreignField: "abbreviation",
as: "estados"
}},
{$unwind:"$estados"},
```

### Pàgina 22

```text
{$project: {
"estado": "$estados.name",
"poblacion": "$totalPoblacion"
}}
])
```

Obtenint el resultat desitjat:

```text
{ _id: 'CA', estado: 'California', poblacion: 29760021 }
{ _id: 'NY', estado: 'New York', poblacion: 17990455 }
{ _id: 'TX', estado: 'Texas', poblacion: 16986510 }
```

### Pàgina 23

**Persistint els resultats**

Una vegada hem realitzat les nostres consultes mitjançant el framework d'agregació, és molt possible que vulguem emmagatzemar el resultat en una nova col·lecció per poder tornar a consultar el resultat sense necessitat d'executar totes les fases.

Per a això, podem emprar els operadors:

- 
$out recull els documents d'una agregació i els persisteix en una col·lecció,
sobrescrivint les dades existents.

- 
$merge similar a $out, incorpora els resultats a una col·lecció, que pot ser existent, i
permet decidir què fer si el document ja hi és (fusionar, substituir, mantenir o donar
error.

Per exemple, anem a basar-nos en les consultes amb join, per crear una nova col·lecció amb la població total de tots els estats, i la anem a emmagatzemar en una nova col·lecció anomenada states_population:

```text
db.zips.aggregate([
{$group: {
_id: "$state",
"totalPoblacion": {$sum:"$pop"}
}},
{$lookup: {
from: "states",
localField: "_id",
foreignField: "abbreviation",
as: "estados"
}},
{$unwind:"$estados"},
{$project: {
"estado": "$estados.name",
"poblacion": "$totalPoblacion"
}},  {$out: "states_population"}
])
```

Després de la seva execució, podem recuperar les dades:

```text
> db.states_population.findOne()
< { _id: 'WY', estado: 'Wyoming', poblacion: 453588 }
```

### Pàgina 24

**De SQL al Pipeline d'agregacions**

Ja hem vist que el pipeline ofereix operadors per realitzar la mateixa funcionalitat d'agrupació que ofereix SQL.

Si relacionem les comandes SQL amb el pipeline d'agregacions tenim les següents equivalències:

SQL Pipeline d' Agregacions WHERE $match GROUP BY $group HAVING $match SELECT $project ORDER BY $sort LIMIT $limit SUM() $sum COUNT () $sum / $sortByCount JOIN $lookup

Podem trobar exemples de consultes SQL transformades al pipeline en https://www.mongodb.com/docs/manual/reference/sql-aggregation-comparison/

**Limitacions**

Cal tenir en compte les limitacions següents:

- 
En versions anteriors a la 2.6, el pipeline retornava en cada fase un objecte BSON, i
per tant, el resultat estava limitat a 16MB

- 
Actualment, només cada document que formi part del resultat final ha d'ocupar
menys de 16 MB.

- 
Les fases tenen un límit de 100MB en memòria. Abans de la versió 6.0, si una
consulta superava el límit es produïa un error, llevat que s'habilités l'ús de disc de
manera explícita mitjançant {allowDiskUse: true} en cada consulta. Des de la versió
6.0, a partir dels 100MB s'utilitzen fitxers temporals en disc per defecte.

Més informació a https://www.mongodb.com/docs/manual/core/aggregation-pipeline-limits/

### Pàgina 25

**Agregacions amb Compass**

MongoDB Compass ens ofereix l'eina Aggregation Pipeline Builder per crear, esborrar i reorganitzar fàcilment les fases en un pipeline, així com avaluar els documents en temps real.

Practicarem amb la col·lecció de zips:

Agregacions a MongoDB Compass

I anem a reproduir la consulta amb $lookup que acabem de realitzar, però en el nostre cas, anirem pas a pas:

```text
db.zips.aggregate([
{$group: {
_id: "$state",
"totalPoblacion": {$sum:"$pop"}
}},
{$lookup: {
from: "states",
localField: "_id",
foreignField: "abbreviation",
as: "estados"
}},
{$unwind:"$estados"},
{$project: {
"estado": "$estados.name",
"poblacion": "$totalPoblacion"
```

### Pàgina 26

```text
}}
])
```

Per a això, premem el botó d'Add Stage, seleccionem l'operador $group i escrivim l'expressió d'agrupació. En fer-ho, en el panell annex apareixeran 10 documents de mostra amb el resultat d' executar aquesta fase:

$group a MongoDB Compass

Pas a pas, anirem afegint la resta de fases fins a tenir-les totes, podent veure les dades que va generant cada fase:

Resultat a MongoDB Compass

Una vegada tenim la nostra agregació, podem obtenir una versió del pipeline a Python, Java, C# o Node.js, mitjançant l'opció Export-to-Language.

### Pàgina 27

Exportant l'agregació a PyMongo

### Pàgina 28

**Referències**

- 
Documentació oficial de l'Aggregation Framework.

- 
Curs M121: The MongoDB Aggregation Framework de la Mongo University.

- 
Llibre Agregacions pràctiques de MongoDB

- 
Basat en els apunts d’Aitor Medrano (Curs IABD)

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
