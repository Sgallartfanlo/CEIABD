# MongoDB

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

### Pàgina 2

Continguts

MongoDB..................................................................................................................................3

Conceptes...........................................................................................................................3 Posada en marxa................................................................................................................7 Instal·lació...........................................................................................................................7

Docker...........................................................................................................................7 Mongo Atlas.................................................................................................................. 9 MongoDB Database Tools.......................................................................................... 12 Monitorització....................................................................................................................14 MongoDB Compass..........................................................................................................14 Treballant amb l'intèrpret d'ordres.....................................................................................19

Utilitzant JavaScript.....................................................................................................19 MongoDB Compass....................................................................................................20 Recuperant dades...................................................................................................................23

Criteris a consultes........................................................................................................... 25 Projecció de camps...........................................................................................................29 Condicions compostes amb I/O........................................................................................29 Condicions sobre objectes imbricats (aniuats)................................................................. 31 Consultes sobre arrays.....................................................................................................32 Parlem de dates................................................................................................................34 Cursors............................................................................................................................. 36 Comptant Documents....................................................................................................... 38 Modificant documents.............................................................................................................39

Operadors d'actualització..................................................................................................40 Reemplaçant un document...............................................................................................41 Control de la concurrència................................................................................................41 Actualitzacions sobre Arrays.............................................................................................42 Esborrant documents..............................................................................................................46 Referències.............................................................................................................................47

### Pàgina 3

**MongoDB**

MongoDB (http://www.mongodb.com) és una de les bases de dades NoSQL més conegudes. Segueix un model de dades documental on els documents es basen en JSON.

huMONGOus

Com a curiositat, el seu nom ve de la paraula anglesa humongous , que significa  gegantí/enorme.

MongoDB destaca perquè:

- Suporta esquemes dinàmics: diferents documents d’una mateixa col·lecció  poden

tenir atributs diferents.
- Encara que inicialment tenia un suport limitat de joins , des de la versió 5.1 es

poden realitzar fins i tot entre col·leccions particionades.
- L'atomicitat és per document; les transaccions entre diversos documents

existeixen des de la 4.0 i es gestionen des del driver (sessions). Allò que en un RDMS pot  suposar múltiples operacions, amb MongoDB es pot fer en una sola operació en  inserir/actualitzar tot un document d'una sola vegada, però si volem crear una  transacció entre dos documents, la gestió l'ha de fer el driver.

**Conceptes**

Hi ha una sèrie de conceptes que cal conèixer abans d'entrar en detall:

- MongoDB té el mateix concepte de base de dades que un RDMS . Dins una

instància de MongoDB podem tenir 0 o més bases de dades, actuant cadascuna
com a contenidor d'alt nivell.
- Una base de dades tindrà 0 o més col·leccions. Una col·lecció és molt similar al  que

entenem com a taula dins d'un RDMS. MongoDB ofereix diferents tipus de
col·leccions, des de les normals la mida de les quals creix conforme ho fa el  nombre
de documents, com les col·leccions capped , les quals tenen una mida  predefinida i
que poden contenir una certa quantitat d'informació que se  substituirà per nova
quan s'ompli.
- Les col·leccions contenen 0 o més documents , per la qual cosa és similar a una  fila

o registre d'un RDMS .
- Cada document conté 0 o més atributs, formats per parelles  clau/valor . Cadascun

d'aquests documents no segueix cap esquema, per tant  dos documents d'una

### Pàgina 4

mateixa col·lecció poden contenir tots els atributs  diferents entre si.

Elements de MongoDB

Així doncs, una base de dades contindrà diverses col·leccions, on cada col·lecció  contindrà un conjunt de documents:

Model de MongoDB

A més, MongoDB suporta índexs , igual que qualsevol RDBMS , per accelerar la cerca de dades. En realitzar qualsevol consulta, es torna un cursor , amb el qual podem fer coses com  ara comptar, ordenar, limitar o saltar documents.

### Pàgina 5

BSON

Mitjançant JavaScript podem crear objectes que es representen amb el  JSON. Internament, MongoDB emmagatzema els documents mitjançant BSON ( Binary  JSON ). Podeu consultar l'especificació a http://BSONSpec.org

Especificació BSON

BSON representa un superset de JSON ja que:

- Permet emmagatzemar dades en binari
- Inclou un conjunt de tipus de dades no incloses a JSON, com ara

ObjectId, Date o BinData.

Podem consultar tots els tipus que suporta un objecte BSON en aquest link.

Un exemple d'un objecte BSON podria ser:

### Pàgina 6

```text
var yo = {
nombre: "Francesc",
apellidos: "Barragan",
fnac: new Date("Aug 1, 1975"),
hobbies: ["programación", "videojuegos", "baloncesto"],
casado: true,
hijos: 1,
contacto: {
twitter: "@francescbarragan",
email: "fbarragan@sapalomera.cat"
},
fechaCreacion: new Timestamp()
}
```

Els documents BSON tenen les restriccions següents:

- No poden tenir una mida superior a 16 MB.
- L'atribut _id queda reservat a la clau primària.
- Des de MongoDB 5.0 els noms dels camps poden començar per $i/o contenir  el ‘.’ ,

encara que en la mesura del possible, és recomanable evitar-ne l'ús.

A més MongoDB:

- 
No garanteix que l'ordre dels camps es respecti.

- És sensible als tipus de les dades
- És sensible a les majúscules.

Per això aquests documents són diferents:

```text
{"edad": "18"}
{"edad": 18}
{"Edad": 18}
```

Si volem validar si un document JSON és vàlid, podem fer servir http://jsonlint.com/. Hem de tenir en compte que només valida JSON i no BSON, per tant ens donarà errors als tipus de dades pròpies de BSON.

### Pàgina 7

**Posada en marxa**

Actualment, MongoDB es comercialitza mitjançant tres productes:

- Mongo Atlas , com a plataforma cloud, amb una opció gratuïta mitjançant un

clúster de 512MB.
- MongoDB Community Edition , versió gratuïta per treballar on-premise , amb

versions per a Windows, Mac OS i Linux.
- MongoDB Enterprise Advanced , versió de pagament amb suport, eines  avançades

de monitorització i seguretat, i administració automatitzada.

**Instal·lació**

Des de https://www.mongodb.com/try/download/community podem descarregar la  versió Community d'acord amb el nostre sistema operatiu.

Independentment del nostre sistema operatiu, per defecte, el dimoni es llança sobre el port
27017. Un cop instal·lat, si accedim a http://localhost:27017 podrem veure que ens indica
com estem intentant accedir mitjançant HTTP a MongoDB mitjançant el port reservat  al
driver nadiu.

Accés al port 27017

En comptes d'instal·lar-lo com un servei a la nostra màquina, avui dia, és molt més còmode fer ús de contenidors Docker o utilitzar una solució Cloud .

**Docker**

Per llançar el contenidor de Docker al que anomenarem iadb-mongo mitjançant la següent ordre:

### Pàgina 8

```text
docker run -p 127.0.0.1:27017:27017 --name iabd-mongo -d mongo
```

Si tenim un processador sense suport per AVX, necessitem instal·lar una versió anterior a la 5.0, per exemple la versión 4.4:

```text
docker run -p 127.0.0.1:27017:27017 --name iabd-mongo -d mongo:4.4
```

A continuació descarregarem el conjunt de dades sampledata.archive que  ofereix MongoDB com a prova, el qual emprarem al llarg de les diferents sessions.

Tornem al terminal del nostre sistema i copiem les dades des del nostre sistema a la  carpeta /tmp del contenidor:

```text
curl  https://atlas-education.s3.amazonaws.com/sampledata.archive -o sampledata.archive
docker cp sampledata.archive iabd-mongo:/tmp
```

Posteriorment obrim un terminal dins del nostre contenidor (o mitjançant Attach  Shell a VSCode ):

```text
docker exec -it iabd-mongo bash
```

I finalment, restaurem les dades mitjançant mongorestore:

```text
mongorestore  --archive=/tmp/sampledata.archive
mongosh->show dbs;
```

Un cop carregats, ens informarà que s'han restaurat:

### Pàgina 9

**Mongo Atlas**

I si preferim una solució Cloud , disposem de Mongo Atlas, que ens ofereix de manera gratuïta un clúster compartit de servidors amb 3 nodes i 512 MB per a dades. Si volem una solució serverless o un servidor dedicat, ja haurem de passar per caixa.

Registre a Mongo Atlas

Per començar a utilitzar Mongo Atlas el primer pas és registrar-nos i completar un qüestionari sobre el nostre ús. Després d'això:

1. Creem el clúster de desplegament. En el nostre cas, hem realitzat el
desplegament a AWS a la regió de París (eu-west-3) i deixat el nom per  defecte,
Cluster 0.

Elecció del cluster

### Pàgina 10

2. Creem un usuari/contrasenya per autenticar la nostra connexió. En el nostre
cas, hem creat l'usuari iabd amb la contrasenya iabdiabd (després la podem
modificar des del menú Security -> Database Access ):

