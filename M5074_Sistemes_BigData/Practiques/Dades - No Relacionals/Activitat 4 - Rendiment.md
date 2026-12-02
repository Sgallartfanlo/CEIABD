# Activitat 4: Rendiment

**Mòdul:** M5074 – Sistemes de BigData · **Curs:** 2026/2027  
> Guia ampliada i transcripció del contingut textual de la pràctica. Les captures originals no s’incrusten; els resultats llegibles es recullen a la guia. Les ampliacions són explicatives i no representen una nova execució.


## Guia de la pràctica

Es treballa amb un milió de restaurants importats a `iabd.restaurants`. L'objectiu és mesurar el rendiment de tres consultes, identificar colls d'ampolla i dissenyar índexs compostos.

### Resultats documentats

| Consulta | Profiler (ms) | Explain abans (ms) | Explain després (ms) | Documents abans | Documents després |
|---|---:|---:|---:|---:|---:|
| A | 344 | 1036 | 2 | 1000000 | 0 |
| B | 402 | 498 | 13 | 1000000 | 97 |
| C | 383 | 428 | 1 | 1000000 | 1 |

Font: taules de les pàgines 17 i 23 del PDF. La consulta A compara `find` sense índex amb `count` amb índex; no és una comparació estrictament equivalent, tal com reconeix el document. Els resultats no són una garantia de rendiment en altres equips.

### Regla ESR

Equality → Sort → Range. Primer els camps amb igualtat, després els camps d'ordenació i finalment els de rang. Els tres índexs proposats són:

```javascript
db.restaurants.createIndex({cuisine:1,"address.state":1,stars:1})
db.restaurants.createIndex({cuisine:1,"address.state":1,"address.city":1,stars:1})
db.restaurants.createIndex({"address.city":1,cuisine:1,stars:-1})
```

`COLLSCAN` examina la col·lecció, `IXSCAN` recorre l'índex, `FETCH` recupera documents, `COUNT_SCAN` compta claus i `SORT` identifica una ordenació addicional. La consulta B encara mostra SORT: convé inspeccionar `winningPlan` per saber quin índex ha triat. La consulta A retorna 169 restaurants en la pràctica. El profiler amb nivell 1 i 90 ms és una eina de diagnòstic, no una auditoria de seguretat completa. Desactiva'l després de les proves si no cal mantenir-lo:

```javascript
db.setProfilingLevel(0)
```

Els índexs ocults continuen mantenint-se durant les escriptures, però no són candidats normals del planificador. La collation espanyola amb strength 2 permet comparar sense distingir majúscules i minúscules, sempre que la consulta utilitzi una collation compatible.


## Desenvolupament original per pàgines

Es conserva l’ordre dels exercicis i les explicacions de la font. Les comandes llargues poden aparèixer repartides entre pàgines; no s’han inventat sortides de les captures.


### Pàgina 4 del PDF


