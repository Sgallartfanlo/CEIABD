# Replicació i particionament

> M5074 · Sistemes de Big Data · NoSQL  
## Com utilitzar aquests apunts

La primera part és una guia complementària amb explicacions i exemples didàctics. La segona conserva el desenvolupament del PDF, ordenat per pàgines i blocs de contingut, incloent-hi les consultes i els resultats textuals disponibles. Els resultats del material són exemples, no mesures noves. Les credencials de connexió s’han substituït per marcadors quan s’han detectat.

## Guia d'estudi ampliada

Replicar és mantenir còpies; particionar és repartir dades. Es poden combinar: cada shard pot ser un replica set. En un conjunt de tres membres votants, la majoria és dos; amb un sol membre accessible no es pot elegir un primari. L'oplog permet aplicar canvis als secundaris de manera asíncrona. La replicació no substitueix una còpia de seguretat independent.

```mermaid
flowchart TD
  C[Client] --> M[mongos]
  M --> S1[Shard 1: replica set]
  M --> S2[Shard 2: replica set]
  M --> CFG[Config server replica set]
```

| Configuració | Objectiu |
|---|---|
| Read preference | On s'envien les lectures |
| Write concern | Confirmacions exigides a l'escriptura |
| Read concern | Visibilitat i garanties de lectura |
| Shard key | Determina la distribució i encaminament |

```javascript
rs.status()
rs.conf()
db.adminCommand({hello:1})
// Executar les ordres següents només des de mongos d'un laboratori configurat:
sh.status()
```

Una shard key de rang facilita consultes per interval, però una clau creixent pot concentrar escriptures. La distribució hash tendeix a repartir valors, però dificulta dirigir consultes per interval. Una consulta que no inclou la shard key pot requerir consultar diversos shards. Un entorn Docker amb tres nodes al mateix host és una simulació, no alta disponibilitat física.

### Repàs resolt

- Àrbitre: vota però no guarda dades.
- `w: "majority"`: exigeix confirmació segons la majoria requerida; no significa que totes les rèpliques hagin aplicat el canvi.
- `secondaryPreferred`: permet prioritzar secundaris i pot llegir dades endarrerides.
- Què és un chunk? Un interval de valors de la shard key gestionat pel clúster.

---

## Desenvolupament del material original

### Pàgina 2 — Objectius

- Entendre els conjunts de rèpliques: primari, secundaris, àrbitres i

oplog

- Desplegar un replica set amb Docker Compose i treballar-hi des de

```text
mongosh
```

- Configurar preferències de lectura, write concern i read concern

- Analitzar la tolerància a fallades i el procés de votació

- Conèixer els components d'un sharded cluster i triar una bona

shard key

- Particionar col·leccions per rangs i per hash i comprovar-ne la

distribució

### Pàgina 3 — Replicació

**Còpies de les dades en diversos servidors per a l'alta disponibilitat**

### Pàgina 4 — Conjunt de rèpliques (replica set)

Aplicació

client

```text
Primari
lectura i escriptura
```

read / write

Secundari

còpia

Secundari

còpia

replicació

Si cau el primari

```text
Els secundaris trien un nou
primari per votació. Quan
l'antic torna, és secundari.
```

Si un servidor cau o les seves dades es fan malbé, sempre podem recuperar-les des d'un altre membre del conjunt.

L'aplicació es connecta al nou primari de manera transparent.

### Pàgina 5 — Tipus de nodes

```text
Node
Funció
Dades
Primari?
```

Primari Accepta totes les escriptures; només n'hi ha un per conjunt Sí Sí

Secundari Replica l'oplog del primari i n'aplica les operacions Sí Pot ser-ho

Àrbitre Només vota a les eleccions; permet un nombre imparell de vots No Mai

Retardat Còpia amb retard per recuperar-se d'errors (priority: 0) Sí Mai

Ocult Invisible per als clients; útil per a analítiques i còpies Sí Mai

Consistència eventual