Configuració de l'usuari A la mateixa pantalla, indiquem que permetem les connexions des de totes les  adreces IP

(aquesta decisió només la prenem per comoditat, per poder connectar-nos des de casa i el centre) mitjançant la IP (0.0.0.0) després podem  modificar la configuració des del menú Security -> Network Access).

3. Un cop realitzats els dos passos anteriors, començarà la creació del clúster, la
qual pot trigar de 2 a 3 minuts.

Dashboard del cluster

4. A continuació, carregarem les dades d'exemple. Per fer-ho, al menú amb els tres
punts ( ...), triarem l'opció Load Sample Dataset . Un cop hagi finalitzat, podrem
veure les dades carregades prement sobre el botó Browse Collections:

### Pàgina 11

Col·leccions amb les dades de prova

Finalment, per obtenir la cadena de connexió, des del dashboard del clúster amb l'opció Connect o des de la pestanya Cmd Line Tools del mateix clúster, podrem obtenir  la cadena de connexió , que tindrà un format similar a:

mongodb+srv://<usuari>:<contrasenya>@host/basededatos

A continuació, coneixerem les diferents eines que ens ofereix MongoDB per posteriorment  estudiar totes les operacions que podem realitzar.

```text
mongosh
```

Després d'arrencar el dimoni mongod (el qual es llança automàticament  mitjançant Docker o amb el clúster de Mongo Atlas) arriba el moment d'accedir mitjançant  el client mongosh (en versions anteriors la comanda utilitzada era mongo), el qual funciona  igual que un shell, de manera que amb la fletxa cap amunt visualitzarem l'última ordre. El  client utilitza JavaScript com a llenguatge d’interacció amb la base de dades.

Si ens connectem des de Docker, no necessitem instal·lar-lo. Primer ens connectem al contenidor:

```text
docker exec -it iabd-mongo bash
```

En connectar amb mongosh si no us indiquem res es connectarà per defecte a la base de dades test de localhost. Si volem connectar-nos a una base de dades concreta, per exemple a sample_training, la passarem com a paràmetre:

### Pàgina 12

Si volem veure les bases de dades que existeixen executarem la comanda `show dbs`:

```text
sample_training> show dbs;
admin                40.00 KiB
config              108.00 KiB
local                40.00 KiB
sample_airbnb        52.08 MiB
sample_analytics      9.39 MiB
sample_geospatial   976.00 KiB
sample_guides        40.00 KiB
sample_mflix         94.77 MiB
sample_restaurants    5.63 MiB
sample_supplies     968.00 KiB
sample_training      40.54 MiB
sample_weatherdata    2.38 MiB
```

Si ens volguéssim connectar al nostre clúster de Mongo Atlas utilitzarem la cadena de connexió després de l'ordre mongosh:

Ús extern

Si no volem haver de connectar-nos al contenidor o treballar amb un servidor remot, podem instal·lar únicament l'intèrpret d'ordres des de https://www.mongodb.com/try/download/shell

**MongoDB Database Tools**

A més del propi servidor de MongoDB i el client per connectar-s'hi, MongoDB ofereix un conjunt d' eines per interactuar amb les bases de dades, permetent crear i restaurar còpies de seguretat.

Si estem interessats a introduir o exportar una col·lecció de dades mitjançant JSON, podem

### Pàgina 13

emprar les ordres mongoimport i mongoexport:

```text
mongoimport -d nombreBaseDatos -c coleccion –-file nombreFichero.json
mongoexport -d nombreBaseDatos -c coleccion -o  nombreFichero.json
```

Aquestes eines interactuen amb dades JSON i no sobre tota la base de dades.

Un cas particular i molt comú és importar dades que es troben en format CSV/TSV. Per això, emprarem el paràmetre --type csv:

```text
mongoimport --type tsv -d test -c poblacion --headerline --drop poblacionEspanya2013.tsv
```

En comptes de realitzar un export , és més convenient realitzar un backup en binari mitjançant mongodump, el qual genera fitxers BSON. Aquests arxius posteriorment es restauren mitjançant mongorestore:

mongodump –db= nombreBaseDatos –out nombreFichero.bson mongorestore -d nombreBaseDatos nombreFichero.bson Especificant la cadena de connexió: mongodump  mongodb://127.0.0.1:27017/?directConnection=true&serverSelectionTimeoutMS=2000&appName=mongosh+2.5.8 -d sample_weatherdata test.bson

Si necessitem transformar un fitxer BSON a JSON (de binari a text), tenim l'ordre bsondump:

bsondump file.bson > file.json

Per més informació sobre còpies de seguretat pots fer click en aquest link.

Per poder treballar amb MongoDB des de qualsevol aplicació necessitem un driver. MongoDB ofereix drivers oficials per a gairebé tots els llenguatges de programació  actuals.

### Pàgina 14

**Monitorització**

Tant mongostat com mongotop permeten visualitzar l'estat del servidor MongoDB i algunes estadístiques sobre el seu rendiment. Si treballem amb Mongo Atlas aquestes eines estan integrades a les diferents eines de monitorització de la plataforma.

En versions anteriors, una eina de tercers força utilitzada era RoboMongo / Robo3T  / Studio3T el qual estén l'intèrpret d'ordres i ofereix un IDE més amigable. Avui  dia, MongoDB té el seu propi IDE conegut com MongoDB Compass.

**MongoDB Compass**