Activitat 4: Rendiment
Nom i cognoms: Sergi Gallart Fanlo
1. ( 3.5p) Per a la següent activitat, es recomana treballar amb una instal·lació
de MongoDB en local, ja sigui mitjançant Docker o una instal·lació pròpia.
Tenim les dades de 1.000.000 de restaurants amb una estructura similar al
següent document:
{
_id: ObjectId("65291f2d09ae7e23eba2b3df"),
name: 'Perry Street Brasserie',
cuisine: 'French',
stars: 0.3,
address: {
street: '959 Iveno Square',
city: 'Fokemlid',
state: 'AL',
zipcode: '18882'


```text
  }
}
```


Ens han dit que els interessa optimitzar les consultes següents, en les quals no
utilitzen el framework d'agregació:
a. Obtenir la quantitat de restaurants d'un tipus de cuina determinat
per a un estat determinat que tingui una qualificació superior a 3
estrelles.


### Pàgina 5 del PDF


Comanda:


```text
db.restaurants.countDocuments({
    cuisine: "French",
    "address.state": "AL",
```


stars: { $gt: 3 }


```text
})
```


Hem utilitzat countDocuments() per comptar els restaurants de cuina
francesa d'Alabama amb una qualificació superior a 3 estrelles. Hem obtingut
un total de 169 restaurants.
b. Obtenir les dades dels restaurants d'un tipus de cuina determinat
per a un estat determinat que tingui una qualificació compresa entre
dos valors i ordenar aquestes dades per la ciutat.


### Pàgina 6 del PDF


Nota: Mostrem només una part dels resultats obtinguts, ja que la
consulta retorna un nombre elevat de restaurants.
Comanda:


```text
db.restaurants.find({
    cuisine: "French",
    "address.state": "AL",
```


stars: { $gte: 3, $lte: 4 }


```text
}).sort({ "address.city": 1 })
```


Hem utilitzat find() per obtenir els restaurants de cuina francesa d'Alabama amb
una qualificació entre 3 i 4 estrelles. Mitjançant sort() hem ordenat els resultats
alfabèticament per ciutat.
c. Obtenir les dades dels restaurants d'una ciutat determinada que
sigui d'un tipus de cuina, ordenats per la quantitat d'estrelles.


### Pàgina 7 del PDF


Comanda:


```text
db.restaurants.find({
    "address.city": "Fokemlid",
```


cuisine: "French"


```text
}).sort({ stars: -1 })
```


Hem utilitzat find() per obtenir els restaurants de cuina francesa de la ciutat
de Fokemlid i sort({ stars: -1 }) per ordenar-los de major a menor qualificació.


### Pàgina 8 del PDF


Així doncs, es demana adjuntar les ordres emprades i captures de pantalla per a:
d. Carrega
les
dades
emmagatzemades
a restaurants.zip
la
col·lecció iabd.restaurants.
Comandes Utilitzades:
Comandes executades a PowerShell:


```text
docker cp "C:\Users\sgall\Desktop\MongoDB\restaurants.json" iabd-mongo:/tmp/
```


restaurants.json


```text
docker exec -it iabd-mongo mongoimport --db iabd --collection restaurants --file /
tmp/restaurants.json
docker exec -it iabd-mongo mongosh
Comandes executades a MongoDB:
use iabd
show collections
db.restaurants.countDocuments({})
db.restaurants.findOne()
```


Hem utilitzat el contenidor Docker iabd-mongo per treballar amb MongoDB.
Primerament, hem copiat el fitxer restaurants.json al contenidor mitjançant la comanda


```text
docker cp.
```


### Pàgina 9 del PDF


Posteriorment, hem utilitzat l'eina mongoimport per importar les dades a la col·lecció
restaurants de la base de dades iabd.
Finalment, hem accedit a la consola de MongoDB mitjançant mongosh i hem utilitzat
countDocuments() per comprovar el nombre de documents importats i hem comprovat que
la col·lecció iabd.restaurants conté 1.000.000 de documents i hem verificat la seva
estructura mitjançant findOne().
e. Habilita l'auditoria de MongoDB per registrar les consultes que
triguen més de 90ms.


### Pàgina 10 del PDF


Comandes Utilitzades:


```text
use iabd
db.setProfilingLevel(1, { slowms: 90, sampleRate: 1 })
db.getProfilingStatus()
show collections
```


Hem activat el profiler de MongoDB amb el nivell 1 per registrar les
operacions que triguen més de 90 mil·lisegons. Hem establert una taxa de
mostreig del 100% i, posteriorment, hem comprovat la configuració i
l'existència de la col·lecció system.profile, on s'emmagatzema la informació de
les operacions registrades.
f. Executa mongotop per comprovar el rendiment de la col·lecció
iabd.restaurants
Hem utilitzat mongotop per monitoritzar el rendiment de la col·lecció
iabd.restaurants. Hem recorregut tots els documents de la col·lecció per
generar activitat i comprovar els temps de lectura.


### Pàgina 11 del PDF


Comandes utilitzades a PowerShell:


```text
docker exec -it iabd-mongo mongotop 1
Comandes utilitzades a MongoDB Compass:
db.serverStatus().host
db.restaurants.find({}).itcount()
```


g. Comproveu el rendiment mitjançant el pla d'execució de les
diferents consultes.
Nota: Mostrem només una part del pla d'execució obtingut amb
explain("executionStats").
Comanda:


```text
db.restaurants.explain("executionStats").count({
```


### Pàgina 12 del PDF


cuisine: "French",
"address.state": "AL",
stars: { $gt: 3 }


```text
})
```


Nota: Mostrem només una part del pla d'execució obtingut amb
explain("executionStats").
Comanda:


```text
db.restaurants.find({
    cuisine: "French",
    "address.state": "AL",
```


### Pàgina 13 del PDF


stars: { $gte: 3, $lte: 4 }


```text
}).sort({ "address.city": 1 }).explain("executionStats")
```


Nota: Mostrem només una part del pla d'execució obtingut amb
explain("executionStats").
Comanda:


```text
db.restaurants.find({
```


### Pàgina 14 del PDF


"address.city": "Fokemlid",
cuisine: "French"


```text
}).sort({ stars: -1 }).explain("executionStats")
```


Hem utilitzat explain("executionStats") per analitzar els plans d'execució de les
tres consultes abans de crear els índexs. Hem comprovat els temps d'execució i
el nombre de documents examinats.
Guardem els valors de executionTimeMillis i totalDocsExamined per fer la
comparació a l'apartat 1.j.
h. Comprova
quina
consulta
és
la
que
més
triga
utilitzant db.system.profile.


### Pàgina 17 del PDF


Nota:
Mostrem
només
una
part
dels
registres
obtinguts
amb


```text
db.system.profile, ja que els documents contenen molta informació sobre les
```


operacions executades.
Consulta:
Temps d'execució
A
344ms
B
402ms
C
383ms
Hem consultat db.system.profile per identificar els temps d'execució de les
tres consultes. Hem comprovat que la consulta B és la més lenta, amb un
temps d'execució de 402 ms.
Comandes Utilitzades:


```text
db.getProfilingStatus()
db.setProfilingLevel(1, { slowms: 90, sampleRate: 1 })
db.system.profile.find(
    { ns: "iabd.restaurants" },
    { _id: 0, command: 1, millis: 1, ts: 1 }
).sort({ millis: -1 }).limit(5)
Verificació de les consultes B i C:
db.system.profile.find(
    {
        ns: "iabd.restaurants",
        "command.find": "restaurants"
    },
    {
        _id: 0,
        "command.filter": 1,
        "command.sort": 1,
```


### Pàgina 18 del PDF


millis: 1


```text
    }
).sort({ millis: -1 }).limit(3)
Verificació de la consulta A:
db.system.profile.find(
    {
        ns: "iabd.restaurants",
        "command.aggregate": "restaurants",
        "command.pipeline.0.$match": {
            cuisine: "French",
            "address.state": "AL",
```


stars: { $gt: 3 }


```text
        }
    },
    { _id: 0, millis: 1 }
).sort({ millis: -1 }).limit(1)
```


i. Crea els índexs necessaris per optimitzar les consultes i justifica
l'elecció del tipus d'índexs i els camps.


### Pàgina 19 del PDF


Índex A:
Hem creat un índex compost situant primer els camps d'igualtat (cuisine i
address.state) i finalment el camp de rang (stars).
Índex B:
Hem seguit la regla ESR, situant primer els camps d'igualtat, després el camp
d'ordenació (address.city) i finalment el camp de rang (stars).


### Pàgina 20 del PDF


Índex C:
Hem creat un índex compost situant primer els camps d'igualtat (address.city
i cuisine) i finalment el camp stars en ordre descendent.
Hem utilitzat getIndexes() per verificar que els tres índexs compostos s'han
creat correctament.
Comandes Utilitzades:
Índex A:


```text
db.restaurants.createIndex({
```


### Pàgina 21 del PDF


cuisine: 1,
"address.state": 1,
stars: 1


```text
})
Índex B:
db.restaurants.createIndex({
    cuisine: 1,
    "address.state": 1,
    "address.city": 1,
```


stars: 1


```text
})
Índex C:
db.restaurants.createIndex({
    "address.city": 1,
    cuisine: 1,
```


stars: -1


```text
})
Comprovació:
db.restaurants.getIndexes()
```


j. Comproveu que s'utilitzen els índexs mitjançant els plans d'execució
i compara el rendiment actual respecte del previ en crear els índexs.


### Pàgina 22 del PDF


Hem comprovat que MongoDB utilitza l'índex compost mitjançant
COUNT_SCAN. Hem obtingut un temps d'execució de 2 ms sense necessitat
d'examinar cap document de la col·lecció.
Hem obtingut un temps d'execució de 13 ms examinant únicament 97
documents i 97 claus de l'índex. Tot i utilitzar un índex, observem que
MongoDB continua realitzant una ordenació addicional (SORT).


### Pàgina 23 del PDF


Hem comprovat que MongoDB utilitza l'índex compost mitjançant IXSCAN.
Hem obtingut un temps d'execució d'1 ms, examinant únicament un
document i sense necessitat d'una ordenació addicional
Consulta
Temps Abans
Temps després
Documents
abans
Documents
després
A
1.036 ms
2 ms
1.000.000
B
498 ms
13 ms
1.000.000
C
428 ms
1 ms
1.000.000


