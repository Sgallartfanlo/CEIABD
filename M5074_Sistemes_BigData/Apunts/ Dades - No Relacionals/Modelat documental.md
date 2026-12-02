# Modelat documental

> M5074 · Sistemes de Big Data · NoSQL  

## Com utilitzar aquests apunts

La primera part és una guia complementària amb explicacions i exemples didàctics. La segona conserva el desenvolupament del PDF, ordenat per pàgines i blocs de contingut, incloent-hi les consultes i els resultats textuals disponibles. Els resultats del material són exemples, no mesures noves. Les credencials de connexió s’han substituït per marcadors quan s’han detectat.

## Guia d'estudi ampliada

El model documental parteix de les consultes, no d'una traducció mecànica de taules SQL. Cal mesurar la càrrega, decidir les relacions i aplicar patrons només quan aporten un benefici. Embeure dades llegides conjuntament redueix viatges al servidor; referenciar permet compartir entitats i evitar arrays sense límit.

| Patró | Problema que resol | Cost |
|---|---|---|
| Atribut | Molts camps similars | Consultes sobre arrays |
| Versionat de documents | Historial de canvis | Espai addicional |
| Versionat d'esquema | Migració gradual | Compatibilitat al codi |
| Polimòrfic | Entitats de formes diferents | Validació més complexa |
| Subconjunt | Poques dades consultades sovint | Duplicació |
| Aproximació | No cal exactitud immediata | Error acceptable |
| Referència estesa | Evitar lectures repetides | Sincronitzar còpies |
| Calculat | Repetició d'agregacions | Actualitzar derivats |
| Bucket | Molts esdeveniments petits | Dimensionar grups |
| Atípic | Documents excepcionalment grans | Tractament especial |

### Exemple complementari: comandes

```javascript
db.comandes.insertOne({clientId:"C1", estat:"pendent", linies:[{producteId:"P1", nom:"Teclat", preu:30, quantitat:2}]})
db.comandes.find({clientId:"C1"})
db.createCollection("clients_validats", {validator:{$jsonSchema:{bsonType:"object",required:["nom"],properties:{nom:{bsonType:"string"}}}}})
```

El preu a la línia és una fotografia històrica: modificar el catàleg no ha de canviar el preu d'una compra anterior. En canvi, una relació amb milions d'elements es modela habitualment amb referències al pare des del fill.

### Repàs resolt

- Relació 1:1 consultada conjuntament? Subdocument embegut.
- Relació 1:N sense límit? Referència des del costat N.
- Què determina la decisió? Cardinalitat, freqüència de lectura i escriptura, mida i atomicitat necessària.
- Per què validar? Per evitar tipus o camps incompatibles amb les expectatives de l'aplicació.

---

## Desenvolupament del material original

### Pàgina 2

**Índex**

Modelat documental................................................................................................................. 1 Introducció................................................................................................................................ 1 Metodologia.............................................................................................................................. 1

Simplicitat vs Rendiment.....................................................................................................2 Definir la càrrega.................................................................................................................3

Exemple de càrrega......................................................................................................4 Modelar les relacions................................................................................................................5

Referències manuals.......................................................................................................... 5 DBRef................................................................................................................................. 7 Dades embegudes..............................................................................................................8 Relacions 1:1.................................................................................................................... 10 Relacions 1:N....................................................................................................................11 Relacions N:M...................................................................................................................14 Jeràrquiques..................................................................................................................... 19 Patrons................................................................................................................................... 20

PATRONS: Representació................................................................................................21

Patró Atribut................................................................................................................ 21 Patró Versionat de documents....................................................................................22 Patró Versionat d'esquema.........................................................................................23 Patró Polimòrfic...........................................................................................................24 PATRONS: Freqüència d'accés........................................................................................ 24

Patró Subconjunt.........................................................................................................24 Patró Aproximació.......................................................................................................25 Patró Referència estesa..............................................................................................25 PATRONS: Agrupació.......................................................................................................27

Patró Calculat..............................................................................................................27 Patró Galleda/Bucket.................................................................................................. 27 Patró Atípic..................................................................................................................29 Altres patrons..............................................................................................................29 Validació d'esquemes............................................................................................................. 30 Referències.............................................................................................................................37

### Pàgina 3

**Introducció**

Abans d'estudiar com modelar de manera adequada les nostres dades en un model de  dades documental, en concret dins de MongoDB, és convenient recordar que:

- Mitjançant un document podem mantenir tota la informació que s'utilitza junta  en un únic

document, sense necessitat de separar les dades a diferents  col·leccions.
- Les propietats transaccionals ACID es compleixen a nivell de document. Si tenim  la

informació separada en diversos documents, hem de fer servir el model  transaccional de MongoDB de forma programativa.

Depenent del tipus de relació entre dos documents, normalitzarem les dades per minimitzar  la redundància, però mantenint en la mesura que sigui possible que mitjançant operacions atòmiques es mantingui la integritat de les dades. Per això, bé crearem referències entre  dos documents o aniuarem un document dins d'un altre, però intentant que la informació  més utilitzada càpiga en un únic document.

MongoDB és una base de dades documental, no relacional, on l'esquema no s'ha de basar  en l'ús de claus alienes/joins, ja que realment no existeixen. A l'hora de dissenyar un  esquema, si ens trobem que l'esquema és a 3FN o si quan fem consultes estem havent de  realitzar diverses consultes de manera programativa (primer accedir a una taula, amb  aquest _id anar a una altra taula, etc. o fem un ús extensiu de l'operador $lookup mitjançant el framework d'agregació) és que no estem seguint l’enfocament adequat.

En resum, dissenyar un bon model de dades documental suposarà que el nostre codi serà  més llegible i mantenible, així com tenir més rendiment de les nostres aplicacions, encara  que comporti la redundància de dades.

**Metodologia**

A l'hora de prendre decisions sobre el nostre model, la nostra primera decisió és si  modelarem per obtenir una major simplicitat de l'esquema o volem un millor rendiment.