Llegir d'un secundari pot retornar dades que encara no reflecteixen el primari.

Àrbitres: a tenir en compte

Afegeix-los només a conjunts parells i no a la mateixa màquina que els altres nodes.

### Pàgina 6 — L'oplog

```text
Primari
escriu a l'oplog
```

```text
oplog (capped)
ts1 insert · ts2 update · ts3 delete …
```

Secundari

Secundari

```text
Demanen les entrades posteriors al
darrer timestamp aplicat
```

Timestamp

Cada entrada en té un: un secundari que ha estat offline sap què li falta per posar-se al dia.

Col·lecció limitada

Mida fixa (oplogSize, en MB): les entrades antigues se sobreescriuen.

Dimensionament

```text
Com a mínim un 5 % del disc. Amb moltes
escriptures, cal augmentar-lo.
```

### Pàgina 7 — Desplegament amb Docker

**Un replica set de tres nodes a la mateixa màquina**

### Pàgina 8 — docker-compose-replicaset.yml

Servei mongo1 (mongo2 i mongo3 són iguals)

```text
services:
mongo1:
container_name: mongo1
image: mongo
volumes:
- ./rs-init.sh:/scripts/rs-init.sh
- ./init.js:/scripts/init.js
networks: [ mongo-network ]
ports: [ "27017:27017" ]
depends_on: [ mongo2, mongo3 ]
entrypoint: [ "/usr/bin/mongod", "--bind_ip_all",
"--replSet", "iabdrs" ]
```

```text
Contenidor
Port a l'amfitrió
```

mongo1

mongo2

mongo3

Clau

- --replSet iabdrs: tots tres al mateix conjunt

- Xarxa bridge compartida: es veuen pel nom

- En producció, cada node en una màquina diferent al

port 27017

Link descàrrega yml files

### Pàgina 9 — Inicialitzar el conjunt

rs-init.sh

#!/bin/bash mongosh <<EOF var config = { _id: "iabdrs", version: 1, members: [ { _id: 1, host: "mongo1:27017", priority: 2 }, { _id: 2, host: "mongo2:27017", priority: 1 }, { _id: 3, host: "mongo3:27017", priority: 1 } ] }; rs.initiate(config, { force: true }); EOF sleep 25 mongosh < /scripts/init.js

init.js

```text
rs.status();
db.createUser({ user: 'admin', pwd: 'admin',
roles: [{ role: 'root', db: 'admin' }] });
```

Prioritat

- El node amb priority més alta tendeix a ser el primari

- priority: 0: mai no serà primari

- La configuració es fa una sola vegada

### Pàgina 10 — Posada en marxa

Aixecar els contenidors docker compose --file docker-compose-replicaset.yml --project-name iabd-mongodb-replica up -d

Inicialitzar el replica set docker exec mongo1 sh /scripts/rs-init.sh

```text
Connectar-s'hi
docker exec -it mongo1 mongosh
```

Prompt: iabdrs [direct: primary] test>

Ordres de rèpliques amb el prefix rs. (rs.help())

### Pàgina 11 — rs.status()

Sortida (resumida)

{ set: 'iabdrs', myState: 1, majorityVoteCount: 2, votingMembersCount: 3, members: [ { name: 'mongo1:27017', health: 1, stateStr: 'PRIMARY', self: true }, { name: 'mongo2:27017', health: 1, stateStr: 'SECONDARY', syncSourceHost: 'mongo1:27017' }, { name: 'mongo3:27017', health: 1, stateStr: 'SECONDARY' } ], ok: 1 }

```text
Camp
Significat
```

```text
stateStr
PRIMARY / SECONDARY
```

```text
health
1 = el node respon
```

```text
syncSourceHost
D'on es replica
```

```text
majorityVoteCount
Vots per guanyar
```

Ordres útils

```text
rs.conf() · rs.add() · rs.addArb()
rs.remove() · rs.stepDown()
rs.printSecondaryReplicationInfo()
```