En el curs ens centrarem en l'ús de l' intèrpret d'ordres i la connectivitat  de MongoDB mitjançant Python , però no està de més conèixer les eines visuals que faciliten  el treball amb MongoDB en el dia a dia.

Una d'elles és MongoDB Compass , que facilita l'exploració i la manipulació de les  dades. D'una manera flexible i intuïtiva, Compass ofereix visualitzacions detallades dels  esquemes, mètriques de rendiment en temps real i eines per a la creació de consultes.

Hi ha tres versions de Compass , una completa amb totes les característiques, una de només  lectura sense possibilitat de insertar, modificar o eliminar dades (perfecta per a analítica de  dades) i una última versió isolated que només permet la connexió a una instància local.

Un cop descarregada i instal·lada la versió que ens interessa, després de crear la connexió a partir de la cadena de connexió (similar a mongodb+srv://<usuari>:<contrasenya>@cluster0.grj7k.mongodb.net/test), veurem al menú  de l'esquerra un resum del clúster, així com les consultes que anem emmagatzemant i les diferents bases de dades emmagatzemades:

### Pàgina 15

GUI de Mongo Compass Si seleccionem una base de dades concreta, i d'aquesta, una col·lecció al menú de l'esquerra, al panell central tindrem una visualització de les dades contingudes, així com opcions per veure'n l'esquema, fer consultes agregades, editar els índexs, etc. ... A més, podrem realitzar consultes sobre les dades:

Opcions des d'una col·lecció

### Pàgina 16

```text
mongosh a Compass
```

Si t'hi fixes, a la barra inferior podem desplegar un panell per interactuar mitjançant ordres com ho faríem des de mongosh.

MongoDB for VSCode

També podem utilitzar l'extensió que porta VSCode per treballar amb MongoDB .

Després de la seva instal·lació creem una connexió a partir de la cadena de connexió (similar  a mongodb+srv://<usuari>:<contrasenya>@cluster0.grj7k.mongodb.net/test), i un cop connectats, podrem recórrer les col·leccions amb les dades així com utilitzar  un playground per interactuar de manera similar a l'intèrpret d'ordres:

Ús de l'extensió de VSCode

### Pàgina 17

**Hola MongoDB**

Doncs una vegada que ja ens hem connectat a MongoDB mitjançant mongosh, començarem  a interactuar amb les dades.

En qualsevol moment podem canviar la base de dades activa mitjançant `use nomBaseDades`. Si la base de dades no existeix, MongoDB crearà aquesta base de  dades. Això és una veritat a mitges, ja que la base de dades realment es crea en inserir  dades dins alguna col·lecció.

Així doncs, crearem la nostra base de dades iabd:

Un cop creada, podem crear la nostra primera col·lecció, que anomenarem people, i inserirem una persona amb les nostres dades personals mitjançant el mètode insertOne, al qual passem un objecte JSON:

```text
db.people.insertOne({nom:"Bob",edat:30,professio:"Mecànic"})
```

Després d'executar l'ordre, veurem que ens torna un objecte JSON amb el vostre ACK i l'identificador del document inserit:

```text
{
acknowledged: true,
insertedId: ObjectId('68e61b2a98979cba8fce5f47')
}
```

Un cop inserida, només ens queda fer una consulta per recuperar les dades i comprovar que  tot funciona correctament mitjançant el mètode findOne:

```text
db.people.findOne()
```

El que ens donarà com a resultat un objecte JSON que conté un atribut _id amb el mateix identificador mostrat anteriorment, a més dels que afegim en inserir la  persona:

use iabd

### Pàgina 18

```text
{
_id: ObjectId('68e61a827284b61d3cce5f47'),
nom: 'Bob',
edat: 30,
professio: 'Mecànic'
}
```

Com podem observar, totes les instruccions seguiran el patró de db.nomCol·lecció.operació()

### Pàgina 19

**Treballant amb l'intèrpret d'ordres**

Abans d'entrar en detalls a les instruccions necessàries per realitzar les operacions CRUD, veiem algunes ordres que ens seran molt útils en interactuar amb l'intèrpret d'ordres:

Ordre Funció show dbs Mostra el nom de les bases de dades show collections Mostra el nom de les col·leccions db Mostra el nom de la base de dades que estem utilitzant db.dropDatabase() Elimina la base de dades actual db.help() Mostra les ordres disponibles db.version() Mostra la versió actual del servidor A la resta de la sessió farem un ús intens de l'intèrpret d'ordres de MongoDB. Per exemple, si ens basem en l'objecte definit a l'apartat de BSON, podem executar les instruccions següents:

> yo = { nom: "", edat: } > db.people.insertOne(yo) > db.people.find() > yo.professio = "Informàtic" > db.people.insertOne(yo) > db.people.find() > db.people.countDocuments()

Amb aquest exemple, hem pogut observar com els documents d'una mateixa col·lecció no han de tenir el mateix esquema, ni hem necessitat definir-lo explícitament abans d'inserir dades. Així doncs, l'esquema s'anirà generant i actualitzant a mesura que s'insereixin documents. Més endavant veurem que podem definir un esquema per validar que les dades que inserim compleixin restriccions de tipus de dades o elements que obligatòriament han d'estar emplenats.

**Utilitzant JavaScript**

Ja hem comentat que l'intèrpret d'ordres utilitza JavaScript com a llenguatge d'interacció, per la qual cosa podem emmagatzemar les ordres en un script extern i executar-lo mitjançant load():

### Pàgina 20

load("scripts/dades.js"); load("/data/db/scripts/dades.js");

**MongoDB Compass**

Si utilitzem mongosh des de MongoDB Compass, no podem fer ús de l'ordre load. Sí que podem crear variables i fragments de codi en Javascript , sabent que per afegir un salt  de línia farem servir Shift+Enter .

Si fem una referència relativa, ho fa respecte a la ruta des de la qual s'executa l'intèrpret d'ordres mongosh.

Una altra manera de llançar un script és fer-ho des de la línia d'ordres, passant-li com a segon paràmetre l'script a executar:

```text
mongosh iabd dades.js
```

Si el codi a executar no necessita emmagatzemar-se en un script extern, el mateix intèrpret d'ordres permet introduir instruccions en diverses línies:

```text
for (var i=0;i<10;i++) {
```

```text
db.espias.insertOne({"nombre":"James Bond " + i, "agente":"00" + i});
```

```text
}
```

```text
< {
```

```text
acknowledged: true,
```

```text
insertedId: ObjectId("63171d2142aae0893122f2e1")
```

```text
}
```

```text
> db.espias.find()
```

```text
< [
```

```text
{
```

```text
_id: ObjectId("63171d2142aae0893122f2d8"),
```

```text
nombre: 'James Bond 0',
```

```text
agente: '000'
```

```text
},
```

```text
{
```

```text
_id: ObjectId("63171d2142aae0893122f2d9"),
```

```text
nombre: 'James Bond 1',
```

```text
agente: '001'
```

```text
},
```

```text
...
```

### Pàgina 21

```text
{
```

```text
_id: ObjectId("63171d2142aae0893122f2e1"),
```

```text
nombre: 'James Bond 9',
```

```text
agente: '009'
```

```text
}
```

```text
]
ObjectId
```

A MongoDB , l'atribut _id és únic dins de la col·lecció, i fa la funció de clau primària. Se li associa un ObjectId, el qual és un tipus BSON de 12 bytes que es crea mitjançant:

- el timestamp actual (4 bytes)
- un valor aleatori i únic per màquina i procés (5 bytes)
- un comptador inicialitzat a número aleatori (3 bytes).

Aquest objecte el crea el driver i no MongoDB , per la qual cosa no haurem de considerar que segueixen un ordre concret, ja que clients diferents poden tenir timestamps desincronitzats. El que sí que podem obtenir a partir de la data ObjectId és  la data de creació del document, mitjançant el mètode getTimestamp() de l'atribut _id.

Obtenint la data de creació d'un document

```text
> db.espias.findOne()._id
```

< ObjectId("6316fc938cc2bc168bfed066")

```text
> db.espias.findOne()._id.getTimestamp()
```

< ISODate("2025-09-06T07:53:55.000Z")

Aquest identificador és global, únic i immutable. Això és, no n'hi haurà dos repetits i un cop un document té un _id, aquest no es pot modificar.

Si a la definició de l'objecte a inserir no posem l'atribut identificador, MongoDB en crearà un de manera automàtica. Si ho posem nosaltres de manera explícita, MongoDB no hi afegirà cap ObjectId. Això sí, hem d'assegurar-nos que sigui únic (podem fer servir números,

### Pàgina 22

cadenes, etc…).

Per tant, podem assignar un identificador en inserir:

```text
> db.espias.insertOne({_id:4, nom:"Marina", edat:14 })
```

< { acknowledged: true, insertedIds:  4} }