Si el nostre equip de desenvolupament és petit o estem desenvolupant una única aplicació,  ens decantarem per la simplicitat quan les consultes solen ser sempre les mateixes, poden  aniuar la majoria d'entitats en un únic document. En canvi, si el nostre equip és gran,  múltiples aplicacions realitzen un gran nombre de lectures/escriptures, ens centrarem en el rendiment, considerant la mida de les dades, la quantitat de les operacions i la seva qualificació/importància, i envasant o

### Pàgina 4

relacionant els documents conforme sigui millor.

**Simplicitat vs Rendiment**

És més fàcil optimitzar el codi d'una aplicació per obtenir un rendiment millor que  simplificar el codi o l'esquema d'una aplicació complexa. Així doncs, al principi, sempre hem  d'apostar per la simplicitat. Des de MongoDB es recomana seguir la metodologia següent a l'hora de definir el nostre  model de dades, la qual han separat en tres fases:

Metodologia de modelatge de dades

1. Definir la càrrega (workload):

- Comprendre per a quines operacions estem modelant.
- Quantificar i qualificar les operacions de lectura i escriptura.
- Llistar les operacions més importants.

2. Modelar les relacions (relationships):

- Les relacions 1:1 normalment es modelen amb un document embegut
- les relacions 1:M i N:M mitjançant un array de documents o  referències a documents

d'una altra col·lecció.

### Pàgina 5

3. Reconèixer i aplicar patrons de disseny sobre l'esquema:

- Realitzar transformacions sobre l'esquema, que se centren en el  rendiment, el

manteniment o la simplificació dels requisits.

Si creuem la nostra decisió de simplicitat/rendiment amb la metodologia tenim:

Tot seguit veurem cadascuna d'aquestes fases detalladament.

**Definir la càrrega**

En aquesta primera fase és molt important comprendre per a quines operacions  estem modelant, per això hem de mesurar les dades a emmagatzemar, quantificar i  qualificar les operacions de lectura i escriptura, així com llistar les operacions més  importants, amb mètriques tipus operacions per segon, latència requerida o atributs  utilitzats a les consultes.

Per això, partirem de diferents escenaris d'ús de l'aplicació, els logs i les estadístiques  que tinguem disponibles o el coneixement dels analistes de negoci.

Depenent de la càrrega, pot provocar diferents solucions de modelatge, ja que en  unes poden ser més importants les lectures i en altres les escriptures.

Objectiu Simplicitat Simplicitat i Rendiment Rendiment

1. Definir la càrrega

Operacions més

freqüents

Majoria d'operacions

Mida de les dades Quantitat d'operacions

Totes les operacions

Mida de les dades Quantitat d'operacions Qualificació de les operacions

2. Entitats i relacions

Embeure sempre que

sigui possible Embeure i relacionar Embeure i relacionar

3. Patrons de transformació

Patró A Patrons A i B Patrons A, B i C

### Pàgina 6

**Exemple de càrrega**

El següent exemple està extret del curs M320 de Modelatge de dades de la MongoDB  University .

- Cas d'ús

o Una organització ha desplegat 100.000.000 de sensors  meteorològics. o L'objectiu és capturar en una base de dades les dades transmeses  de tots

els dispositius per fer prediccions i analitzar tendències.
- Dades principals

o Nombre de dispositius: 100.000.000
o Durada: 10 anys
o Anàlisi: 10 anys
- Supòsits:

o Per a les prediccions, són igual de vàlides les dades per hora que per

minuts.
o Per anàlisis més profundes, cal mantenir les dades per minuts.
- Operacions:

Actor CRUD Dades en operacions

Tipus d'operació

Ràtio Informació extra

sensor enviament de dades cada

minut

sensor_id mètriques escriptura 1.666.667 per

seg

s’emmagatzema una copia

(no fa falta redundància), 1000 bytes de dades llegits,

temps de vida 10 anys

sistema identificar sensors

inoperatius

sensor_id,

temps de mètriques

lectura 1 per hora

latència i temps de consulta d’1 hora,

mitjançant full scan de les dades,

les dades es renoven cada hora

sistema afegir dades cada hora sensor_id mètriques escriptura 1 per hora Redundància a la majoria de nodes,

temps de vida 10 anys

alista/científic

dades

Executar 10 consultes

analítiques per hora

Mètriques de

temperatura lectura

100 per hora (10 per hora per 10

analistes)

Latència i temps de consulta de 10 minuts mitjançant un full scan de les dades,

les dades es renoven cada hora

- Operació detallada:

o Actor: sensor o Descripció: Enviament de dades meteorològiques al servidor o Tipus: escriptura o Dades: sensor_id, timestamp, mètriques del sensor o Freqüència: 1.600.000 per seg === 100.000.000 per minut / 60

### Pàgina 7

o Mida de dades: 1000 bytes o Temps de vida: 10 anys o Durada de les dades: 1 node, sense necessitat de redundància