### Pàgina 12 — Treballant amb les rèpliques

```text
db.hello() al primari
```

```text
hosts: ['mongo1:27017', 'mongo2:27017',
'mongo3:27017'],
setName: 'iabdrs',
isWritablePrimary: true,
primary: 'mongo1:27017'
```

Inserir 1.000 documents al primari

```text
for (i = 0; i < 1000; i++) {
db.pruebas.insertOne({ num: i })
}
```

Des del secundari (mongo2)

```text
docker exec -it mongo2 mongosh
iabdrs [direct: secondary] test>
db.getMongo().setReadPref('secondary')
db.pruebas.countDocuments()   // 1000
```

Escriure al secundari

```text
db.pruebas.insertOne({ num: 1001 })
MongoServerError: not primary
```

### Pàgina 13 — Preferències de lectura

```text
Mode
On es llegeix
```

```text
primary
Sempre al primari (per defecte)
```

```text
primaryPreferred
Al primari; si no hi és, a un secundari
```

```text
secondary
Sempre a un secundari
```

secondaryPreferred A un secundari; si no n'hi ha cap, al primari

nearest Al node amb menys latència, sigui quin sigui

Compte

```text
Fora de primary podem
llegir dades obsoletes.
```

Canviar la preferència

```text
db.getMongo().getReadPref()
db.getMongo().setReadPref('nearest')
```

Cas d'ús de nearest

Clients repartits en diversos centres de dades.

### Pàgina 14 — Consistència a l'escriptura (write concern)

w

```text
Nombre de nodes que han de confirmar (o
"majority").
```

j

Si cal escriure primer al diari (journal).

wtimeout

Temps màxim d'espera per no bloquejar-se indefinidament.

```text
Nivell
Configuració
```

```text
Sense confirmació
w: 0 (fire-and-forget)
```

```text
Amb confirmació
w: 1 (per defecte fins a la 4.4)
```

```text
Amb diari
w: 1, j: true
```

Majoria w: "majority" (per defecte des de la 5.0)

Exemple

```text
db.pruebas.insertOne(
{ num: 1002 },
{ writeConcern:
{ w: "majority", wtimeout: 5000 } })
```

### Pàgina 15 — w: "majority" pas a pas

Aplicació

insertOne()

Primari

1 de 3

```text
Secundari
confirma: 2 de 3
```

Secundari

pendent

① escriu

② replica

③ ACK

Majoria

```text
Amb 3 nodes, n'hi ha
prou amb 2
confirmacions.
```

Com més nodes han de confirmar, més tolerància a fallades, però cada operació necessita més temps i recursos.

### Pàgina 16 — Consistència en la lectura (read concern)

```text
Nivell
Què retorna
```

local La dada més recent del node, encara que no estigui replicada (per defecte)

available Com local, però en clústers particionats pot retornar documents orfes (és el més ràpid)

majority Només dades confirmades per la majoria: no es poden perdre

linearizable Dades de majoria que reflecteixen totes les escriptures anteriors (només al primari)

snapshot Una «foto» coherent de les dades en transaccions multidocument

Per què importa?

El primari confirma una escriptura, la llegim i cau abans de replicar-la: en tornar, aquella escriptura es desfà (rollback). Amb majority, no l'hauríem llegit.

### Pàgina 17 — Tolerància a fallades

**Eleccions, majories i recuperació**

### Pàgina 18 — Elecció d'un nou primari

```text
Primari
no respon
```

> 10 s sense heartbeat

```text
Elecció
els secundaris es comuniquen per
```

heartbeat i voten

Nou primari

mongo2

Durant la votació

- Sol durar pocs segons

- No hi ha primari: no s'accepten escriptures

- Les lectures continuen segons la preferència

Després

- Els clients es reconnecten al nou primari

- L'antic primari, en tornar, passa a secundari

### Pàgina 19 — Procés de votació

Connectivitat

El votant no veu tampoc el primari?

Dades al dia