### Pàgina 24 del PDF


Hem comprovat que, sense utilitzar l'índex, MongoDB recorre tota la col·lecció. Amb l'índex
podem efectuar el recompte sense examinar cap document.
Nota: Els temps són orientatius, ja que hem utilitzat find() sense índex i count() amb índex.
No són mesures estrictament equivalents.


### Pàgina 25 del PDF


Hem reduït el temps d'execució de 498 ms a 13 ms i el nombre de documents examinats
d'1.000.000 a 97, tot i mantenir una etapa d'ordenació addicional.


### Pàgina 26 del PDF


Hem reduït el temps d'execució de 428 ms a 1 ms i hem passat d'examinar un milió de
documents a examinar-ne només un. També hem eliminat l'etapa d'ordenació addicional.
Consultes amb índex:
Consulta A:


```text
db.restaurants.explain("executionStats").count({
    cuisine: "French",
    "address.state": "AL",
```


stars: { $gt: 3 }


```text
}).executionStats
```


### Pàgina 27 del PDF


Consulta B:


```text
db.restaurants.find({
    cuisine: "French",
    "address.state": "AL",
```


stars: { $gte: 3, $lte: 4 }


```text
}).sort({ "address.city": 1 })
```


.explain("executionStats").executionStats
Consulta C:


```text
db.restaurants.find({
    "address.city": "Fokemlid",
```


cuisine: "French"


```text
}).sort({ stars: -1 })
```


.explain("executionStats").executionStats
Consultes sense índex:
Consulta A:


```text
db.restaurants.find({
    cuisine: "French",
    "address.state": "AL",
```


stars: { $gt: 3 }


```text
}).hint({ $natural: 1 })
```


.explain("executionStats").executionStats
Consulta B


```text
db.restaurants.find({
    cuisine: "French",
    "address.state": "AL",
```


stars: { $gte: 3, $lte: 4 }


```text
}).sort({ "address.city": 1 })
```


.hint({ $natural: 1 })
.explain("executionStats").executionStats


### Pàgina 28 del PDF


Consulta C:


```text
db.restaurants.find({
    "address.city": "Fokemlid",
```


cuisine: "French"


```text
}).sort({ stars: -1 })
```