Tipus de dades

Compte amb els tipus, ja que no és el mateix inserir un atribut amb edat:14 (es considera el camp com a sencer) que amb edat:"14", ja que considera el camp com a text.

O també, si volem podem fer que el _id d'un document sigui un document en si, i no un sencer, per això, en inserir-lo, podem assignar-li un objecte JSON a l'atribut identificador:

```text
> db.people.insertOne({_id:{nom:'Bob', cognoms:'Bob', twitter:'@bob'}, ciutat:'Blanes'})
```

```text
< {
acknowledged: true,
insertedId: { nom: 'Bob', cognoms: 'Bob', twitter: '@bob' }
}
```

### Pàgina 23

**Recuperant dades**

Per recuperar les dades d'una col·lecció o un document en concret farem servir el  mètode find():

```text
> db.people.find()
```

test> db.people.find() [ { _id: { nom: 'Bob', cognoms: 'Bob', twitter: '@bob' }, ciutat: 'Blanes' } ]

El mètode find() sobre una col·lecció torna un cursor a les dades obtingudes, el qual queda obert amb el servidor i que es tanca automàticament als 10 minuts d'inactivitat o en finalitzar el seu recorregut. Si hi ha molts resultats, la consola ens mostrarà un subconjunt de dades (20). Si volem continuar obtenint resultats, només hem d'introduir it, perquè continuï iterant el cursor.

En canvi, si només volem recuperar un document hem de fer servir findOne():

```text
> db.people.findOne()
```

> { _id: ObjectId("6316fc1597eb703de2add36e"), nom: 'Bob', edat: 30, professio: 'Mecànic' }

Preparant els exemples

Per als exemples següents, utilitzarem una col·lecció de 10.000 documents sobre els viatges realitzats pels usuaris d'una empresa de lloguer de bicicletes, els quals han estat extrets  de https://ride.citibikenyc.com/.  Aquesta col·lecció (trips) està carregada tant al clúster de MongoAtlas com al contenidor de  Docker (si has seguit les instruccions) de la base de dades

### Pàgina 24

sample_training.

Un exemple de viatge seria:

> use sample_training

```text
> db.trips.findOne()
```

### Pàgina 25

**Criteris a consultes**

En fer una consulta, si volem obtenir dades mitjançant més d'un criteri, al primer paràmetre del find podem passar un objecte JSON amb els camps a complir (condició Y).

Consulta

```text
db.trips.find({'start station id':405,'end station id':146});
```

Consell de Rendiment

Les consultes conjuntives, és a dir, amb diversos criteris o operador $and, han de filtrar el conjunt més petit com més aviat millor.

Suposem que consultarem documents que compleixen els criteris A, B i C. Diguem que el criteri A ho compleixen 40.000 documents, el B ho fan 9.000 i el C només 200. Si filtrem A, després B, i finalment C, el conjunt que treballa cada criteri és molt gran.

Restringint consultes AND

En canvi, si fem una consulta que primer comenci pel criteri més restrictiu, el resultat amb què s'intersecciona el criteri següent és menor, i per tant, es farà més ràpid.

Restringint consultes AND de menor a major MongoDB també ofereix operadors lògics per als camps numèrics:

Comparador Operador menor que ( <) $lt menor o igual que ( ≤) $lte més gran que ( >) $gt major o igual que ( ≥) $gte

### Pàgina 26

Aquests operadors es poden utilitzar de forma simultània sobre un mateix camp o sobre diferents camps, sobre camps imbricats o que formen part d'un array, i es col·loquen com  un nou document en el valor del camp a filtrar, compost de l'operador i del valor a comparar mitjançant la següent sintaxi:

```text
db.<coleccion>.find({ <campo>: { <operador>: <valor> } })
```

Per exemple, per recuperar els viatges que han durat menys de 5 minuts o compresos entre 3 i 5 minuts (el camp emmagatzema el temps en segons), podem fer:

```text
db.trips.find({ "tripduration": {$lt:300} })
db.trips.find({ "tripduration": {$gt:180, $lte:300} })
```

Per als camps de text, a més de la comparació directa, podem utilitzar l'operador $ne per obtenir els documents els camps dels quals no tenen un determinat valor (not equal). Així doncs, podem fer-lo servir per esbrinar tots els trajectes realitzats per usuaris que no són subscriptors (Subscriber):

```text
db.trips.find({ "usertype": {$ne:"Subscriber"} })
```

Per descomptat, podem tenir diferents operadors a camps diferents. Per exemple, si volem veure els viatges de menys d´un minut i mig realitzat per usuaris que no són subscriptors faríem:

```text
db.trips.find({ "tripduration": {$lt:90}, "usertype": {$ne:"Subscriber"} })
```

Case sensitive

Les comparacions de cadenes es realitzen seguint l'ordre UTF8, similar a ASCII, de manera que no és el mateix buscar un rang entre majúscules que minúscules. Amb certa semblança a la condició de valor no nul de les BBDD relacionals i tenint en compte que la llibertat d'esquema pot provocar que un document tingui uns camps determinats i un altre no en tingui, podem utilitzar l'operador $exists si volem esbrinar si un camp existeix (i, per tant, té algun valor).

```text
db.people.find({"edad":{$exists:true}})
```

### Pàgina 27

Polimorfisme

Molta cura en fer servir polimorfisme i emmagatzemar en un mateix camp un sencer i una cadena, ja que en fer comparacions per recuperar dades, no podrem barrejar cadenes amb valors numèrics. Es considera un antipatró barrejar tipus de dades en un camp.

Tot i que certs operadors continguin el corresponent operador negat, MongoDB ofereix l'operador $not. Aquest es pot utilitzar conjuntament amb altres operadors per negar el resultat dels documents obtinguts.