El candidat té operacions iguals o posteriors (timestamp) a les del votant?

Prioritat

```text
Hi ha algun node amb més prioritat que
hauria de guanyar?
```

Un candidat amb majoria de vots es converteix en primari, tret que algun node ho vete perquè encara veu l'antic primari.

Un node no nomina un altre: es presenta ell mateix i els altres voten.

### Pàgina 20 — La majoria

```text
Nodes amb vot
Majoria
Fallades tolerades
```

Per què senar?

Afegir el 4t node no millora la tolerància. Un àrbitre pot completar un nombre parell.

1. Majoria en un centre de dades

El primari sempre hi és. Si aquest centre cau, l'altre no pot triar primari.

2. Mateixos nodes a cada centre + 1

Un tercer emplaçament desempata. Ideal si tots dos centres són igual de fiables.

### Pàgina 21 — Comprovar la tolerància

Aturar el primari

```text
iabdrs [direct: primary] test>
db.adminCommand({ shutdown: 1 })
```

Degradar-lo i forçar una elecció

iabdrs [direct: primary] test> rs.stepDown() { ok: 1, … } iabdrs [direct: secondary] test>

```text
db.hello() a mongo2
```

iabdrs [direct: primary] test> db.hello() { isWritablePrimary: true, secondary: false, primary: 'mongo2:27017', me: 'mongo2:27017', … }

Recuperació i rollback

Escriptures del primari caigut no replicades van a rollback. Evita-ho amb w: "majority".

### Pàgina 22 — Particionat (sharding)

**Repartir una col·lecció entre diverses màquines**

### Pàgina 23 — Què és el sharding?

Col·lecció

1 TB

Shard A

256 GB

Shard B

256 GB

Shard C

256 GB

Shard D

256 GB

Escalat horitzontal

Més capacitat i més càrrega afegint màquines barates.

Paciència…

Abans de fer sharding cal dominar MongoDB i els replica sets.

### Pàgina 24 — Components d'un sharded cluster

Aplicació

driver

Router

mongos

```text
Config servers
metadades (replica set)
```

```text
Shard 1
replica set
```

```text
Shard 2
replica set
```

Shards

Guarden un subconjunt de les dades. En producció, cada shard és un replica set.

Config servers

```text
Mapegen chunks i shards. Recomanat: 3
(replica set).
```

Routers (mongos)

Encaminen i fusionen els resultats. Sovint n'hi ha diversos.

### Pàgina 25 — Autoavaluació: múltiples mongos

Volem executar múltiples encaminadors mongos per suportar la redundància. Quin element assegurarà la tolerància a errors i canviarà d'un mongos a l'altre dins de l'aplicació?

**a) mongod**

**b) mongos**

**c) Driver**

**d) Els servidors de configuració de sharding**

### Pàgina 26 — La shard key

Chunk 1

Chunk 2

Chunk 3

Chunk 4

```text
MinKey
-75
MaxKey
```

Espai de valors de la shard key x, dividit en rangs no solapats

Alta cardinalitat

Molts valors possibles. Amb 3 valors i 5 shards, no es pot repartir.

Aleatorietat

Una clau creixent (data, id) concentra les insercions en un shard: hotspotting. Solució: clau hash.

Patrons de consulta

```text
Si consultem per la clau, mongos va
directament al shard correcte.
```

### Pàgina 27 — Particionat per rangs o per hash

Per rangs  { login: 1 }

- Documents amb valors propers al mateix chunk

- Consultes per rang eficients

- Risc de hotspotting amb claus monòtones

Per hash  { login: "hashed" }

- Es particiona pel hash del valor

- Insercions ben repartides

- Les consultes per rang es fan en broadcast

Triar la shard key és la decisió més important del sharding: canviar-la després és costós (resharding).

### Pàgina 28 — Particionat amb Docker

**Un router, un servidor de configuració i dos shards replicats**

### Pàgina 29 — Arquitectura del laboratori

router1 · mongos

localhost:27117