D'aquest supòsit podem deduir que la càrrega és majoritàriament d'escriptures (amb una  ràtio de 99% d'escriptures i 1% de lectures), on cal, en la mesura del possible, reduir-les o  agrupar-les. A més, la majoria de lectures requereixen un full scan de les dades amb baixa  latència, de manera que podem executar aquestes consultes sobre nodes dedicats a  l'analítica. La creació de consultes agregades o precalculades pot accelerar aquestes  consultes.

**Modelar les relacions**

Les aplicacions que fan servir MongoDB utilitzen dues tècniques per relacionar documents:

- Crear referències
- Embeure documents

**Referències manuals**

De manera similar a una base de dades relacional, s'emmagatzema el camp _id d'un  document en un altre document com a clau aliena. D'aquesta manera, l'aplicació fa una  segona consulta per obtenir dades relacionades. Aquestes referències són senzilles i  suficients per a la majoria de casos d’ús.

### Pàgina 8

Referències manuals

Per exemple, si ens basem en el gràfic anterior, podem aconseguir referenciar manualment aquests objectes de la manera següent:

```text
var idUsuario = ObjectId();
```

```text
db.usuario.insertOne({
_id: idUsuario,
nombre: "123xyz"
});
db.contacto.insertOne({
usuario_id: idUsuario,
telefono: "123 456 7890",
email: "xyz@ejemplo.com"
});
```

Per relacionar els dos documents, farem ús de l'operació $lookup per fer el join o farem una segona consulta per a la segona col·lecció. Un exemple de join mitjançant $lookup:

### Pàgina 9

```text
db.usuario.aggregate([ {
$lookup: {
```

```text
from: "contacto",
localField: "_id",
foreignField: "usuario_id",
as: "contacto_data"
}
}]);
```

I com a resultat obtenim un document amb l'usuari i la informació del contacte dins d'un  matriu embegut (encara que en aquest exemple només tenim un contacte per a l'usuari)

```text
{ _id: ObjectId("634589696e96ece54fbcbca2"),
```

```text
nombre: '123xyz',
contacto_data:
[ { _id: ObjectId("634589696e96ece54fbcbca3"),
usuario_id: ObjectId("634589696e96ece54fbcbca2"),
telefono: '123 456 7890',
email: 'xyz@ejemplo.com' } ] }
```

L'operador $lookup l'estudiarem en profunditat a la sessió següent.

**DBRef**

Són referències d'un document a un altre mitjançant el valor del camp _id, el nom de la  col·lecció i, opcionalment, el nom de la base de dades. Aquests objectes segueixen una  convenció per representar un document mitjançant la notació:

{ "$ref" : <nomColeccio>, "$id" : <valorCamp_id>, "$db" : <nomBaseDades> }

En incloure aquests noms, les DBRef permet referenciar documents localitzats a diferents col·leccions.

Així doncs, si reescrivim el codi anterior mitjançant DBRef hauríem que el contacte l'inserim  de la manera següent:

### Pàgina 10

```text
db. db.contacto.insertOne ( {
usuario_id: new DBRef("usuario", idUsuario),
telefono: "123-456-7890",
email: "xyz@example.com"
} );
```

I en recuperar-ho, veiem que ha emmagatzemat la referència:

```text
{
_id: ObjectId("6345899d6e96ece54fbcbca4"),
usuario_id: DBRef("usuario", ObjectId("634589696e96ece54fbcbca2")),
telefono: '123-456-7890',
email: 'xyz@example.com' }
```

De manera semblant a les referències manuals, mitjançant consultes addicionals s'obtindran  els documents referenciats. Molts drivers (inclòs el de Python, mitjançant la classe DBRef) contenen mètodes auxiliars  que realitzen les consultes amb referències DBRef automàticament.

Evita DBRef

Des de la pròpia documentació de MongoDB recomanen l'ús de referències manuals i  l'operador $lookup, tret que disposem documents d'una col·lecció que referencien  documents que es troben a diverses col·leccions diferents. Dades embegudes

En canvi, si dins d'un document emmagatzema les dades mitjançant subdocuments, ja  sigui dins d'un atribut o un array, podrem obtenir totes les dades mitjançant un únic accés,  sense necessitat de claus alienes ni comprovacions d'integritat referencial.

### Pàgina 11

Dades embegudes

Generalment, emprarem dades embegudes quan tinguem:

- relacions "conté" entre entitats, entre relacions de documents "un a un" o "un a pocs".
- relacions "un a molts" entre entitats. En aquestes relacions els documents fill (o  “molts”)

sempre apareixen dins del context del pare o del document “un”.

Les dades embegudes/incrustades ofereixen millor rendiment en permetre obtenir les  dades mitjançant una única operació, així com modificar dades relacionades en una sola  operació atòmica d'escriptura (sense necessitat de transaccions)

Un aspecte que cal tenir en compte és que un document BSON pot contenir un màxim de  16MB. Si volguéssim que un atribut contingui més informació, hauríem de fer servir l'API de  GridFS.

Estudiarem detalladament cadascun dels tipus de relacions, per intentar clarificar  quan és convenient utilitzar referències o dades embegudes.

### Pàgina 12

**Relacions 1:1**

Quan hi ha una relació 1:1, com pugui ser entre Persona i Currículum, o Persona i Direcció cal embeber un document dins l'altre, com a part d'un atribut:

persona.json

```text
{
```

```text
nombre: "Francesc",
edad: 50,
direccion: {
calle: "Secreta",
ciudad: "Blanes"
}
```

El principal avantatge d’aquest plantejament és que mitjançant una única consulta podem  obtenir tant els detalls de l’usuari com la seva adreça.

Un parell d'aspectes que ens poden portar a no embeure'ls són:

- la freqüència d’accés: Si a un d'ells s'accedeix rarament, potser convé tenir-los  separats per

alliberar memòria.
- la mida dels elements: Si n'hi ha un que és molt més gran que l'altre, o un el  modifiquem

moltes més vegades que l'altre, perquè cada cop que fem un canvi  en un document no hàgim de modificar l'altre serà millor separar-los en  documents separats.

Però sempre tenint en compte l'atomicitat de les dades, ja que si necessitem modificar els  dos documents alhora, haurem d'embeure’n un dins de l'altre.

### Pàgina 13

**Relacions 1:N**

Anem a distingir dos tipus:

- 1 a pocs (1:F) (one to few), com per exemple, dins d'un bloc, la relació  entre Missatge i

Comentari. En aquest cas, la millor solució és crear un array  dins de l'entitat 1 (en el nostre cas, Missatge). D'aquesta manera, el Missatge conté un array de Comentari:

missatge.json

```text
{
titulo: "La broma asesina",
url: "http://es.wikipedia.org/wiki/Batman:_The_Killing_Joke",
texto: "La dualidad de Batman y Joker",
comentarios: [
{
autor: "Bruce Wayne",
fecha: ISODate("2025-10-11T09:31:32Z"),
comentario: "A mí me encantó"
},
{
autor: "Bruno Díaz",
fecha: ISODate("2025-10-11T10:07:28Z"),
comentario: "El mejor"
}
]
```

```text
}
```

Vigilar la mida

Hem de tenir sempre present la restricció dels 16MB de BSON. Si hem de embeure molts documents i aquests son grans, s’ha de vigilar i no arribar a aquesta grandària. Si volem saber quan ocupa un document, en el shell podem obtenir la seva grandària mitjançant la comanda bsonsize:

```text
> var p = db.people.findOne()
> bsonsize(p)
```

### Pàgina 14

- 1 a molts (1:N) (one to many), com pot ser entre Editorial i Llibre. Per a aquest  tipus de relació és
millor fer servir referències entre els documents col·locant la  referència al costat del molts:

editorial.json

```text
{
```

```text
_id: 1,
nombre: "O'Reilly",
pais: "EE.UU."
}
```

llibres.json

```text
{
```

```text
_id: 1234,
titulo: "MongoDB: The Definitive Guide",
autor: [ "Kristina Chodorow", "Mike Dirolf" ],
numPaginas: 216,
editorial_id: 1,
},
{
_id: 1235,
titulo: "50 Tips and Tricks for MongoDB Developer",
autor: "Kristina Chodorow",
numPaginas: 68,
editorial_id: 1,
}
```

Si cada cop que recuperem un llibre volem tenir el nom de l'editorial i amb una  sola consulta recuperar totes les dades, en comptes de posar la referència a  l'editorial, podem embeure tota la informació (això es coneix com el  patró referència estesa), a costa que un futur canvi en el nom de l'editorial  comporti modificar molts llibres:

### Pàgina 15

llibres2.json

```text
{
_id: 1234,
titulo: "MongoDB: The Definitive Guide",
autor: [ "Kristina Chodorow", "Mike Dirolf" ],
numPaginas: 216,
editorial: {
_id: 1,
nombre: "O'Reilly",
pais: "EE.UU."
}
},{
_id: 1235,
titulo: "50 Tips and Tricks for MongoDB Developer",
autor: "Kristina Chodorow",
numPaginas: 68,
editorial: {
_id: 1,
nombre: "O'Reilly",
pais: "EE.UU."
}
}
```

Un cas particular en les relacions un a molts que es tradueixen en documents  encastats és quan la informació que ens interessa té un valor concret en un  moment determinat. Per exemple, dins d'una comanda, el preu dels productes  s'ha d'embeure ja que si en un futur es modifica el preu d'un producte  determinat a causa d'una oferta, la comanda realitzada no n'ha de modificar el preu total.

De la mateixa manera, en emmagatzemar la direcció d’una persona, també és  convenient embeure-la. No volem que l'adreça d'enviament d'una comanda ja  enviada es modifiqui si un usuari canvia les dades personals.

En canvi, si necessitem accedir per separat als diferents objectes d'una relació,  pot ser que ens convingui separar-lo en dues col·leccions diferents, encara que  després hàgim de fer un join.

- 1 a moltíssims/tropecients (1:S) (one to squillions/zillions), com pot ser entre  una aplicació i els
missatges del log, els quals poden arribar a tenir un volum de  milions de missatges per aplicació.
Tenint sempre al cap la restricció dels 16MB  de BSON, podem modelar aquestes relacions
mitjançant un array de  referències:

### Pàgina 16

aplicacio.json

```text
{
```

```text
_id: ObjectId("111111"),
nombre: "Gestión de clientes",
```

```text
}
```

logs.json

```text
{
```

```text
_id: ObjectId("123456"),
app: ObjectId("111111"),
actividad: "Alta Cliente",
mensaje: "El cliente XXX se ha creado correctamente",
date: ISODate("2025-10-12")
},
{
_id: ObjectId("123457"),
app: ObjectId("111111"),
actividad: "Modificación Cliente",
mensaje: "No se ha podido modificar el XXX por un error del sistema",
date: ISODate("2025-10-12")
},
```

D’aquesta manera, passem la relació de 1 a molts a realment ser de molts a 1,  on cada missatge de log emmagatzema l’aplicació a la qual pertanyen, i ja no  hem de mantenir un array de logs dins de cada aplicació. Relacions N:M

Més que relacions molts a molts, solen ser relacions a pocs a pocs, com per exemple, Llibre i Autor, o Professor i Estudiant.

Suposem que tenim llibres modelats de la següent manera:

### Pàgina 17

llibre.json

```text
{
_id: 1,
titulo: "La historia interminable",
anyo: 1979
```

```text
}
```

I autors amb la següent estructura:

autor.json

```text
{
_id: 1,
nombre: "Michael Ende",
pais: "Alemania"
}
```

Podem resoldre aquesta relació de tres maneres:

1. Seguint un enfocament relacional, emprant un document com l'entitat que  agrupa amb
referències manuals els dos documents.

llibre-autor.json

```text
{
```

```text
_id: 1,
autor_id: 1,
libro_id: 1
}
```

Aquest enfocament es desaconsella perquè heu d'accedir a tres col·leccions per  obtenir tota la informació.

2. Mitjançant 2 documents, cadascun amb un array que contingui els  identificadors de l'altre
document (2 Way Embedding). Cal anar amb compte  perquè podem tenir problemes
d'inconsistència de dades si no actualitzem  correctament.

llibre-amb-autors.json

### Pàgina 18

```text
{
```

```text
_id: 1,
titulo: "La historia interminable",
anyo: 1979,
autores: [1]
},{
_id: 2,
titulo: "Momo",
anyo: 1973,
autores: [1]
}
```

autor-amb-llibres.json

```text
{
_id: 1,
nombre: "Michael Ende",
pais: "Alemania",
libros: [1, 2]
}
```

Nota: Tot i que tenim informació redundant

En utilitzar referències per representar una relació molts a molts, realment  només necessitem un array de referències en només una de les col·lecció. Si  ens fixes en l'atribut llibres de la col·lecció s autor-amb-llibres ¿podríem obtenir tots  els llibres d'un autor? Per suposat. I sí que volguéssim obtenir tots els llibres  d'autors alemanys, encara que ens toqués fer un join , també ho podríem aconseguir.

Dit això, encara que podem tenir un array a les dues col·leccions, depenent del  cas, pot comportar una sobrecàrrega extra innecessària.

3. Embeure un document dins un altre (One Way Embedding). Per exemple:

### Pàgina 19

llibre-amb-autors-embebits.json

```text
{
_id: 1,
titulo: "La historia interminable",
anyo: 1979,
autores: [{nombre:"Michael Ende", pais:"Alemania"}]
},{
_id: 2,
titulo: "Momo",
anyo: 1973,
autores: [{nombre:"Michael Ende", pais:"Alemania"}]
}
```

En principi, aquest enfocament no es recomana perquè el document pot créixer  molt i provocar anomalies de modificacions on la informació no és consistent. Si  s'opta per aquesta solució, cal tenir en compte que si un document depèn d'un  altre per crear-lo. Per exemple, en una col·lecció que relacioni professor amb  alumnes, si posem els professors dins dels estudiants, no podrem donar d'alta  professors sense haver donat d'alta prèviament un alumne.

A tall de resum, en les relacions N:M, cal establir la mida de N i M. Si N com a  màxim val 3 i M 500000, aleshores hauríem de seguir un enfocament d'embolicar la N dins de la M (One Way Embedding) .

En canvi, si N val 3 i M val 5, aleshores podem fer que tots dos embeven a l'altre  document (Two Way Embedding).

Nota: Rendiment i Integritat

Com a resum, embeure documents ofereix un millor rendiment que referenciar, ja que amb  una única operació (ja sigui una lectura o una escriptura) podem accedir a diversos  documents. Nota: Compte amb els arrays

Els array no poden créixer de manera descontrolada. Si hi ha un parell de centenars de documents al costat de N, no cal embeure'ls. Si hi ha més d'uns quants milers de documents  al costat de N, no cal fer servir un array de referències. Arrays amb una alta cardinalitat són  una clara pista per no embeure.

### Pàgina 20

Autoavaluació

Tenim magatzems , dels quals, a més del seu nom, necessitem guardar la seva adreça , amb el seu carrer, ciutat, província i país. No tindrem més de 200 magatzems. Cadascun dels magatzems emmagatzemarà productes , fins a un màxim de 10 milions per magatzem. De cada producte, a més del seu codi, nom i descripció, guardarem els darrers 200 preus als quals s'ha venut cada producte. A més a més, cada producte pot tenir opinions creades per usuaris, fins a un màxim de 1.000. Per a aquestes opinions, a més de les dades de l’usuari, emmagatzemarem la data i el text de l’opinió.

Pel que fa als usuaris , el sistema espera emmagatzemar un màxim de 10 milions d'usuaris, i d'aquests, a més del nom, en guardarem l'adreça completa (carrer, ciutat i codi postal) on enviar els productes, així com fins a un màxim de 10 targetes de crèdit amb què realitza els pagaments. De les targetes emmagatzemarem el tipus, número bancari, data d'expedició i codi de seguretat.

Quantes col·leccions crearies? Solució:

### Pàgina 21

**Jeràrquiques**

Si hem de modelar alguna entitat que tingui fills i ens importa les relacions pare-fills (categoria-subcategoria), podem embeure un array amb els fills d'un document (children)  com embeure un array amb els pares d'un document (ancestors)

Més informació a https://www.mongodb.com/docs/manual/applications/data-models-tree structures/

### Pàgina 22

**Patrons**

Ara que ja hem estudiat com modelar les relacions entre diferents documents, hi ha  un conjunt de patrons , i igual d'important, antipatrons , que ens poden ajudar a l'hora de  dissenyar o migrar un sistema.

Podem agrupar els patrons en tres categories:

- Representació: atribut, versionat de documents i esquema, polimòrfic
- Freqüència d'accés: subconjunts, aproximació, referència estesa
- Agrupació: calculat, galleda(bucket), atípic

Patrons i Casos d'Ús - mongodb.com

### Pàgina 23

**PATRONS: Representació**

Els patrons de representació se centren en la representació de l’esquema. Destaquem els  patrons:

o Atribut o Versionat de document o Versionat d'esquema o Polimòrfic

**Patró Atribut**

El patró atribut/attribute s'utilitza quan tenim un conjunt de valors separats entre diversos  camps que semànticament estan agrupats.

Suposem que tenim un document amb informació sobre el preu d'un producte:

```text
{
```

```text
producto: "ps5",
precio_es: 549.99,
precio_uk: 479.99,
precio_us: 499.99
}
```

Agrupem els atributs en un camp preus (normalment un array de documents embeguts):

```text
{
producto: "ps5",
precios: [
{ pais: "es", precio: 549.99},
{ pais: "uk", precio: 479.99},
{ pais: "us", precio: 499.99},
]
}
```

En afegir un nou element, en comptes d'afegir un nou camp al document, crearem un nou document dins l'array.

A més, amb aquest patró podríem afegir més informació, com ara la moneda:

### Pàgina 24

```text
{
```

```text
producto: "ps5",
precios: [
{ pais: "es", precio: 549.99, moneda:"eur"},
{ pais: "uk", precio: 479.99, moneda:"pound"},
{ pais: "us", precio: 499.99, moneda:"dollar"},
]
}
```

Com a avantatge, podem destacar que aquesta solució facilita la indexació dels camps i que permet fer l'ordenació de les dades pels camps embeguts.

**Patró Versionat de documents**

El patró versionat de documents / document versioning s’utilitza quan necessitem mantenir diferents versions d’un document, per exemple, per mantenir un històric. En aquest cas, podem afegir un atribut revisió (de manera similar a com ho fa git ) com un comptador amb les diferents versions de cada document. A més, tindrem dues col·leccions,  una amb les dades històriques, i una altra amb les darreres dades (i sobre la qual se solen  fer les consultes).

Imatge extreta de MongoDB University

### Pàgina 25

**Patró Versionat d'esquema**

El patró versionat d'esquema/ schema versioning s'utilitza quan tenim diferents esquemes  per a un mateix document, ja sigui per una evolució del nostre model, per la integració de  dades externes, etc...

Per això afegirem un atribut schema_version per indicar quina versió de l'esquema  compleixen les dades i poder identificar l'estructura del document amb què estem  treballant. A més, ens permet evitar el downtime en fer l'actualització de l'esquema  facilitant la transició de l'esquema antic al nou.

Suposem que partim del següent esquema per als nostres clients:

client.json

```text
{
```

```text
_id: ObjectId("12345"),
nombre: "Francesc Barragan",
email: "fbarragan@sapalomera.cat",
telefono: "610 01 23 45"
}
```

I a mesura que evoluciona la nostra aplicació veiem que anem afegint més i més mètodes de contacte, per la qual cosa decidim crear un document embegut per agrupar funcionalment aquestes dades. Aquesta acció pot provocar accessos erronis al telèfon o al correu  electrònic, per la qual cosa creem l'atribut schema_version per saber quina és l'estructura  que la nostra aplicació espera llegir:

client-esquema-v2.json

```text
{
```

```text
_id: ObjectId("12345"),
schema_version: 2,
nombre: "Francesc Barragan",
contacto: {
email: "fbarragan@sapalomera.cat",
telefono: "610 01 23 45",
twitter: "@francescbarragan"
}
```

### Pàgina 26

**Patró Polimòrfic**

El patró polimòrfic/ polymorphic s'utilitza quan tenim un conjunt de documents que tenen  més similituds que diferències i necessitem que estiguin en una única col·lecció.

Suposem que tenim una base de dades sobre pel·lícules, i tenim una col·lecció per als  directors, una altra per als actors/actrius, una altra per als músics, etc... Clarament aquests  documents compartiran molts atributs, com són el nom, la data de naixement , sexe, lloc  d'origen, etc... els quals podem col·locar a la mateixa col·lecció afegint un atribut type amb  el tipus del document (per exemple, actor, música, director, etc...). Aquelles dades que són diferents, les podem col·locar en subdocuments per agrupar els seus atributs de manera  semàntica.

En agrupar-los en una única col·lecció, a més de ser més fàcil d'implementar, permet  unificar les consultes en una única col·lecció.

**PATRONS: Freqüència d'accés**

Són els patrons que hem d'utilitzar quan els casos d'ús facin lectures de manera intensiva, i  en destaquen els patrons:

o Subconjunt o Aproximació o Referència estesa

**Patró Subconjunt**

El patró subconjunt/ subset s'utilitza quan tenim documents molt grans, amb molts atributs  i que contenen col·leccions de molts documents que normalment no es necessiten en  recuperar un document.

És a dir, tenim documents dels quals només necessitem un subconjunt de les vostres  dades. En aplicar aquest patró, creem dues col·leccions, una amb les dades originals, i una  altra els atributs més utilitzats, relacionant ambdues col·leccions mitjançant un atribut que  creï una relació 1:1.

Si prenem l'exemple de la base de dades de pel·lícula, en entrar en una pel·lícula  normalment no recuperarem tota la informació de la mateixa ni el llistat complet d'actors i  la resta de personal que hi hagi treballat. Probablement, amb una petita sinopsi, el director i  els tres o quatre actors/actrius principals sigui suficient, cosa que comporta consultes més  ràpides i menys temps de resposta en transmetre menys informació.

### Pàgina 27

**Patró Aproximació**

El patró aproximació/approximation s'utilitza quan tenim una aplicació que fa moltíssimes escriptures i l'exactitud en el resultat no és prioritari.

Per exemple, si necessitem emmagatzemar la quantitat de visites a una pàgina web, o la  població d'una ciutat determinada, amb un valor aproximat de les dades pot ser  suficient. En comptes de fer una operació d'inserció/modificació amb cada visita, l'aplicació  client pot anar acumulant les operacions i comunicar-se amb la base de dades cada 100  operacions, cosa que suposa estalviar-nos 99 operacions.

L'aplicació client pot utilitzar un comptador per anar comptant les operacions i en arribar a  100 realitzar una modificació o, en comptes d'un comptador, trucar a una funció que retorni  un nombre aleatori entre 0 i 100, el qual tornarà 0 al voltant de l'1% de vegades, de manera  que en complir-se la condició, fem l'operació de modificació. D'aquesta manera, aconseguirem fer menys escriptures i mantenir certs valors estadístics  vàlids. En contra, no tindrem el valor exacte i la implementació s'ha de fer al client.

**Patró Referència estesa**

El patró referència estesa/extended reference s'utilitza quan veiem que fem molts join per  obtenir tota la informació a què l'aplicació sol accedir. Per això, duplicarem les dades dels documents referenciats.

Tot i que ja vam veure un exemple d'aquest patró en les relacions 1:N, suposem que tenim  una col·lecció de comandes que fa referència al client que realitza la compra:

comandes.json

```text
{
```

```text
_id: ObjectId("12345"),
fecha: ISODate("2025-10-13T17:41:33Z"),
cliente_id: ObjectId("112233"),
pedido: {
producto: "ps5",
cantidad: 1,
precio: 499
}
```

I una altra col·lecció de clients amb les dades del comprador:

### Pàgina 28

clients.json

```text
{
```

```text
_id: ObjectId("112233"),
nombre: "Francesc Barragan",
calle: "Secreta",
ciudad: "Blanes",
categoria: "Platino",
contacto: [
{
tipo: "email",
valor: "fbarragan@sapalomera.cat"
},     {
tipo: "telefono",
valor: "610 01 23 45"
}
]
}
```

Si cada cop que recuperem una comanda ens interessa el nom i l'adreça de la persona que  la realitza, necessitarem sempre un join. El patró referència estesa es tradueix a duplicar les  dades encara que hi hagi redundància per evitar aquest join:

comandes-estès.json

```text
{
_id: ObjectId("12345"),
fecha: ISODate("2025-10-13T17:41:33Z"),
cliente: {
_id: ObjectId("112233"),
nombre: "Francesc Barragan",
calle: "Secreta",
ciudad: “Blanes”
```

```text
},
pedido: {
producto: "ps5",
cantidad: 1,
precio: 499
}
}
```

### Pàgina 29

**PATRONS: Agrupació**

Els patrons d'agrupació s'utilitzen per escalar l'esquema ràpidament i  eficientment. S'utilitzen per a aplicacions que fan moltes més lectures que escriptures,  destacant els patrons:

o Calculat o Galleda/Bucket o Atípic

**Patró Calculat**

El patró calculat/computed s'utilitza quan volem evitar haver de recalcular dades a cada  lectura. Per això, en una col·lecció a part es guarden les dades calculades, de manera que  quan arriba un nou registre a la col·lecció amb les dades, es recalcula aquest valor i es  modifica el document oportú a la col·lecció de dades calculades.

Patró calculat - mongodb.com

Aquest patró té sentit en aplicacions on hi ha moltes més lectures que escriptures, ja que el  càlcul es fa en temps d'escriptura.

**Patró Galleda/Bucket**

Quan treballem amb IoT, analítica de dades, o sèries temporals, és normal crear una  col·lecció amb un document per cada mesura que es prengui.

### Pàgina 30

sensor.json

```text
{
sensor_id: 12345,
timestamp: ISODate("2025-01-31T10:00:00.000Z"),
temp: 40
},
{
sensor_id: 12345,
timestamp: ISODate("2025-01-31T10:01:00.000Z"),
temp: 40
},
```

Per evitar la creació d'índexs que ocupin moltíssima memòria RAM, mitjançant el  patró bucket crearem un array de documents amb cada mesura i un resum amb les  dades agregades:

sensor-cub.json

```text
{
```

```text
sensor_id: 12345,
fecha_inicio: ISODate("2025-01-31T10:00:00.000Z"),
fecha_fin: ISODate("2025-01-31T10:59:59.000Z"),
medidas: [
{
timestamp: ISODate("2025-01-31T10:00:00.000Z"),
temp: 40
},
{
timestamp: ISODate("2025-01-31T10:01:00.000Z"),
temp: 40
}
],
cantidad: 2,
suma: 80
}
```

Aquests documents els podem agrupar per hores, dies, etc... els quals podem col·locar en col·leccions amb dades trimestrals, anuals, etc... D'aquesta manera, ens facilita

### Pàgina 31

l'emmagatzematge, l'anàlisi i la purga de les dades dins dels requisits temporals de les  nostres aplicacions.

**Patró Atípic**

El patró atípic/outlier s’utilitza quan tenim dades que són atípiques, és a dir, que se surten del  rang normal de comportament de l’aplicació.

Suposem que tenim una aplicació de cinema on marquem en una llista les pel·lícules que  volem veure (whistlist), i suposem que els usuaris col·locaran dins aquest array un màxim de  100 pel·lícules. Què passa si un usuari vol afegir 1000 pel·lícules? Aquest usuari és un cas  atípic, i en comptes de canviar tot el model de dades, es crea una excepció mitjançant el  patró atípic.

Per això, podem afegir un atribut al document, al qual podem trucar outlier que  marcarem true quan necessitem accedir a una altra col·lecció per recuperar les pel·lícules  favorites que falten a l'usuari. Amb una primera consulta, si veiem que en tenim un outlier, des de l'aplicació farem  el join per recuperar la resta de dades.

**Altres patrons**

- Patró Arbre/Tree : Per a la representació de dades jeràrquiques i evitar joins a  l'hora de fer
consultes, incloent-hi la referència de fills, pares, array
d'ancesters , etc...

- Patró Preassignació / Pre-Allocation : El qual planteja una definició inicial d'una  estructura de
dades per simplificar-ne posteriorment l'ús. Aquest patró era més  necessari en versions antigues
de MongoDB, quan gestionava la memòria de  manera menys eficient que les versions actuals.

### Pàgina 32

**Validació d'esquemes**

Tot i que els esquemes són dinàmics i podem afegir nous camps conforme  evoluciona el nostre model, podem validar els esquemes per a:

- assegurar l’existència d’un camp.
- assegurar que un camp està emplenat (no nul).
- assegurar el tipus de dades d’un camp.
- restringir entre un conjunt de valors.

I si falla la validació?

El comportament dels validadors respecte als documents previs i com comportar-se quan un document no passa una validació els podem ajustar mitjançant les opcions validationLevel i a validationAction l'hora de crear la col·lecció .

Des de la versió 3.6 de MongoDB, podem indicar de forma explícita un esquema a l'hora  de crear una col·lecció, passant-li a la propietat validator un $jsonSchema per validar els  documents .

Per això, definim un document amb, almenys, les propietats:

- required: indica els camps obligatoris
- properties: defineix els noms dels camps i els seus tipus (mitjançant la  propietat bsonType).

Per exemple, ens basarem en un document que vam veure a la sessió anterior:

```text
yo = {
_id: ObjectId("631704a042aae0893122f2d6"),
nombre: ‘Francesc’,
apellidos: 'Barragan',
fnac: ISODate("1975-01-08T00:00:00.000Z"),
hobbies: [ 'programación', 'videojuegos', 'baloncesto' ],
casado: true,
hijos: 1,
contacto: { twitter: '@francescbarragan', email:
'fbarragan@sapalomera.cat' },
fechaCreacion: Timestamp({ t: 1662452896, i: 1 })
```

```text
}
```

### Pàgina 33

Podríem definir el seu validador de la manera següent:

```text
validador = {
validator: {
$jsonSchema: {
bsonType: "object",
required: [ "nombre", "fnac", "contacto"],
title: "Validador de personas",
properties: {
nombre: {
bsonType: "string",
description: "debe ser un string y es un campo obligatorio"
},
apellidos: {
bsonType: "string"
},
fnac: {
bsonType: "date"
},
hobbies: {
bsonType: "array",
uniqueItems: true,
items: {
bsonType: "string",
}
},
casado: {
bsonType: "bool"
},
hijos: {
bsonType: "int",
minimum: 0,
maximum: 49,
description: "la cantidad de hijos debe ser positiva e inferior a 50"
},
contacto: {
bsonType: "object",
required: [ "email" ],
properties: {
"twitter": { bsonType: "string" },
"email": { bsonType: "string" }
}
},
fechaCreacion: {
bsonType: "timestamp"
}
}
}
}
}
```

### Pàgina 34

```text
db.createCollection("personas", validador)
```

De manera que si ara inserim la persona, no tindrem cap error. Crearem una nova persona  que no compleixi la validació:

```text
mal = {
nombre: 'Usuario mal',
hijos: 333,
contacto: { twitter: '@usuario_mal'}
}
db.personas.insertOne(mal)
```

I rebrem un error de validació descrivint els errors trobats:

```text
MongoServerError: Document failed validation
Additional information:
{ failingDocumentId: {},
details:
{ operatorName: '$jsonSchema',
title: 'Validador de personas',
schemaRulesNotSatisfied:
[ { operatorName: 'properties',
propertiesNotSatisfied:
[ { propertyName: 'hijos',
```

```text
details:
[ { operatorName: 'maximum',
specifiedAs: { maximum: 49 },
reason: 'comparison failed',
consideredValue: 333 } ] },
{ propertyName: 'contacto',
```

```text
details:
[ { operatorName: 'required',
specifiedAs: { required: [ 'email' ] },
missingProperties: [ 'email' ] } ] } ] },
{ operatorName: 'required',
specifiedAs: { required: [ 'nombre', 'fnac', 'contacto' ] },
missingProperties: [ 'fnac' ] } ] } }
```

### Pàgina 35

Nota: Expressions de validació

També podem afegir expressions de validació entre camps, de manera que el valor d’un  camp depèn del valor d’un altre:

```text
db.createCollection{ "ventas", {
validator: {
"$and": [
{ // Mediante expresiones de consultas
"$expr": {
"$lt": ["$lineaPedido.precioConDescuento", "$lineaPedido.precio"]
}
},
{ // Mediante el esquema JSON
"$jsonSchema": {
"properties": {
"productos": { "bsonType": "array" }
}
}
}
]
}
```

Un cas particular és quan volem restringir el domini d'un camp entre un conjunt de  valors. Per això, hem d'emprar el tipus enum:

```text
validadorConsolas = {
$jsonSchema: {
bsonType: "object",
title: "Validador de consolas",
properties: {
videoconsola: {
enum: [ "No", "Playstation", "Xbox", "Nintendo", "Otra" ],
description: "Debe ser Playstation, Xbox, Nintendo o No/Otra"
```

```text
}
}
}
}
```

### Pàgina 36

Validant una col·lecció existent Si volem afegir una validació a una col·lecció ja existent, podem fer ús de l'ordre collM (Per poder executar collMod l'usuari necessita permisos d'administrador, i amb MongoAtlas,  l'usuari que se'ns cregui per defecte no té els permisos necessaris.):

```text
db.runCommand({"collMod": <nombreColeccion>, "validator":
esquemaValidador>})
```

Així doncs, podem substituir la validació prèvia amb la nova sobre la col·lecció de persones mitjançant:

```text
.db.runCommand({"collMod": "personas", "validator": validadorConsolas})
```

Obtenint el validador

Si volem saber quin validador té una determinada col·lecció, mitjançant MongoDB Compass podem accedir a la pestanya Validation*, i a més de comprovar el validador existent, podem canviar el comportament i el nivell de validació:

Validació de documents a MongoDB Compass

### Pàgina 37

Si volem obtenir el validador mitjançant ordres, podem emprar el mètode getCollectionInfos passant-li la col·lecció de la qual volem informació:

```text
> db.getCollectionInfos( { name: "personas" } )[0].options.validator
< {
'$jsonSchema': {
bsonType: 'object',
title: 'Validador de consolas',
...
```

```text
}
```

O mitjançant l'ordre de base de dades listCollections:

```text
> > db.runCommand ( { listCollections: 1, filter: { name: "personas" } }
```

```text
)
```

```text
< {
cursor: {
id: Long("0"),
ns: 'iabd.$cmd.listCollections',
firstBatch: [
{
name: 'personas',
type: 'collection',
options: {
validator: {
'$jsonSchema': {
bsonType: 'object',
title: 'Validador de consolas',
...
} }
```

Més informació sobre la validació d'esquemes a:
- https://www.mongodb.com/docs/manual/core/schema-validation/
- https://www.digitalocean.com/community/tutorials/how-to-use- schema-validation-in mongodb

Consell final

Independentment de la càrrega, la manera que modelem les relacions i els patrons que  apliquem,

### Pàgina 38

el més important és que el modelatge dependrà directament de la manera que  les nostres aplicacions accedeixin a les dades. Per això, és tan important definir primer els  casos d'ús/històries d'usuari que provocaran l'accés a les dades.

### Pàgina 39

**Referències**

- 
Curs M320: Data Modeling de la MongoDB University
- 
Vídeo A Complete Methodology of Data Modeling for MongoDB
- 
New Cardinality Notations and Styles for Modeling NoSQL Document-store  Databases
- 
MongoDB Schema Design Best Practices
- 
6 Rules of Thumb for MongoDB Schema Design
- 
Performance Best Practices: MongoDB Data Modeling and Memory Sizing

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