Per exemple, si volem obtenir totes les persones l'edat de les quals no sigui múltiple de 5, podríem fer-ho així:

```text
db.people.find({edad:{$not: {$mod: [5,0]}}})
```

Expressions regulars

Finalment, si volem fer consultes sobre parts d'un camp de text, hem de fer servir expressions regulars. Per això, tenim l'operador $regex o, de manera més senzilla, indicant com a valor l'expressió regular que cal complir:

Per exemple, per buscar la quantitat de viatges que surten d’alguna estació el nom de la qual contingui Central Park podem fer:

```text
db.trips.find({"start station name":/Central Park/}).count()
db.trips.find({"start station name":/central park/i}).count()
db.trips.find({"start station name":{$regex:/central park/i}}).count()
```

Cerca sobre textos

Si farem cerques intensives sobre text, des de MongoDB han creat un producte específic dins de l'ecosistema de Mongo Atlas el qual ofereix un millor rendiment i més funcionalitat que l'ús d'expressions regulars, conegut amb Mongo Atlas Search .

Si fem servir una solució on-premise, mitjançant índexs de text i l'operador $text podem fer cerques.

### Pàgina 28

Operador $expr

L'operador $expr és un operador de consulta expressiva que permet fer servir expressions d'agregació dins de les consultes.

Permet utilitzar variables i sentències condicionals, així com comparar camps dins un document. Així doncs, si volem comparar valors entre dos camps, podem fer-ho  mitjançant $expr referenciant els camps anteposant un dòlar ($) davant del camp, de  manera que si volem obtenir els viatges que comencen i finalitzen a la mateixa estació  podem fer:

```text
db.trips.find({ "$expr": { "$eq": [ "$end station id", "$start station id" ]}})
```

En posar el $davant d'un camp, en comptes de referenciar el camp, el que fa és referenciar el vostre valor, per la qual cosa $end station id està referenciant el valor del camp end station id.

Altres operadors

L'operador $type us permet recuperar documents que depenguin del tipus de camp que conté.

```text
db.trips.find({"start station name":{$type:"string"}})
```

L'operador $where permet introduir una expressió JavaScript. No se'n recomana l'ús en no utilitzar els índexs existents, tret que no hi hagi manera d'expressar un criteri mitjançant els operadors existents.

### Pàgina 29

**Projecció de camps**

Les consultes realitzades fins ara tornen els documents complets. Si volem que torneu un
camp o diversos camps en concret, operació coneguda com a projecció, hem de passar un
segon paràmetre de tipus JSON amb aquells camps que desitgem mostrar amb el valor true o
1. Cal destacar que si no s'hi indica res, per defecte sempre mostrarà el camp_id

```text
> db.trips.find({'start station id': 405, 'end station id': 146}, {tripduration: 1})
```

< { _id: ObjectId("572bb8222b288919b68ad191"), tripduration: 1143 }

Per tant, si volem que no es mostri el _id, ho podrem a false o 0:

< { tripduration: 1143 }

No barregis

En fer una projecció, no podem barrejar camps que es vegin ( 1) amb els que no ( 0). És a dir, hem de fer alguna cosa semblant a:

```text
db.<coleccion>.find({ <consulta> }, {<campo1>: 1, <campo2>: 1})
db.<coleccion>.find({ <consulta> }, {<campo1>: 0, <campo2>: 0})
```

Així doncs, només es barrejarà la visibilitat dels camps quan vulguem amagar el _id.

```text
> db.trips.find({'start station id': 405, 'end station id': 146}, {tripduration: 1, _id:0})
```

### Pàgina 30

**Condicions compostes amb I/O**

Per utilitzar la conjunció o la disjunció, tenim els operadors $and i $or. Són operadors prefix, de manera que es posen abans de les subconsultes que s'avaluaran. Aquests operadors treballen amb arrays, on cadascun dels elements és un document amb la condició a avaluar, de manera que es fa la unió entre aquestes condicions, aplicant la lògica associada a AND i a OR.

Realment l'operador $and no se sol utilitzar perquè podem niar a la consulta dos criteris, en posar un dins de l'altre. Així doncs, aquestes dues consultes fan el mateix:

Consell de Rendiment

Les consultes disjuntives, és a dir, amb diversos criteris excloents o operador $or, han de filtrar el conjunt més gran com més aviat millor.

Suposem que consultarem els mateixos documents que compleixen els criteris A (40.000 documents), B (9.000 documents) i C (200 documents).  Si filtrem C, després B i finalment A, el conjunt de documents que ha de comprovar  MongoDB és molt gran.

Restringint consultes OR de menor a major

En canvi, si fem una consulta que primer comenci pel criteri menys restrictiu, el conjunt de documents sobre el qual haurà de comprovar criteris següents serà menor, i per tant, es  farà més ràpid.  També podem utilitzar l'operador $nor, que no és més que la negació de $ori que obtindrà aquells documents que no compleixin cap de les condicions. Finalment, si volem indicar mitjançant un array els diferents valors que pot complir un  camp, podem fer servir l'operador $in:

```text
db.trips.find({ "birth year": {$in: [1977, 1980]} })
```

Per descomptat, també hi ha la seva negació mitjançant $nin.

```text
db.trips.find({ $or:[{'start station id': 405}, {'start station id': 146}] })
db.trips.find({ $or:[{ "tripduration": {$lte:70}}, { "tripduration": {$gte:3600}}] })
```

```text
db.trips.find({'start station id': 405, 'end station id': 146})
db.trips.find({ $and:[ {'start station id': 405}, {'end station id': 146} ] })
```

### Pàgina 31

**Condicions sobre objectes embeuats (aniuats)**

Si volem accedir a camps de subdocuments, seguint la sintaxi de JSON, es fa servir la notació punt. Aquesta notació permet accedir al camp d'un document imbricat, és  igual el nivell en què estigui i el seu ordre respecte a la resta de camps.

Preparant els exemples

Per als exemples següents sobre documents imbricats i arrays, utilitzarem una col·lecció de 500 documents sobre missatges d'un bloc.

Aquesta col·lecció (posts) està carregada tant al clúster de MongoAtlas com al contenidor de Docker (si has seguit les instruccions) de la base de dades sample_training.

Un exemple de missatge seria:

```text
> db.posts.findOne()
```

< { _id: ObjectId("50ab0f8bbcf1bfe2536dc3f9"), body: 'Amendment I\n<p>Congress shall make ...."\n<p>\n', permalink: 'aRjNnLZkJkTyspAIoRGe', author: 'machine', title: 'Bill of Rights', tags: 'santa', 'xylophone', 'math', 'dream', 'action' ], comments: [ { body: 'Lorem ipsum dolor ...', email: 'HvizfYVx@pKvLaagH.com', author: 'Santiago Dollins' }, { body: 'Lorem ipsum dolor sit...', email: 'WpOUCpdD@hccdxJvT.com', author: 'Jaclyn Morado' }, { body: 'Lorem ipsum dolor sit amet...', email: 'OgDzHfFN@cWsDtCtx.com', author: 'Houston Valenti' }], date: 2012-11-20T05:05:15.231Z }