configsvr1 · --configsvr

rs-config-server · 27118

iabdshard1 (replica set, --shardsvr)

mongo-shard1a

mongo-shard1b

iabdshard2 (replica set, --shardsvr)

mongo-shard2a

mongo-shard2b

Llancem-ho: docker compose --file docker-compose-replicaset-sharded.yml --project-name iabd-mongodb-replica-sharded up -d

### Pàgina 30 — docker-compose-replicaset-sharded.yml

router1

entrypoint: [ "/usr/bin/mongos", "--port", "27017", "--configdb", "rs-config-server/configsvr1:27017", "--bind_ip_all" ]

configsvr1

entrypoint: [ "/usr/bin/mongod", "--port", "27017", "--configsvr", "--replSet", "rs-config-server", "--bind_ip_all" ]

mongo-shard1a (i 1b)

```text
entrypoint: [ "/usr/bin/mongod",
"--port", "27017", "--shardsvr",
"--bind_ip_all",
"--replSet", "iabdshard1" ]
```

mongo-shard2a (i 2b)

… "--shardsvr", "--replSet", "iabdshard2"

### Pàgina 31 — Inicialització del clúster

Config server rs.initiate({ _id: "rs-config-server", configsvr: true, members: [{ _id: 0, host: "configsvr1:27017" }] }) $ docker exec configsvr1 sh -c "mongosh < /scripts/configserver-init.js"

Replica sets de dades rs.initiate({ _id: "iabdshard1", members: [ { _id: 0, host: "mongo-shard1a:27017" }, { _id: 1, host: "mongo-shard1b:27017" } ] }) $ ídem per a iabdshard2 (shard2-init.js)

Router sh.addShard("iabdshard1/mongo-shard1a:27017,mongo-shard1b:27017") sh.addShard("iabdshard2/mongo-shard2a:27017,mongo-shard2b:27017") $ docker exec router1 sh -c "mongosh < /scripts/router-init.js"

### Pàgina 32 — Connexió al router

Des del contenidor

```text
docker exec -it router1 mongosh
[direct: mongos] test>
```

Des de l'amfitrió

```text
mongosh 127.0.0.1:27117
[direct: mongos] test>
```

Prefix sh.

Ordres de sharding (sh.help()), només des del router.

```text
sh.status() (resumit)
```

```text
shards
[
{ _id: 'iabdshard1',
host: 'iabdshard1/mongo-shard1a:27017,
mongo-shard1b:27017',
state: 1 },
{ _id: 'iabdshard2',
host: 'iabdshard2/mongo-shard2a:27017,
mongo-shard2b:27017',
state: 1 }
]
```

### Pàgina 33 — Habilitant el sharding

**De col·lecció en un shard a dades repartides**

### Pàgina 34 — Dades d'exemple i enableSharding

10.000 usuaris

use iabd for (var i = 0; i < 10000; i++) { db.usuarios.insertOne({ login: "usuario" + i, nombre: "nombre" + i * 2, fcreacion: new Date() }) }

Habilitar la base de dades

```text
sh.enableSharding("iabd")
sh.status()
// database: { _id: 'iabd', primary: 'iabdshard1' }
```

Mongos és transparent

Treballar amb mongos és igual que amb un mongod: el router amaga el repartiment.

Shard primari

Cada base de dades en té un: hi viuen les col·leccions no particionades.

### Pàgina 35 — Tres estratègies de particionat

Clonar la col·lecció

```text
db.usuarios.aggregate([{ $out: "usuariosunique" }])
db.usuarios.aggregate([{ $out: "usuarioshash" }])
```

Índex sobre la shard key

```text
db.usuariosunique.createIndex({ login: 1 },
{ unique: true })
```

```text
Col·lecció
Índex
Shard key
Ordre
```

usuarios { login: 1 } per rangs sh.shardCollection("iabd.usuarios", { login: 1 }, false)

usuariosunique { login: 1 } únic rangs + únic sh.shardCollection("iabd.usuariosunique", { login: 1 }, true)