.hint({ $natural: 1 })
.explain("executionStats").executionStats
2. ( 0.5p) Suposem que tenim un índex similar al següent:
{ "nom": 1, "dir.provincia": -1, "dir.ciudad": -1, "cp": 1 }
Identifica els prefixos que s'utilitzaran (si ho fan) per a les consultes següents i
justifica el motiu, tant en filtrar com en ordenar els resultats:
a. db.alumnat.find( { "nom": { $gt: "P" } } ).sort( { "dir.ciudad": -1 } )
Prefix utilitzat: { "nom": 1 }
Aprofitem el camp nom per filtrar mitjançant l'operador $gt. No podem
aprofitar l'índex per ordenar per dir.ciudad, ja que no establim condicions
d'igualtat sobre els camps precedents.
b. db.alumnat.find( { "nom": "Marina" } ).sort({ "dir.provincia": 1, "dir.ci
udad": 1 } )
Prefix: { "nom": 1, "dir.provincia": -1, "dir.ciudad": -1 }
Aprofitem el camp nom per filtrar per igualtat i els camps dir.provincia i
dir.ciudad per ordenar els resultats. Recorrem l'índex en sentit invers per
obtenir l'ordenació ascendent sense necessitat d'una operació SORT
addicional.
c. db.alumnat.find( { "nom": "Marina", "dir.provincia": { $lt: "S"} } ).sort
( { "dir.provincia": 1 } )
Prefix utilitzat: { "nom": 1, "dir.provincia": -1 }
Aprofitem el camp nom per filtrar per igualtat i dir.provincia per filtrar
mitjançant l'operador $lt. Recorrem l'índex en sentit invers per ordenar els
resultats de manera ascendent, sense necessitat d'una ordenació addicional.
d. db.alumnat.find( { "dir.ciudad": "Blanes" } ).sort( { "dir.ciudad": -1 } )
Prefix utilitzat: Cap.


### Pàgina 29 del PDF


No aprofitem cap prefix de l'índex perquè filtrem pel camp dir.ciudad sense
especificar els camps precedents. L'ordenació és redundant, ja que tots els
documents retornats tenen la mateixa ciutat.
e. db.alumnat.find( { "dir.provincia": "Blanes", "nom": "Marina" } ).sort
( { "dir.ciudad": -1 } )
Prefix utilitzat: { "nom": 1, "dir.provincia": -1, "dir.ciudad": -1 }
Aprofitem els camps nom i dir.provincia per filtrar per igualtat i el camp
dir.ciudad per ordenar els resultats de manera descendent.
Activitats d'ampliació:
3. ( 0.5p) Realitza les següents accions anotant la comanda necessària:
a. Crea una col·lecció anomenada noms.
Hem utilitzat createCollection() per crear una nova col·lecció anomenada
noms dins de la base de dades iabd.
Comanda:


```text
db.createCollection("noms")
```


b. Afegeix 5 documents amb el teu nom amb diferents combinacions
de majúscules i minúscules, però cap que estigui tot en minúscules.


### Pàgina 30 del PDF


Hem utilitzat insertMany() per inserir cinc documents amb diferents
combinacions de majúscules i minúscules del mateix nom. Posteriorment,
hem utilitzat find() per comprovar les dades inserides.
Comandes Utilitzades:


```text
db.noms.insertMany([
    { nom: "Sergi" },
    { nom: "SERGI" },
    { nom: "SeRgI" },
    { nom: "sERGI" },
    { nom: "sergI" }
])
```


### Pàgina 31 del PDF


```text
db.noms.find()
```


c. Crea una consulta que cerqui el teu nom en minúscules.
Hem utilitzat find() per cercar el nostre nom en minúscules. No hem obtingut
cap resultat perquè MongoDB diferencia entre majúscules i minúscules.
Comanda:


```text
db.noms.find({ nom: "sergi" })
```


d. Crea un índex amb el local en espanyol sobre el nom.
Hem creat un índex sobre el camp nom amb la configuració regional en
espanyol i el paràmetre strength: 2 per permetre cerques sense distingir
entre majúscules i minúscules.
Comanda:


```text
db.noms.createIndex(
    { nom: 1 },
    { collation: { locale: "es", strength: 2 } }
)
```


### Pàgina 32 del PDF


e. Repeteix la consulta del punt 3 i comprova com torna tots els
documents
existents.
Hem repetit la consulta aplicant la mateixa configuració collation que hem
definit a l'índex. Hem obtingut els cinc documents sense distingir entre
majúscules i minúscules.
Comanda:


```text
db.noms.find({ nom: "sergi" })
```


.collation({ locale: "es", strength: 2 })


### Pàgina 33 del PDF


4. ( 0.5p) Investiga per a què serveixen els índexs ocults a MongoDB , indicant
almenys dos casos d'ús on té sentit la seva utilització.
Els índexs ocults (Hidden Indexes) ens permeten ocultar temporalment un índex al
planificador de consultes de MongoDB sense eliminar-lo. Mentre el mantenim ocult,
MongoDB continua actualitzant-lo, però no l'utilitza per executar consultes.
Casos d'ús:
- 
Comprovació abans d'eliminar un índex: ocultem un índex per comprovar si
la seva eliminació afectaria negativament el rendiment de les consultes.
- 
Proves d'optimització: ocultem un índex per analitzar com es comporten les
consultes amb altres índexs disponibles i comparar els plans d'execució.