Per accedir a l'autor dels comentaris d'un missatge faríem servir la  propietat comments.author. Per exemple, per esbrinar els missatges titulats Bill of Right si que tenen algun comentari  creat per Santiago Dollins faríem:

```text
db.posts.find({title: 'Bill of Rights', "comments.author":'Santiago Dollins'})
```

### Pàgina 32

**Consultes sobre arrays**

Si treballem amb arrays, podrem consultar el contingut d'una posició del mateix tal com si fos un camp normal, sempre que sigui un camp de primer nivell, és a dir, no sigui un document embegut dins d'un array.

Si volem filtrar tenint en compte el nombre d'ocurrències de l'array, podem fer servir:

- $all per filtrar ocurrències que tenen tots els valors de l'array, és a dir, els valors

passats a la consulta seran un subconjunt del resultat. Pot ser que torneu els
mateixos, o un array amb més camps (l'ordre no importa)
- $in, igual que SQL, per obtenir les ocurrències que compleix algun dels valors  passats

(similar a utilitzar $or sobre un conjunt de valors d'un mateix camp). Si  volem la seva negació, farem servir $nin, per obtenir els documents que no  compleixen cap dels valors.

Per exemple, si volem obtenir els missatges que contingui les etiquetes dream i action tindríem:

```text
db.posts.find( {tags: {$all: ["dream", "action"]}} )
```

En canvi, si volem els missatges que continguin alguna de les etiquetes faríem:

Si l'array conté documents i volem filtrar la consulta sobre els camps dels documents de

l'array, hem d'utilitzar $elemMatch, de manera que obtinguem aquells que almenys trobeu un element que compleixi el criteri. Així doncs, si volem recuperar els missatges que tenen un comentari l'autor dels quals faríem Santiago Dollins:

```text
db.posts.find( {comments: {$elemMatch: { author: "Santiago Dollins", email: "xnZKyvWD@jHfVKtUh.com"}}} )
```

Criteri amb notació punt

A l'exemple anterior, si només haguéssim tingut un camp per al filtratge, podríem haver utilitzat la notació punt comments.author. Si només volem els comentaris escrits per un determinat autor, a més de en el filtratge, hem d'indicar-ho a la projecció:

```text
db.posts.find( {tags: {$in: ["dream", "action"]}} )
```

### Pàgina 33

```text
db.posts.find(
{comments: {$elemMatch: { author: "Santiago Dollins", email: "xnZKyvWD@jHfVKtUh.com"}}},
{comments: {$elemMatch: { author: "Santiago Dollins", email: "xnZKyvWD@jHfVKtUh.com"}}} )
```

Si el que ens interessa és la quantitat d'elements que conté un array, farem servir  l'operador $size. Per exemple, per obtenir els missatges que tenen 10 etiquetes faríem:

```text
db.posts.find( {tags : {$size : 10}} )
```

Finalment, a l'hora de projectar les dades, si no estem interessats en tots els valors d'un camp que és un array, podem restringir-ne el resultat mitjançant l'operador $slice. Així doncs, si volguéssim obtenir els missatges titulats US Constitution i que d'aquests missatges, mostrés només tres etiquetes i dos comentaris, faríem:

```text
> db.posts.find( {title : "US Constitution"}, {comments: {$slice:2}, tags: {$slice:3}} )
```

< { _id: ObjectId("50ab0f8bbcf1bfe2536dc416"), body: 'We the People ...', permalink: 'NhWDUNColpvxFjovsgqU', author: 'machine', title: 'US Constitution', tags: [ 'engineer', 'granddaughter', 'sundial' ], comments: [ { body: 'Lorem ipsum dolor ...', email: 'ftRlVMZN@auLhwhlj.com', author: 'Leonida Lafond' }, { body: 'Lorem ipsum dolor sit...', email: 'dsoLAdFS@VGBBuDVs.com', author: 'Nobuko Linzey' } ], date: 2012-11-20T05:05:15.276Z }

### Pàgina 34

**Parlem de dates**

Quan hem estudiat l'estructura de BSON hem comprovat que podem utilitzar tipus de  dades associades a dates com Timestamp o Date.

Per exemple, si creem un document amb diferents camps amb dates:

var fechas = { hoy: new Date(), cumple: new Date("Oct 3, 1977"), inicioCurso: new Date("2025-10-01"), ahora: new Timestamp(), ahoraISO: ISODate(), nochevieja: ISODate("2025-12-01T00:00:00.000Z") }

En mostrar-ho a la consola de mongosh podem veure com ha generat les dates:

> fechas < { hoy: 2025-10-16T17:29:08.539Z, cumple: 1977-10-02T23:00:00.000Z, inicioCurso: 2025-10-01T00:00:00.000Z, ahora: Timestamp({ t: 0, i: 0 }), ahoraISO: 2025-10-16T17:29:08.539Z, nochevieja: 2025-12-01T00:00:00.000Z }

A l'hora de fer consultes, utilitzarem els camps de data de forma similar a la resta de tipus  de dades.

Per exemple, podem ordenar per dates:

```text
> db.posts.find({"author":"machine"}, {"date":1}).sort({"date":1}).limit(3)
< {
_id: ObjectId("50ab0f8bbcf1bfe2536dc3f9"),
date: 2012-11-20T05:05:15.231Z
}
{
_id: ObjectId("50ab0f8bbcf1bfe2536dc3fa"),
date: 2012-11-20T05:05:15.232Z
}
{
_id: ObjectId("50ab0f8bbcf1bfe2536dc3fa"),
date: 2012-11-20T05:05:15.234Z
}
```

### Pàgina 35

O utilitzar un rang:

```text
> db.posts.find({"author":"machine", "date": {$gt:ISODate("2012-11-20T05:05:00.000Z"), $lte:ISODate("2012-11-
20T05:05:16.000Z")}}).count()
< 229
```

També podem utilitzar les dates i formatar-les en projectar els camps (per exemple,  utilitzant l'operador $dateToString passem un camp de tipus data a una cadena amb el  format desitjat):

```text
> db.posts.findOne({"author":"machine","date": {$gt:ISODate("2012-11-20T05:05:00.000Z"), $lte:ISODate("2012-11-
20T05:05:16.000Z")}},
{title:1,
fecha: { $dateToString: { date: "$date", format: "%Y-%m-%d" } },
reportDate: { $dateToString: { date: new Date(), format: "%Y-%m-%d" } },
})
< {
_id: ObjectId("50ab0f8bbcf1bfe2536dc3f9"),
title: 'Bill of Rights',
fecha: '2012-11-20',
reportDate: '2023-10-27'
}
```

Conjunt de valors

Igual que a SQL, a partir d'una col·lecció, si volem obtenir tots els diferents valors que hi ha en un camp, utilitzarem el mètode distinct:

```text
> db.trips.distinct('usertype')
```

< [ 'Customer', 'Subscriber' ]

Si volem filtrar les dades sobre les quals s'obtenen els valors, passarem un segon paràmetre amb el criteri a aplicar:

```text
> db.trips.distinct('usertype', { "birth year": { $gt: 1990 } } )
```

< [ 'Subscriber' ]

### Pàgina 36

**Cursors**

En fer una consulta a l'intèrpret d'ordres es torna un cursor. Aquest cursor el podem guardar en una variable, i partir-hi treballar amb ell com faríem mitjançant qualsevol llenguatge de programació. Si guardem el cursos en una variable, podrem utilitzar els mètodes  següents:

Mètode Ús Lloc d’execució

```text
cur.hasNext()
true/false per saber si queden
elements
```

Client

```text
cur.next()
Passa al següent document
Client
```

```text
cur.limit(cantidad)
Restringeix el número de resultats
a cantidad
```

Servidor

```text
cur.sort({campo:1})
Ordena les dades per
camp: 1 ascendent o -1 o descendent
```

Servidor

```text
cur.skip(cantidad)
Permet saltar cantidad elements amb el
cursor
```

Servidor

La consulta no s'executa fins que el cursor comprova o passa al següent document  (next/ hasNext), per això que tant limit com sort (tots dos modifiquen el cursor) només es  poden fer abans de recórrer qualsevol element del cursor.

Com que després de realitzar una consulta amb find realment es torna un cursor, un ús molt habitual és encadenar una operació de find amb sort i/o límit per ordenar el resultat per un o més camps i posteriorment limitar el nombre de documents a tornar.

Així doncs, si volguéssim obtenir els tres viatges que més han durat, ho podríem fer així:

```text
db.trips.find().sort({"tripduration":-1}).limit(3)
```

També podem filtrar prèviament a ordenar i limitar:

### Pàgina 37

```text
db.trips.find({usertype:"Customer"}).sort({"tripduration":-1}).limit(3)
```

Finalment, podem paginar utilitzant el mètode skip, per mostrar viatges de 10 a 10 a partir de la tercera pàgina, podríem fer una cosa així:

```text
db.trips.find({usertype:"Customer"}).sort({"tripduration":-1}).limit(10).skip(20)
```

### Pàgina 38

**Comptant Documents**

Per comptar el nombre de documents, en comptes de find utilitzarem el mètode countDocuments. Per exemple:

```text
> db.trips.countDocuments({"birth year":1977})
```

< 186

```text
> db.trips.countDocuments({"birth year":1977, "tripduration":{$lt:600}})
```

< 116

count

Des de la versió 4.0, els mètodes count a nivell de col·lecció i de cursor estan caducats (deprecated), i no se'n recomana la utilització. Tot i així, és molt comú utilitzar-lo com a mètode d'un cursor:

```text
db.trips.find({"birth year":1977, "tripduration":{$lt:600}}).count()
```

Quan tenim moltíssimes dades, si no necessitem exactitud però volem un valor estimat el qual trigui menys a aconseguir-se (utilitza les metadades de les col·leccions), podem fer servir estimatedDocumentCount

```text
> db.trips.estimatedDocumentCount({"birth year":1977})
```

< 10.000

```text
> db.trips.estimatedDocumentCount({"birth year":1977, "tripduration":{$lt:600}})
```

< 10.000

### Pàgina 39

**Modificant documents**

Ja hem vist que podem afegir dades mitjançant l'operació insertOne. A més, si volem inserir més d'un document alhora, podem fer ús de l'operació insertMany, que admet un array de documents.

Preparant una persona

Per a aquest apartat, inserirem dues vegades la mateixa persona sobre la qual realitzarem les modificacions:

```text
> db.people.insertMany([{nom: "Francesc Barragan", edat: 45, professio: "Professor"},
{nom: "Josep Barragan", edat: 45, professio: "Professor"},
{nom: "Pere Barragan", edat: 12, professio: "Estudiant"}])
< {
acknowledged: true,
insertedIds: {
'0': ObjectId("6532949b88c74b9656c772e3"),
'1': ObjectId("6532949b88c74b9656c772e4"),
'2': ObjectId("6532949b88c74b9656c772e5")
}
}
```

Per actualitzar (i fusionar dades), es fan servir els mètodes updateOne/updateMany depenent de quants documents volem que modifiqui. Ambdós mètodes requereixen 2  paràmetres: el primer és la consulta per esbrinar sobre quins documents, i al segon  paràmetre, els camps a modificar utilitzant els operadors d'actualització:

```text
db.people.updateOne({nom:"Bob"}, {$set:{nom:"Alice", professio:"Estudiant", salari: 123456}})
```

En realitzar la modificació, l'intèrpret d'ordres ens tornarà informació sobre quants documents ha trobat, modificat i més informació:

{ acknowledged: true, insertedId: null, matchedCount: 1, modifiedCount: 1, upsertedCount: 0 }

Com que hi ha més d'una persona amb el mateix nom, en utilitzar updateOne només

modificarà el primer document que ha trobat.

### Pàgina 40

Compte!

En versions antigues de MongoDB, a més d'utilitzar els operadors d'actualització, podíem passar-li com a paràmetre un document, de manera que MongoDB feia un reemplaçament dels camps, és a dir, si a l'origen hi havia 100 camps i a l'operació de modificació només hi posàvem 2, el resultat només contindria 2 camps. És per això que ara és obligatori utilitzar  els operadors.

Si quan actualitzarem, en el criteri de selecció no troba el document sobre el qual fer els canvis, no es realitza cap acció. Si volguéssim que en el cas de no trobar res inserís un nou document, acció coneguda com  a upsert (update + insert), cal passar-li un tercer paràmetre al mètode amb  l'objecte {upsert:true}. Si trobeu el document, el modificareu, però si no, en creareu un de  nou:

```text
db.people.updateOne({nom:"Bob Alice"},
{$set:{name:"Alice Bob", twitter: "@bobalice"}},
{upsert: true})
```

**Operadors d'actualització**

MongoDB ofereix un conjunt d’operadors per simplificar la modificació de camps.

L'operador més utilitzat és l'operador $set, el qual admet els camps que es modificaran. Si el camp no existeix, el creareu.

Per exemple, per modificar el salari faríem:

```text
db.people.updateOne({nom:"Bob"}, {$set:{salari: 1000000}})
```

Mitjançant $inc podem incrementar (o decrementar en negatiu) el valor d'una variable:

```text
db.people.updateOne({nom:"Alice"}, {$inc:{salari: 1000}})
db.people.updateOne({nom:"Bob"}, {$inc:{salari: -500}})
```

Per eliminar un camp d'un document, farem servir l'operador $unset.

D'aquesta manera, per eliminar el camp twitter d'una persona faríem:

```text
db.people.updateOne({nom:"Alice"}, {$unset:{twitter:''}})
```

### Pàgina 41

Altres operadors que podem utilitzar són $mul, $min, $max i $currentDate. Podem  consultar tots els operadors disponibles a https://www.mongodb.com/docs/manual/reference/operator/update/

Finalment, un cas particular de les actualitzacions és la possibilitat de reanomenar un camp mitjançant l'operador $rename:

```text
db.people.updateMany( {_id:1}, {$rename:{'nickname':'alias', 'cell':'movil'}})
```

Podeu consultar totes les opcions de configuració d'una actualització en aquest link.

**Reemplaçant un document**

Des de Mongo 3.2, podem fer servir l'operació replaceOne per substituir tot el contingut pel document que li passem com a paràmetre. Així doncs, si volem substituir el document del Bob, esborrant els camps que tingués i reemplaçant-los per nous podríem fer:

```text
db.people.replaceOne({nom:"Bob"},
{nom:"Bob",
cognomss:"Bob",
hobbies:["basquet","videojocs","spiderman"]})
```

**Control de la concurrència**

Quan es fa una actualització múltiple, MongoDB no realitza l'operació de manera atòmica (tret que utilitzem transaccions des del driver), cosa que provoca que es puguin produir pauses (pause yielding). Cada document en si és atòmic, per la qual cosa cap es quedarà a la meitat.

MongoDB ofereix el mètode findAndModify per trobar i modificar un document de manera atòmica, i així evitar que, entre la cerca i la modificació, l'estat del document es vegi  afectat. A més, torna el document modificat. Un cas d’ús molt comú és per a comptadors i  casos

### Pàgina 42

similars.

```text
db.people.findAndModify({
query: {nom:"Alice"},
update: {$inc:{salari:100, edat:-30}},
new: true
})
```

Per defecte, el document tornat serà el resultat que ha trobat amb la consulta. Si volem que  ens torneu el document modificat amb els canvis desitjats, necessitem utilitzar el  paràmetre new a true. Si no ho indiquem o ho posem a false, tindrem el comportament per  defecte.

**Actualitzacions sobre Arrays**

Per treballar amb arrays necessitem nous operadors que ens permetin tant introduir com eliminar elements d'una manera més senzilla que substituir tots els elements de l'array.

Els operadors que podem emprar per treballar amb arrays són:

Operador Propòsit

$push Afegeix un o més elements

$addToSet Afegeix un element sense duplicats

$pull Elimina un element

$pullAll Elimina diversos elements

$pop Elimina el primer o el darrer

Preparant els exemples

Per treballar amb els arrays, suposarem que tenim una col·lecció d'enllaços on emmagatzemarem un document per cada site, amb un atribut tags amb etiquetes sobre l'enllaç en qüestió:

### Pàgina 43

```text
db.enllacos.insertOne({titol:"www.google.es", tags:["mapes", "videos"]})
```

De manera que tindríem el següent document:

{ _id: ObjectId("633c60e8ac452ac9d7f9fe74"), titol: 'www.google.es', tags: [ 'mapes', 'videos' ] }

Afegint elements

Si volem afegir un o més elements, farem servir l'operador $push. Quan volem afegir diversos elements alhora, mitjançant l'operador $each us passem un array amb les dades:

```text
db.enllacos.updateMany({titol:"www.google.es"},
{$push: {tags:"blog"}} )
db.enllacos.updateMany({titol:"www.google.es"},
{$push: {tags:{$each:["calendari", "email", "mapes"]}}})
```

En fer estar modificació, el resultat del document seria:

{ _id: ObjectId("633c61b5ac452ac9d7f9fe75"), titol: 'www.google.es', tags: [ 'mapes', 'videos', 'blog', 'calendari', 'email', 'mapes' ] }

En utilitzar $push no es té en compte allò que conté l'array, per tant, si un element ja existeix, es repetirà i tindrem duplicats. Si volem evitar els duplicats, farem  servir $addToSet:

```text
db.enllacos.updateMany({titol:"www.google.es"}, addToSet:{tags:"cercador"}})
```

Si volem afegir més d'un camp alhora sense duplicats, hem de fer niu l'operador $each i gual que hem fet abans:

```text
db.enllacos.updateMany({titol:"www.google.es"}, addToSet:{tags:{$each:["drive", "traductor"]}}})
```

En canvi, si volem eliminar elements d'un array, farem servir l'operador $pull:

### Pàgina 44

```text
db.enllacos.updateMany({titol:"www.google.es"}, {$pull:{tags:"traductor"}})
```

Similar al cas anterior, amb $pullAll, eliminarem diversos elements d'una sola vegada:

```text
db.enllacos.updateMany({titol:"www.google.es"}, pullAll:{tags:["calendari", "email"]}})
```

Una altra manera d'eliminar elements de l'array és mitjançant $pop, el qual elimina el primer (-1) o l'últim ( 1) element de l'array:

```text
db.enllacos.updateMany({titol:"www.google.es"}, {$pop:{tags:-1}})
```

Operador posicional

Finalment, tenim l'operador posicional, el qual s'expressa amb el símbol $ i ens permet modificar l'element que ocupa una determinada posició de l'array sense saber exactament quina és aquesta posició.

Suposem que tenim les qualificacions dels estudiants (col·lecció students) en un document amb una estructura similar a la següent:

{ "_id" : 1, "notes" : [ 80, 85, 90 ] }

i volem canviar la qualificació de 80 per 82. Mitjançant l'operador posicional farem:

```text
db.students.updateOne( { _id: 1, notes: 80 }, { $set: { "notes.$" : 82 } } )
```

De manera similar, si volem modificar part d'un document que forma part d'un array, hem d'usar la notació punt després del $.

Per exemple, suposem que tenim aquestes qualificacions d'un alumne determinat, les quals formen part d'un objecte dins d'un array:

{ "_id" : 4, "notes" : [ { nota: 80, mitja: 75 }, { nota: 85, mitja: 90 }, { nota: 90, mitja: 85 } ] }

Podem observar com tenim cada qualificació com a part d’un objecte dins un array. Si volem

### Pàgina 45

canviar el valor de mitja a 89 de la qualificació del qual nota és 85, farem:

```text
db.students.updateOne( { _id: 4, "notes.nota": 85 }, { $set: { "notes.$.media" : 89 } } )
```

És a dir, la $ referència al document que ha complert el filtre de cerca. Més operadors posicionals

A més de l'operador posicional $, tenim disponible l'operador posicional $[] que indica que afecta tots els elements de l'array, i l'operador posicional $[identificador] que identifica quins elements de l'array compleixen una condició per al filtratge.

Podem consultar tota la documentació disponible sobre aquests operadors  a http://docs.mongodb.org/manual/reference/operator/update-array/

### Pàgina 46

**Esborrant documents**

Per esborrar, farem servir els mètode deleteOneo deleteMany, els quals funcionen de manera similar a findOne i find. Si no passem cap paràmetre, deleteOne esborrarà el primer document, o en el cas de deleteMany tota la col·lecció document a document. Si us passem un paràmetre, aquest serà el criteri de selecció de documents a eliminar.

```text
db.people.deleteOne({nombre:"Bob"})
db.people.deleteMany({nombre:"Alice"})
```

En eliminar un document, no podem oblidar que qualsevol referència al document que existeixi a la base de dades continuarà existint. Per aquest motiu, manualment també cal eliminar o modificar aquestes referències.

Eliminar un camp

Recordeu que eliminar un camp determinat d'un document no es considera una operació d'esborrament, sinó una actualització mitjançant l'operador $unset.

Si volem esborrar tota la col·lecció, és més eficient fer servir el mètode drop, ja que també elimina els índexs.

```text
db.people.drop()
```

Finalment, per eliminar una base de dades farem servir la comanda db.dropDatabase(), que eliminarà la base de dades sobre la qual ens trobem (en el nostre cas, a iabd):

```text
db.dropDatabase()
```

### Pàgina 47

**Referències**

- Manual de MongoDB
- Cheatsheet oficial
- Comparació entre SQL i MongoDB
- Cursos gratuïts de Mongo University
- Consultes solucionades sobre la col·lecció sample_restaurants.restaurants a

w3resource

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