usuarioshash { login: "hashed" } per hash sh.shardCollection("iabd.usuarioshash", { login: "hashed" }, false)

Paràmetres: nom bd.col·lecció, shard key (1 o "hashed") i booleà unique (requereix índex únic).

### Pàgina 36 — Chunks i estat inicial

```text
sh.status() (iabd.usuarios)
```

'iabd.usuarios': { shardKey: { login: 1 }, unique: false, balancing: true, chunkMetadata: [ { shard: 'iabdshard2', nChunks: 1 } ], chunks: [ { min: { login: MinKey() }, max: { login: MaxKey() }, 'on shard': 'iabdshard2' } ] }

Com es llegeix?

- shardKey i si és única

- nChunks: trossos per shard

- MinKey / MaxKey: menys i més infinit, els topalls de

la col·lecció

El chunk és la unitat que MongoDB mou entre shards. Amb col·leccions petites no se'n creen més: per defecte un chunk pot arribar a 128 MB.

### Pàgina 37 — getShardDistribution(): abans i després

Abans: 10.000 documents

iabdshard2 · 100 % · 10.000 docs · 1 chunk

Després: 20.000 documents

```text
iabdshard1
50 % · 10.000
```

```text
iabdshard2
50 % · 10.000
```

```text
db.usuarios.getShardDistribution()
```

Shard iabdshard1 at iabdshard1/… { data: '866KiB', docs: 10000, chunks: 1 } Shard iabdshard2 at iabdshard2/… { data: '855KiB', docs: 10000, chunks: 1 } Totals { data: '1.68MiB', docs: 20000, chunks: 2 }

Mentre balanceja…

Si consultem just després de forçar el repartiment, podem veure més documents dels reals (p. ex. 30.000): el balanceig encara no ha acabat.

### Pàgina 38 — Forçar el split i moure chunks

Dividir per la mediana

```text
sh.splitFind("iabd.usuarios", { login: "usuario10000" })
sh.splitFind("iabd.usuarioshash", { login: "usuario10000" })
```

Dividir per un valor concret

```text
sh.splitAt("iabd.usuarios", { login: "usuario10000" })
```

Moure un chunk manualment

```text
db.adminCommand({ moveChunk: "iabd.usuarios",
find: { login: "usuario5000" }, to: "iabdshard1" })
```

Resultat a sh.status()

```text
chunks: [
{ min: MinKey, max: 'usuario10000',
'on shard': 'iabdshard1' },
{ min: 'usuario10000', max: MaxKey,
'on shard': 'iabdshard2' } ]
```

Balancejador

```text
sh.getBalancerState()
```

```text
sh.startBalancer()
```

MongoDB decideix quan moure les dades.

### Pàgina 39 — Punts clau

Replica set

Un primari, diversos secundaris i l'oplog per replicar

Lectura i escriptura

```text
readPreference, write concern i read
concern
```

Fallades

```text
Elecció per majoria de vots; stepDown
per provar-ho
```

Sharded cluster

mongos, config servers i shards replicats

Shard key

```text
Cardinalitat, aleatorietat i patrons de
consulta
```

Chunks

```text
Rangs o hash; split, moveChunk i
balancejador
```

### Pàgina 40 — Referències

- Replicació a MongoDB (documentació oficial)

https://www.mongodb.com/docs/manual/replication/

- Read Preference

https://www.mongodb.com/docs/manual/core/read-preference/

- Write Concern

https://www.mongodb.com/docs/manual/reference/write-concern/

- Read Concern

https://www.mongodb.com/docs/manual/reference/read-concern/

- Particionat (sharding) a MongoDB

https://www.mongodb.com/docs/manual/sharding/

- Shard keys

https://www.mongodb.com/docs/manual/core/sharding-shard-key/

- mongos

https://www.mongodb.com/docs/manual/reference/program/mongos/

P

S

S

mongos

replica set + shards

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
