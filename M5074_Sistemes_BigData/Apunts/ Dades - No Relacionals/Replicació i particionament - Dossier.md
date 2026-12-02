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

### Pàgina 2

**Índex**

Replicació..............................................................................................................................................4

Conjunt de rèpliques....................................................................................................................... 4 Elements d'un conjunt de rèpliques................................................................................................ 4

OPLOG......................................................................................................................................5 Creant un conjunt de rèpliques....................................................................................................... 6

Replicació i particionat a MongoAtlas....................................................................................... 6 Desplegament........................................................................................................................... 7 Treballant amb les rèpliques................................................................................................... 12 Preferències de lectura........................................................................................................... 14 Consistència a l'escriptura.......................................................................................................15 Consistència en la lectura....................................................................................................... 17 Tolerància a fallades......................................................................................................................18

Procés de votació....................................................................................................................18 Comprovar la tolerància.......................................................................................................... 19 Recuperació del sistema......................................................................................................... 20 Particionat........................................................................................................................................... 21

Sharded Cluster............................................................................................................................ 22

Autoavaluació..........................................................................................................................23 Shard key................................................................................................................................ 23 Particionat amb Docker........................................................................................................... 25 Configurar el router................................................................................................................. 28 Connexió al router................................................................................................................... 28 Habilitant el Sharding.................................................................................................................... 30

Treballant amb particions........................................................................................................ 34 Balancejant les dades............................................................................................................. 39 Referències.........................................................................................................................................40

### Pàgina 3

**Replicació**

Un aspecte molt important de MongoDB és que suporta la replicació de les dades de forma nativa mitjançant l’ús de conjunts de rèpliques. Conjunt de rèpliques

A MongoDB es repliquen les dades mitjançant un conjunt de rèpliques ( Replica Set ), el qual és un grup de servidors (nodes mongod) on un d'ells exerceix la funció de primari i, per tant, rep les peticions dels clients, i la resta de servidors fan de secundaris, mantenint còpies de les  dades del primari.

Conjunt de Rèpliques a MongoDB

Si el node primari cau, els secundaris trien un nou primari entre ells mateixos, en un procés que es coneix com a votació. L'aplicació es connectarà al nou primari de manera transparent. Quan l'antic node primari torni en si, serà un nou node secundari.

En utilitzar replicació, si un servidor cau, sempre podrem obtenir les dades a partir d'altres servidors del conjunt. Si les dades d'un servidor es fan malbé o són inaccessibles, podem crear una nova còpia des d'un dels membres del conjunt.

### Pàgina 4

**Elements d'un conjunt de rèpliques**

Els tipus de nodes que podem trobar en un conjunt de rèpliques són:

- Regular : És el tipus de node més comú.

- Primari : Accepta totes les operacions d'escriptura dels clients. Cada conjunt  de

rèpliques només tindrà un primari, i com que només un membre accepta operacions d'escriptura, ofereix consistència estricta per a totes les lectures realitzades des d'ell.

- Secundari : Els secundaris repliquen l'oplog primari i apliquen les operacions als

seus conjunts de dades. Així, els nodes secundaris són un mirall del primari. Sí el

primari deixa d'estar disponible, el conjunt de rèpliques triarà un secundari perquè sigui el nou primari mitjançant un procés de votació.

Per defecte, els clients fan les lectures des del node primari. No obstant això, els clients poden indicar que volen fer lectures des dels nodes secundaris.

Consistència eventual

És possible que en fer lectures d'un node secundari la informació que s'obtingui no reflecteixi l'estat del node primari.

- Àrbitre : s'empra només per votar. No conté còpia de les dades i no es pot  convertir

en primari. Els conjunts de rèpliques poden tenir àrbitres per afegir  vots a les eleccions d'un nou primari. Sempre tenen un vot, i permeten que els  conjunts de rèpliques tinguin un nombre imparell de nodes, sense la necessitat  de tenir un membre que repliqui les dades. A més, no requereixen maquinari  dedicat.

A tenir en compte

- No executar un àrbitre en sistemes que també executen els membres

primaris i secundaris del conjunt de rèpliques.
- Només afegir un àrbitre a un conjunt amb un nombre parell de membres, ja

que sí s'afegeix un àrbitre a un conjunt amb un nombre imparell de membres, el conjunt pot patir un empat.

- Retardat (delayed): node que s’utilitza per a la recuperació del sistema davant  d'una

fallada. Per això, cal assignar la propietat priority:0. Aquest node mai no  serà un node primari.

- Ocult : utilitzat per a analítiques del sistema.

### Pàgina 5

**OPLOG**

Per suportar la replicació, el node principal emmagatzema tots els canvis al vostre oplog .

De manera simplificada, l'oplog és un diari de tots els canvis que la instància principal  realitza a les bases de dades amb el propòsit de replicar aquests canvis en un node  secundari per assegurar que les dues bases de dades siguin idèntiques.

El servidor principal manté l'oplog, i el secundari consulta el principal per noves entrades per aplicar a les pròpies còpies de les bases de dades replicades. Aquest procés es fa de manera asíncrona, de manera que tots els membres del conjunt de rèpliques contenen una còpia de l'oplog.

L'oplog crea un timestamp per a cada entrada. Això permet que un secundari controli la quantitat d'informació que s'ha modificat des d'una lectura anterior, i quines entrades cal transferir per posar-se al dia. Si parem un secundari i el reiniciem més endavant, utilitzareu l'oplog per obtenir tots els canvis que heu perdut mentre estava offline .

L'oplog s'emmagatzema en una col·lecció limitada (capped) i ordenada d'una mida determinada. L'opció oplogSize defineix en MB la mida del fitxer. Per a un sistema de 64 bits  amb comportaments de lectura/escriptura normals, oplogSize hauria de ser com a mínim un  5% de l'espai de disc disponible. Si el sistema té més escriptures que lectures, pot ser que  necessitem incrementar aquesta mida per assegurar que qualsevol node secundari pugui  estar offline una quantitat de temps raonable sense perdre informació.

**Creant un conjunt de rèpliques**

**Replicació i particionat a MongoAtlas**

El clúster gratuït de MongoAtlas ja ofereix replicació de les dades, però no ens permet administrar-lo, ja que és un clúster compartit.

Per poder provar tant la replicació com el particionat, necessitem tenir control sobre els servidors. Per això, en aquesta sessió utilitzarem Docker per muntar la infraestructura.

Per això, partirem de l'arxiu de docker-compose-replicaset.yml  (el podeu trobar dins del fitxer zip) on creem tres  contenidors (essent mongo1 el node principal i mongo2 els mongo3 secundaris) dins d'una mateixa xarxa i que pertanyen al conjunt de rèpliques iabdrs:

```text
docker-compose-replicaset.yml
services:
mongo1:
```

### Pàgina 6

```text
container_name: mongo1
image: mongo
volumes:
- ./rs-init.sh:/scripts/rs-init.sh
- ./init.js:/scripts/init.js
networks:
- mongo-network
ports:
- 27017:27017
depends_on:
- mongo2
- mongo3
links:
- mongo2
- mongo3
entrypoint: [ "/usr/bin/mongod", "--bind_ip_all", "--replSet", "iabdrs" ]
```

```text
mongo2:
container_name: mongo2
image: mongo
networks:
- mongo-network
ports:
- 27018:27017
entrypoint: [ "/usr/bin/mongod", "--bind_ip_all", "--replSet", "iabdrs" ]
```

```text
mongo3:
container_name: mongo3
image: mongo
networks:
- mongo-network
ports:
- 27019:27017
entrypoint: [ "/usr/bin/mongod", "--bind_ip_all", "--replSet", "iabdrs" ]
```

```text
networks:
mongo-network:
driver: bridge
```

**Desplegament**

Normalment, cada instància mongod es col·loca en un servidor físic i tots al port estàndard (27017).

En el nostre cas, crearem un conjunt de tres rèpliques, i en comptes de fer-ho en tres màquines diferents, com que els tres contenidors resideixen a la mateixa màquina, ho farem en tres ports diferents (del 27017 al 27019)

El node principal necessita un script per inicialitzar-se, el qual carreguem en el volum com  a rs-init.sh. En aquest fitxer definim un document amb la configuració del clúster, on l' _id ha de ser igual a l'usat en crear la rèplica, i l'array de members conté les rèpliques creades on els ports han de coincidir. Aquest document es passarà com a paràmetre a  l'operació rs.initiate:

### Pàgina 7

rs-init.sh

```text
#!/bin/bash
```

```text
DELAY=25
```

```text
mongosh <<EOF
var config = {
"_id": "iabdrs",
"version": 1,
"members": [
{
"_id": 1,
"host": "mongo1:27017",
"priority": 2
},
{
"_id": 2,
"host": "mongo2:27017",
"priority": 1
},
{
"_id": 3,
"host": "mongo3:27017",
"priority": 1
}
]
};
```

```text
rs.initiate(config, { force: true });
EOF
```

```text
echo "****** Esperant ${DELAY} segons a que s’apliqui la configuració
```

```text
del conjunt de rèpliques ******" sleep $DELAY
```

```text
mongosh < /scripts/init.js
```

Finalment, mitjançant el fitxer init.js comprovem l'estat de la rèplica i creem l'usuari administrador:

init.js

```text
rs.status();
db.createUser({user: 'admin', pwd: 'admin', roles: [ { role: 'root', db: 'admin' } ]});
```

Així doncs, un cop tenim els tres fitxers a la mateixa carpeta, ja podem llançar Docker

Compose per crear els contenidors:

```text
docker compose --file docker-compose-replicaset.yml --project-name iabd-mongodb-replica up -d
```

### Pàgina 8

Ja només ens queda executar l'script d'inicialització sobre el node principal:

```text
docker exec mongo1 sh /scripts/rs-init.sh
```

```text
En executar-se l'script, s'inicialitza el conjunt de rèpliques i s'obté el seu estat  (mitjançant
rs.status()) el qual es mostra per consola i podem observar com ha creat els tres  nodes,
diferenciant el node principal dels secundaris:
iabdrs [direct: primary] test> {
set: 'iabdrs',
```

```text
date: ISODate("2025-10-26T09:54:42.137Z"),
myState: 1,
term: Long("1"),
syncSourceHost: '',
syncSourceId: -1,
heartbeatIntervalMillis: Long("2000"),
majorityVoteCount: 2,
writeMajorityCount: 2,
votingMembersCount: 3,
```

```text
writableVotingMembersCount: 3,
optimes: {
lastCommittedOpTime: { ts: Timestamp({ t: 1666778080, i: 1 }), t: Long("1") },
lastCommittedWallTime: ISODate("2025-10-26T09:54:40.457Z"),
readConcernMajorityOpTime: { ts: Timestamp({ t: 1666778080, i: 1 }), t: Long("1") },
appliedOpTime: { ts: Timestamp({ t: 1666778080, i: 1 }), t: Long("1") },
durableOpTime: { ts: Timestamp({ t: 1666778080, i: 1 }), t: Long("1") },
lastAppliedWallTime: ISODate("2025-10-26T09:54:40.457Z"),
lastDurableWallTime: ISODate("2025-10-26T09:54:40.457Z")
},
lastStableRecoveryTimestamp: Timestamp({ t: 1666778030, i: 1 }),
electionCandidateMetrics: {
lastElectionReason: 'electionTimeout',
lastElectionDate: ISODate("2025-10-26T09:53:10.197Z"),
electionTerm: Long("1"),
lastCommittedOpTimeAtElection: { ts: Timestamp({ t: 1666777979, i: 1 }), t: Long("-1") },
lastSeenOpTimeAtElection: { ts: Timestamp({ t: 1666777979, i: 1 }), t: Long("-1") },
numVotesNeeded: 2,
priorityAtElection: 2,
electionTimeoutMillis: Long("10000"),
numCatchUpOps: Long("0"),
newTermStartDate: ISODate("2025-10-26T09:53:10.363Z"),
wMajorityWriteAvailabilityDate: ISODate("2025-10-26T09:53:11.139Z")
},
members: [
{
_id: 1,
name: 'mongo1:27017',
```

```text
health: 1,
state: 1,
```

### Pàgina 9

```text
stateStr: 'PRIMARY',
```

```text
uptime: 129,
optime: { ts: Timestamp({ t: 1666778080, i: 1 }), t: Long("1") },
optimeDate: ISODate("2025-10-26T09:54:40.000Z"),
lastAppliedWallTime: ISODate("2025-10-26T09:54:40.457Z"),
lastDurableWallTime: ISODate("2025-10-26T09:54:40.457Z"),
syncSourceHost: '',
syncSourceId: -1,
infoMessage: 'Could not find member to sync from',
electionTime: Timestamp({ t: 1666777990, i: 1 }),
electionDate: ISODate("2025-10-26T09:53:10.000Z"),
configVersion: 1,
configTerm: 1,
self: true,
lastHeartbeatMessage: ''
},
{
_id: 2,
name: 'mongo2:27017',
```

```text
health: 1,
state: 2,
stateStr: 'SECONDARY',
```

```text
uptime: 102,
optime: { ts: Timestamp({ t: 1666778070, i: 1 }), t: Long("1") },
optimeDurable: { ts: Timestamp({ t: 1666778070, i: 1 }), t: Long("1") },
optimeDate: ISODate("2025-10-26T09:54:30.000Z"),
optimeDurableDate: ISODate("2025-10-26T09:54:30.000Z"),
lastAppliedWallTime: ISODate("2025-10-26T09:54:40.457Z"),
lastDurableWallTime: ISODate("2025-10-26T09:54:40.457Z"),
lastHeartbeat: ISODate("2025-10-26T09:54:40.322Z"),
lastHeartbeatRecv: ISODate("2025-10-26T09:54:41.327Z"),
pingMs: Long("0"),
lastHeartbeatMessage: '',
syncSourceHost: 'mongo1:27017',
syncSourceId: 1,
infoMessage: '',
configVersion: 1,
configTerm: 1
},
{
_id: 3,
name: 'mongo3:27017',
```

```text
health: 1,
state: 2,
stateStr: 'SECONDARY',
```

```text
uptime: 102,
optime: { ts: Timestamp({ t: 1666778070, i: 1 }), t: Long("1") },
optimeDurable: { ts: Timestamp({ t: 1666778070, i: 1 }), t: Long("1") },
optimeDate: ISODate("2025-10-26T09:54:30.000Z"),
optimeDurableDate: ISODate("2025-10-26T09:54:30.000Z"),
lastAppliedWallTime: ISODate("2025-10-26T09:54:40.457Z"),
```

### Pàgina 10

```text
lastDurableWallTime: ISODate("2025-10-26T09:54:40.457Z"),
lastHeartbeat: ISODate("2025-10-26T09:54:40.322Z"),
lastHeartbeatRecv: ISODate("2025-10-26T09:54:41.326Z"),
pingMs: Long("0"),
lastHeartbeatMessage: '',
syncSourceHost: 'mongo1:27017',
syncSourceId: 1,
infoMessage: '',
configVersion: 1,
configTerm: 1
}
],
ok: 1,
'$clusterTime': {
clusterTime: Timestamp({ t: 1666778080, i: 1 }),
signature: {
hash: Binary(Buffer.from("0000000000000000000000000000000000000000", "hex"), 0),
keyId: Long("0")
}
},
operationTime: Timestamp({ t: 1666778080, i: 1 })
}
```

Quan ja hem arrencant tot, podem connectar-nos al nostre conjunt de rèplica mitjançant mongosh (si no li passem cap paràmetre, es connecta automàticament a localhost i al port 27017).

```text
docker exec -it mongo1 mongosh
```

Dins l'intèrpret d'ordres, les ordres que treballen amb rèpliques comencen pel prefix rs. Per exemple, mitjançant rs.help() obtindrem l'ajuda dels mètodes disponibles:

iabdrs [direct: primary] test> rs.help()

### Pàgina 11

Replica Set Class:

initiate Initiates the replica set. config Returns a document that contains the current replica set configuration. conf Calls replSetConfig reconfig Reconfigures an existing replica set, overwriting the existing replica set configuration.  reconfigForPSASet Reconfigures an existing replica set, overwriting the existing replica set configuration, if the  reconfiguration is a transition from a Primary-Arbiter to a Primary-Secondary-Arbiter set. status Calls replSetGetStatus isMaster Calls isMaster hello Calls hello printSecondaryReplicationInfo Calls db.printSecondaryReplicationInfo printSlaveReplicationInfo DEPRECATED. Use rs.printSecondaryReplicationInfo printReplicationInfo Calls db.printReplicationInfo add Adds replica set member to replica set. addArb Calls rs.add with arbiterOnly=true remove Removes a replica set member. freeze Prevents the current member from seeking election as primary for a period of time. Uses the  replSetFreeze

command stepDown Causes the current primary to become a secondary which forces an election. If no stepDownSecs is  provided, uses

60 seconds. Uses the replSetStepDown command syncFrom Sets the member that this replica set member will sync from, overriding the default sync target  selection logic. secondaryOk This method is deprecated. Use db.getMongo().setReadPref() instead  For more

information on usage: https://docs.mongodb.com/manual/reference/method/js-replication/

La propera vegada que llancem les rèpliques ja no les haurem de configurar. Així doncs, el procés d'enllaçar i iniciar les rèpliques només es fa una vegada.

**Treballant amb les rèpliques**

Quan hem vist que les tres rèpliques estan funcionant, comprovarem com podem treballar amb elles. Ja hem comprovat com en connectar-nos al clúster, ens apareix com a símbol de l' intèrpret d'ordres el nom del conjunt de la rèplica seguit de dos punts i primary si ens hem connectat  al node principal, o secondary en cas contrari.

iabdrs [direct: primary] test>

Per saber si ens hem connectat al node correcte, mitjançant db.hello() obtindrem el tipus  del node (propietat isWritablePrimary) i informació sobre la resta de nodes (abans  s'utilitzava el mètode isMasterel qual s'ha marcat com a deprecated):

```text
iabdrs [direct: primary] test> db.hello()
{
topologyVersion: {
```

### Pàgina 12

```text
processId: ObjectId("635a9dbbc752fabab79400d6"),
counter: Long("6")
},
hosts: [ 'mongo1:27017', 'mongo2:27017', 'mongo3:27017' ],
```

```text
setName: 'iabdrs',
```

```text
setVersion: 1,
isWritablePrimary: true,
```

```text
secondary: false,
primary: 'mongo1:27017',
me: 'mongo1:27017',
electionId: ObjectId("7fffffff0000000000000001"),
lastWrite: {
opTime: { ts: Timestamp({ t: 1666883479, i: 1 }), t: Long("1") },
lastWriteDate: ISODate("2022-10-27T15:11:19.000Z"),
majorityOpTime: { ts: Timestamp({ t: 1666883479, i: 1 }), t: Long("1") },
majorityWriteDate: ISODate("2022-10-27T15:11:19.000Z")
},
maxBsonObjectSize: 16777216,
maxMessageSizeBytes: 48000000,
maxWriteBatchSize: 100000,
localTime: ISODate("2022-10-27T15:11:20.366Z"),
logicalSessionTimeoutMinutes: 30,
connectionId: 48,
minWireVersion: 0,
maxWireVersion: 17,
readOnly: false,
ok: 1,
'$clusterTime': {
clusterTime: Timestamp({ t: 1666883479, i: 1 }),
signature: {
hash: Binary(Buffer.from("0000000000000000000000000000000000000000", "hex"), 0),
keyId: Long("0")
}
},
operationTime: Timestamp({ t: 1666883479, i: 1 })
}
```

Ara que sabem que estem al node principal, afegirem dades.

Per això, inserirem 1.000 documents a la col·lecció proves:

```text
for (i=0; i<1000; i++) {
db.pruebas.insertOne({num: i})
}
```

Aquests 1.000 documents s'han inserit al node principal, i s'han replicat als secundaris. Per comprovar la replicació, obrim un nou terminal i ens connectem a un node secundari (per exemple, a mongo2):

### Pàgina 13

```text
$ docker exec -it mongo2 mongosh
iabdrs [direct: secondary] test>
```

Si des del node secundari intentem consultar el total de documents de la col·lecció ens retornarà el resultat, però això serà perquè ens hem connectat directament al node. Si ens connectessim al dataset mitjançant la comanda només ens permetria llegir del node principal mongosh "mongodb://mongo1:27017,mongo2:27017,mongo3:27017/?replicaSet=miReplicaSet"

iabdrs [direct: secondary] test> db.pruebas.countDocuments() 1000

Per veure la configuració podem executar db.getMongo().GetReadPref() i veurem que està només configurat el primary com a preferència de lectura.

Per permetre lectures en els nodes secundaris, utilitzarem la comanda db.getMongo().setReadPref('secondary') en cada node secundari que volem que respongui a consultes. Amb això  admetem la possibilitat  d'obtenir dades obsoletes.

iabdrs [direct: secondary] test> db.getMongo().getReadPref() iabdrs [direct: secondary] test> db.getMongo().setReadPref('secondary') iabdrs [direct: secondary] test> db.pruebas.countDocuments() 1000

Però que puguem llegir no vol dir que puguem escriure. Si intentem escriure en un node secundari obtindrem un error:

iabdrs [direct: secondary] test> db.pruebas.insertOne({num : 1001}) MongoServerError: not primary

**Preferències de lectura**

A l'exemple anterior hem vist com hem canviat les preferències de lectura per permetre fer-ho des dels nodes secundaris. Així doncs, les preferències de lectura defineixen la manera  com MongoDB encamina les lectures realitzades als membres del conjunt de rèpliques.

### Pàgina 14

Preferències de lectura Per defecte, les aplicacions dirigeixen les operacions de consulta al membre principal (amb  el mode de lectura primary, el qual és el mode per defecte). Però els clients poden indicar  altres preferències:

- primaryPreferred: si està disponible, les lectures es realitzen al node primari,  però

si no estigués en peus, habilita les lectures dels secundaris.

- secondary: totes les operacions de lectura es fan en nodes secundaris.

- secondaryPreferred: primer prova amb els secundaris, i si no n'hi ha cap

disponible, la lectura la realitza del primari.

- nearest: les lectures es realitzen del node més proper d'acord amb la latència,

independentment que el node sigui primari o secundari.

Per indicar la preferència de lectura, ja hem vist que ho farem amb la  funció Mongo.setReadPref():

iabdrs [direct: secondary] test> db.getMongo().setReadPref('nearest')

**Consistència a l'escriptura**

Per defecte, tant les lectures com les escriptures es realitzen de manera predeterminada al node principal.

Les aplicacions poden decidir que les escriptures vagin al node primari però les lectures al secundari. Això pot provocar que hi hagi lectures caducades, amb dades obsoletes. Aquest fet, que en sistemes relacionals és inadmissible, en sistemes NoSQL ofereix com a benefici que puguem escalar el sistema.

### Pàgina 15

La replicació és un procés asíncron. En el període de temps en què succeeix el sistema de votació, no es completa cap escriptura.

MongoDB garanteix la consistència a l'escriptura (Write Concern), oferint un mecanisme  que garanteix que una escriptura ha estat reeixida. Depenent del nivell de configuració de la consistència, les insercions, modificacions i esborrats poden trigar més o menys. Si reduïm el nivell de consistència, el rendiment serà millor, a costa de poder obtenir dades obsoletes o perdre dades que no s'han acabat de serialitzar al disc. Amb un nivell de consistència més alt, els clients esperen després d'enviar una operació d'escriptura que MongoDB us confirmi l'operació.

Els valors que podem configurar es realitzen mitjançant les opcions següents:

- w: indica el nombre de servidors que s'han de replicar perquè la inserció torni  un

ACK.
- j: indica si les escriptures s'han de traslladar a un diari de bitàcora ( journal )
- wtimeout: indica el límit de temps a esperar com a màxim, per prevenir que una

escriptura es bloquegi indefinidament.

Nivells de consistència d'escriptura

Amb aquestes opcions, podem configurar diferents nivells de consistència són:

- Sense confirmació: w:0, també conegut com a fire-and-forget, ja que no  s'espera

cap tipus de confirmació.

- Amb confirmació: w:1, el qual és el mode per defecte, i només espera  confirmació

del node principal.

- Amb diari: w:1, j:true. Cada inserció primer s'escriu al diari i posteriorment al

directori de dades.

- Amb confirmació de la majoria: w: "majority", és a dir, confirmen la meitat + 1  dels

nodes de la rèplica. Fins que no heu confirmat tots els nodes secundaris necessaris, el principal no envia l'ACK a l'aplicació client.

### Pàgina 16

Consistència a l'escriptura amb confirmació de la majoria

Aquestes opcions s'indiquen com a paràmetre final a les operacions d'inserció i modificació de dades. Per exemple:

```text
db.pruebas.insertOne(
{num : 1002},
{writeConcern: {w: "majority", wtimeout: 5000}}
)
```

En resum, com més quantitat de nodes, més gran és la tolerància a fallades però cada operació necessita més temps i recursos per realitzar la persistència de les dades.

**Consistència en la lectura**

De la mateixa manera que podem decidir quants nodes s'han de propagar les escriptures, podem indicar quants nodes hem de llegir per donar una dada com a vàlida. Per  això, MongoDB dona suport a diferents nivells de consistència en la lectura (Read Concern):

- local: retorna la dada més recent al clúster. Qualsevol dada que hagi estat  escrita

en el node primari pot ser elegit per tornar-se. No obstant això, no es  garanteix que
aquesta dada estigui replicada als membres del conjunt en cas de  fallada. Aquest és
el nivell per defecte a les operacions de lectura contra el node  primari.
- available: equivalent de local quan les operacions de lectura s'efectuen contra  un

node secundari.
- majority: només retorna dades que hagin estat confirmades en una majoria de

### Pàgina 17

nodes dins del conjunt.
- linearizable: retorna dades que hagin estat confirmades per una majoria de  nodes,

però permet al desenvolupador establir la seva pròpia funcionalitat.
- snapshot: només disponible per a transaccions multidocument, realitza una  "foto"

de les dades a l'inici de la transacció.

Imaginem un escenari on rebem la confirmació d'escriptura des del node  primari. Immediatament fem una operació de lectura, el node torna la dada, però aquest  node falla abans de replicar l'operació d'escriptura als nodes secundaris. Sobre aquesta  operació s'efectuarà un procés de rollback en el moment que el node primari torni a estar  disponible, per la qual cosa aquesta dada realment no existirà al conjunt replicat. És a dir,  l'aplicació actualment té una dada que no existeix al conjunt de rèpliques.

Mitjançant la consistència en la lectura, podem obtenir unes mínimes garanties que la dada que estem llegint és correcta i durable. Quan s'utilitza, només tornarà dades la gravació de  les quals hagi estat confirmada pel nombre de nodes especificats en les seves opcions. Es  pot triar entre tornar la dada més recent que existeixi al clúster, o la dada rebuda per una  majoria de membres al clúster.

El fet que un document no es consideri correcte, no vol dir necessàriament que s'hagi  perdut, sinó que en el moment de la lectura no ha complert les condicions necessàries de  durabilitat per ser retornat. Pot ser que la lectura s'estigui produint abans que la dada hagi  estat propagada al nombre mínim de nodes necessari, i per això no se n'obtingui, però en  lectures successives sí que pugui aparèixer.

**Tolerància a fallades**

Quan un node primari no es comunica amb altres membres del conjunt durant més de 10 segons, el conjunt de rèpliques intentarà, entre els secundaris, que un altre membre es converteixi en el nou primari.

Per això es realitza un procés de votació, de manera que el node que obtingui el nombre  més gran de vots s'erigirà en primari. Aquest procés de votació es realitza força ràpid  (menys de 3 segons), durant el qual no existeix cap node primari i, per tant, la rèplica no  accepta escriptures i tots els membres es converteixen en nodes de només lectura.

### Pàgina 18

Elecció d'un nou primari

**Procés de votació**

Quan un node secundari no pot contactar amb el seu node primari, contactarà amb la resta  de membres i us indicarà que vol ser elegit com a primari. És a dir, cada node que no trobi  un primari es nominarà com a possible primari, de manera que un node no nomina un altre  a ser primari, únicament vota sobre una nominació ja existent.

Abans de donar el vot, la resta de nodes comprovaran:

- si ells tenen connectivitat amb el primari
- si el node que sol·licita ser primari tenen una rèplica actualitzada de les  dades.

Totes les operacions replicades estan ordenades  pel timestamp ascendentment, de
manera que els candidats han de tenir  operacions posteriors o iguals a qualsevol
membre amb qui tinguin connectivitat.
- si hi ha algun node amb una prioritat més gran que hauria de ser elegit.

Si algun membre que vol ser primari rep una majoria de "sís" es convertirà en el nou  primari, sempre que no hi hagi un servidor que vegi la votació. Si un membre la veta és  perquè coneix alguna raó per la qual el node que vol ser primari no ho hauria de ser, és a  dir, ha aconseguit contactar amb l'antic primari.

Un cop un candidat rep una majoria de "sís", el seu estat passarà a ser primari.

Configuració recomanada

### Pàgina 19

Quantitat d'elements

A la votació, es necessita una majoria de nodes per triar un primari, ja que una escriptura es considera segura quan ha arribat a la majoria dels nodes. Aquesta majoria es defineix com a més de la meitat de tots els nodes del conjunt. Cal destacar que la majoria no es basa en els elements que quedin drets o  estiguin  disponibles, sinó en el conjunt definit a la configuració del conjunt.

Es recomanen dues configuracions:

1. Mitjançant una majoria del conjunt en un centre de dades. Aquest plantejament

és bo si tenim un data center on volem que sempre s'allotgi el node primari de  la rèplica. Sempre que el centre de dades funcioni normalment, hi haurà un  node primari. Tot i això, si el centre primari perd la connectivitat, el centre de  dades secundari no podrà triar un nou primari.

2. Mitjançant el mateix nombre de servidors a cada centre de dades, més un

servidor que trenca la igualtat en una tercera localització. Aquest disseny és convenient quan tots dos centres de dades tenen el mateix grau de confiabilitat  i robustesa.

**Comprovar la tolerància**

Per comprovar la tolerància a fallades, des del node primari l'aturarem:

Si ens hem connectat des de dins del contenidor a localhost amb l'opció --host "127.0.0.1,

podrem aturar-lo mitjançant l'ordre shutdown:

iabdrs [direct: primary] test> db.adminCommand({"shutdown" : 1})

Una altra possibilitat en comptes d'aturar-lo és degradar-lo a node secundari  mitjançant rs.stepDown() i forçar un procés de votació entre la resta de nodes:

```text
iabdrs [direct: primary] test> rs.stepDown()
{
ok: 1,
'$clusterTime': {
clusterTime: Timestamp({ t: 1666885736, i: 1 }),
signature: {
hash: Binary(Buffer.from("0000000000000000000000000000000000000000", "hex"), 0),
keyId: Long("0")
}
},
operationTime: Timestamp({ t: 1666885736, i: 1 })
}
iabdrs [direct: secondary] test>
```

### Pàgina 20

```text
Si passem a l'intèrpret d'ordres de l'antic node secundari, i us preguntem si és el principal,
veurem que ara indica que la propietat isWritablePrimary és true i que ara  el primary és
mongo2:27017:
iabdrs [direct: primary] test> rs.hello()
{
topologyVersion: {
processId: ObjectId("635ab0cb3f36955c651fa584"),
counter: Long("7")
},
hosts: [ 'mongo1:27017', 'mongo2:27017', 'mongo3:27017' ],
setName: 'iabdrs',
setVersion: 1,
isWritablePrimary: true,
secondary: false,
primary: 'mongo2:27017',
me: 'mongo2:27017',
...
```

**Recuperació del sistema**

Si en un conjunt de rèpliques cau el primari i hi ha escriptures que s'han passat al oplog i tenim que altres nodes no les han replicat, quan el node primari torni en si com a secundari i se sincronitzi amb el nou primari, s'adonarà que hi ha operacions d'escriptura pendents i les passarà a rollback perquè si es desitgen que s'apliquin manualment.

Per evitar aquest escenari, cal emprar consistència a l'escriptura, de manera que fins que l'escriptura no s'hagi replicat a la majoria dels nodes no es consideri com una escriptura reeixida.

### Pàgina 21

**Particionat**

Ja vam veure a la primera sessió que dins de l'entorn de les bases de dades, particionar consisteix a dividir les dades entre múltiples màquines. En posar un subconjunt de les dades  a cada màquina, podrem emmagatzemar més informació i suportar més càrrega sense necessitat de màquines més potents, sinó una major quantitat de màquines més modestes  (i molt més barates).

El Sharding és una tècnica que fragmenta les dades de la base de dades horitzontalment agrupant-les d'alguna manera que tingui sentit i que permeti un encaminament més ràpid.

Sharding

Per tant, aquests shards (fragments) poden estar localitzats a diferents bases de dades i localitzacions físiques.

El Sharding no ha d'estar basat únicament en una col·lecció i un camp, pot ser a nivell de  totes les col·leccions. Per exemple podríem dir" totes les dades d'usuaris el perfil de les  quals estigui als Estats Units les redirigim a la base de dades del servidor als Estats Units, i  totes les d'Àsia van a la base de dades d'Àsia".

MongoDB implementa el sharding de forma nativa i automàtica (d'aquí el terme d'auto sharding), seguint un enfocament basat en rangs.

### Pàgina 22

Per això, divideix una col·lecció entre diferents servidors, utilitzant mongos com a router de les peticions entre els sharded clusters . Això afavoreix que el desenvolupador ignori que l'aplicació no es comunica amb un únic servidor, balancejant de manera automàtica les  dades i permetent incrementar o reduir la capacitat del sistema a conveniència.

Paciència... Abans de plantejar-se fer autosharding sobre les nostres dades, és convenient dominar com es treballa amb MongoDB i l'ús de conjunts de rèpliques.

**Sharded Cluster**

El particionat de MongoDB permet crear un clúster de moltes màquines, dividint a  nivell de col·lecció i posant un subconjunt de les dades de la col·lecció en cadascun  dels fragments.

Els components d'un cluster sharded són:

- Shards (Fragments): Cadascuna de les màquines del clúster, que emmagatzema  un

subconjunt de les dades de la col·lecció. Cada shard és una instància  de mongod o un conjunt de rèpliques. En un entorn de producció, tots  els shards són conjunts de rèpliques.

- Servidors de Configuració: Cada servidor de configuració és una instància  que

mongo emmagatzema metadades sobre el clúster. Les metadades  mapegen els trossos amb els shards, definint quins rangs de dades defineixen un  tros (chunk) de la col·lecció, i quins trossos es troben en un determinat shard . En entorns de producció s'aconsella tenir 3 servidors de configuració (un de  primari i dos de secundaris) ja que si només en tinguéssim un, en produir-se una  caiguda el clúster quedaria inaccessible.

- Enrutadors: Cada router és una instància mongos que encamina les lectures i

escriptures de les aplicacions als shards . Les aplicacions no accedeixen directament als shards , sinó al router. Aquests encaminadors funcionen de manera similar a una taula de continguts, indicant-nos on es troben les  dades. Un cop recopilades les dades dels diferents shards , es fusionen i  s'encarrega de tornar-les a l'aplicació.

En entorns de producció és comú tenir diversos routers per balancejar la  càrrega dels clients.

### Pàgina 23

Components d´un Sharded cluster

**Autoavaluació**

Suposem que volem executar múltiples encaminadors mongos per suportar la  redundància. Quin element assegurarà la tolerància a errors i canviarà d'un mongosa l'altre  dins de la teva aplicació?

a) mongod

b) mongos

c) Driver

d) Els servidors de configuració de sharding

**Shard key**

Perquè MongoDB sàpiga com dividir una col·lecció entre rangs no solapats cal triar una clau de particionat (shard key), podent ser, per exemple, un identificador del document  com student_id. Aquest identificador (o el seu hash) és la clau del chunk (pel que fa la  mateixa funció que una clau primària).

La shard key pot ser un camp senzill o compost el qual ha d'estar indexat, i determinarà la distribució dels documents entre els fragments del clúster.

### Pàgina 24

Fragmentació per la shard-key

Per a les cerques, esborrats i actualitzacions, en emprar la shard key , mongos sap a  quin shard enviar la petició. En canvi, si l'operació no la indica, es farà un broadcast a tots  els shards per esbrinar on és.

Entre els aspectes que cal tenir en compte a l'hora d'escollir una shard key cal destacar que  ha de:

- Tenir una alta cardinalitat, per assegurar que els documents es puguin dividir en

els diferents fragments. Per exemple, si triem un shard key que només té 3  valors possibles i tenim 5 fragments, MongoDB no sabrà com separar els  documents als 5 fragments. Com més valors possibles pugui tenir la clau de  fragmentació, més eficient serà la divisió dels trossos entre els fragments  disponibles.

- Tenir un alt nivell d'aleatorietat. Si utilitzem una clau que segueixi un patró

incremental com una data o un ID, comportarà que en inserir documents, el  mateix fragment estarà essent utilitzant constantment durant el rang de valors  definit per a aquest. Això provoca que les dades estiguin separades d'una  manera òptima, però sempre posarà sota estrès a un fragment en períodes de  temps mentre que els altres possiblement quedin amb molt poca activitat  (comportament conegut com a hotspotting). Una solució a les claus que segueixen patrons incrementals és aplicar una  funció hash i crear una clau hasheada que sí que té un alt nivell d'aleatorietat.

- Considerar els patrons de les consultes, ja que si triem una bona clau, en fer

consultes per la clau, totes les dades es trobaran al mateix fragment.

### Pàgina 25

**Particionat amb Docker**

Per a aquest cas, crearem dos conjunts de rèpliques de dos nodes cadascuna, i alhora particionarem les dades en dos shards.

A més, afegirem un únic router i un servidor de configuració (encara que l'ideal seria crear

un conjunt de rèpliques de servidors de configuració).

Així doncs, crearem:

- un contenidor per al router (router1) el qual executa el servei mongos i que

connectarà amb el servidor de configuració.
- un contenidor per al servidor de configuració ( configsvr1) indicant-li mitjançant  el

paràmetre –configsvr el seu propòsit, així com la rèplica a què pertany (tot  servidor
de configuració ha de pertànyer a una rèplica, encara que en el nostre  cas només
n'hem creat un)
- dos nodes ( mongo-shard1a mongo-shard1b) per al primer shard ( paràmetre --

shardsvr) que pertanyen al conjunt de rèpliques iabdshard1.
- dos nodes més ( mongo-shard2ai mongo-shard2b) per al segon shard (  paràmetre

--shardsvr) que pertanyen al conjunt de rèpliques iabdshard2.

Per això, hem definit el fitxer docker-compose-replicaset-sharded.yml amb la  definició dels contenidors:

docker-compose-replicaset-sharded.yml

```text
services:
```

```text
router1:
```

```text
container_name: router1
```

```text
image: mongo
```

```text
volumes:
```

```text
- ./router-init.js:/scripts/router-init.js
```

```text
networks:
```

```text
- mongo-network-sharded
```

```text
ports:
```

```text
- 27117:27017
```

```text
entrypoint: [ "/usr/bin/mongos", "--port", "27017", "--configdb", "rs-config-server/configsvr1:27017",
```

```text
"--bind_ip_all" ]
```

```text
configsvr1:
```

```text
container_name: configsvr1
```

```text
image: mongo
```

```text
volumes:
```

```text
- ./configserver-init.js:/scripts/configserver-init.js
```

```text
networks:
```

```text
- mongo-network-sharded
```

```text
ports:
```

```text
- 27118:27017
```

### Pàgina 26

```text
entrypoint: [ "/usr/bin/mongod", "--port", "27017", "--configsvr", "--replSet", "rs-config-server",
```

```text
"--bind_ip_all" ]
```

```text
links:
```

```text
- mongo-shard1a
```

```text
- mongo-shard2a
```

```text
mongo-shard1a:
```

```text
container_name: mongo-shard1a
```

```text
image: mongo
```

```text
volumes:
```

```text
- ./shard1-init.js:/scripts/shard1-init.js
```

```text
networks:
```

```text
- mongo-network-sharded
```

```text
ports:
```

```text
- 27119:27017
entrypoint: [ "/usr/bin/mongod", "--port", "27017", "--shardsvr", "--bind_ip_all", "--replSet", "iabdshard1"
```

```text
]
```

```text
mongo-shard1b:
```

```text
container_name: mongo-shard1b
```

```text
image: mongo
```

```text
networks:
```

```text
- mongo-network-sharded
```

```text
ports:
```

```text
- 27120:27017
entrypoint: [ "/usr/bin/mongod", "--port", "27017", "--shardsvr", "--bind_ip_all", "--replSet", "iabdshard1"
```

```text
]
```

```text
mongo-shard2a:
```

```text
container_name: mongo-shard2a
```

```text
image: mongo
```

```text
volumes:
```

```text
- ./shard2-init.js:/scripts/shard2-init.js
```

```text
networks:
```

```text
- mongo-network-sharded
```

```text
ports:
```

```text
- 27121:27017
entrypoint: [ "/usr/bin/mongod", "--port", "27017", "--shardsvr", "--bind_ip_all", "--replSet", "iabdshard2"
```

```text
]
```

```text
mongo-shard2b:
```

```text
container_name: mongo-shard2b
```

```text
image: mongo
```

```text
networks:
```

```text
- mongo-network-sharded
```

```text
ports:
```

```text
- 27122:27017
entrypoint: [ "/usr/bin/mongod", "--port", "27017", "--shardsvr", "--bind_ip_all", "--replSet", "iabdshard2"
```

```text
]
```

```text
networks:
```

```text
mongo-network-sharded:
```

```text
driver: bridge
```

### Pàgina 27

I llancem els contenidors mitjançant docker-compose :

docker-compose --file docker-compose-replicaset-sharded.yml --project-name iabd-mongodb-replica-sharded up -d

Inicialitzar els servidors de configuració

El primer pas és inicialitzar els servidors de configuració mitjançant l'script configserver init.js:

configserver-init.js

```text
rs.initiate({_id: "rs-config-server", configsvr: true, version: 1, members: [ { _id: 0, host : 'configsvr1:27017' } ] })
```

I ho llancem:

```text
docker exec configsvr1 sh -c "mongosh < /scripts/configserver-init.js"
```

Configurar el conjunt de rèpliques

Per a cadascun dels conjunts de rèpliques (iabdshard1i iabdshard2) que contindran les dades, hem de configurar els seus nodes, fent ús dels scripts shard1-init.js i shard2-init.js:

shard1-init.js

```text
rs.initiate(
{
_id: "iabdshard1",
version: 1,
members: [
{ _id: 0, host : "mongo-shard1a:27017" },
{ _id: 1, host : "mongo-shard1b:27017" },
]
}
)
```

shard2-init.js

```text
rs.initiate(
{
_id: "iabdshard2",
version: 1,
members: [
{ _id: 0, host : "mongo-shard2a:27017" },
{ _id: 1, host : "mongo-shard2b:27017" },
]
}
)
```

### Pàgina 28

I inicialitzem els conjunt de rèpliques:

```text
docker exec mongo-shard1a sh -c "mongosh < /scripts/shard1-init.js"
docker exec mongo-shard2a sh -c "mongosh < /scripts/shard2-init.js"
```

**Configurar el router**

Finalment, configurem el router a partir de l' script router-init.js on estem indicant  al router quins nodes formen part del particionat:

router-init.js

```text
sh.addShard("iabdshard1/mongo-shard1a:27017")
sh.addShard("iabdshard1/mongo-shard1b:27017")
sh.addShard("iabdshard2/mongo-shard2a:27017")
sh.addShard("iabdshard2/mongo-shard2b:27017")
```

I ho executem:

```text
docker exec router1 sh -c "mongosh < /scripts/router-init.js"
```

sh

De manera similar que hem vist que amb el conjunt de rèpliques s'empren el prefix rs, per interactuar amb els components implicats en el sharding s'empra sh, però únicament des  del node que fa de router. Per exemple, sh.help() obtindrem l'ajuda dels mètodes  disponibles.

**Connexió al router**

El router és un node de MongoDB que s'encarregarà d'acceptar les peticions dels clients i encaminar-les al shard adequat. Per això, podem:

- Connectar-nos al contenidor i obrim un terminal i veurem com al prompt apareix

mongos:

```text
docker exec -it router1 bash
```

```text
mongosh
[direct: mongos] test>
```

- O obrir directament una sessió al port 27117, que és on havíem col·locat el

nostre router:

```text
mongosh 127.0.0.1:27117
[direct: mongos] test>
```

### Pàgina 29

Si comprovem l'estat del shard veurem que tenim dos shards, cadascun replicat en dos  nodes,

amb els seus identificadors i hosts:

```text
[direct: mongos] test> sh.status()
```

```text
shardingVersion
```

```text
{
```

```text
_id: 1,
```

```text
minCompatibleVersion: 5,
```

```text
currentVersion: 6,
```

```text
clusterId: ObjectId("6363af7bfab6e20f2a7c1409")
```

```text
}
```

```text
---
```

```text
shards
```

```text
[
```

```text
{
```

```text
_id: 'iabdshard1',
```

```text
host: 'iabdshard1/mongo-shard1a:27017,mongo-shard1b:27017',
```

```text
state: 1,
```

```text
topologyTime: Timestamp({ t: 1667477424, i: 6 })
```

```text
},
```

```text
{
```

```text
_id: 'iabdshard2',
```

```text
host: 'iabdshard2/mongo-shard2a:27017,mongo-shard2b:27017',
```

```text
state: 1,
```

```text
topologyTime: Timestamp({ t: 1667477424, i: 12 })
```

```text
}
```

```text
]
```

```text
...
En un entorn de producció, en comptes de tenir dos shards a dos nodes, hi haurà un conjunt
de rèpliques per assegurar l'alta disponibilitat. A més, tindrem tres servidors de configuració
per assegurar-ne la disponibilitat. De la mateixa manera, hi haurà tants processos mongos
creats com a connexions de clients:
```

Sharding en un entorn de producció

### Pàgina 30

**Habilitant el Sharding**

Un cop hem creat l'estructura necessària per suportar el particionat, inserirem un conjunt de dades per posteriorment particionar-les.

Per això, inserirem deu mil usuaris en una col·lecció:

```text
[direct: mongos] test> use iabd
switched to db iabd
[direct: mongos] iabd> for (var i=0; i<10000; i++) {
db.usuarios.insertOne({"login":"usuario" + i, "nombre":"nombre" + i*2,
"fcreacion": new Date()},  { writeConcern: { w:"0"}});
}
```

```text
Un cop creats, comprovem que s'han inserit:
[direct: mongos] iabd> db.usuarios.countDocuments()
10000
[direct: mongos] iabd> db.usuarios.findOne()
{
_id: ObjectId("6363edb79f30da8391b700c4"),
login: 'usuario0',
nombre: 'nombre0',
fcreacion: ISODate("2025-10-03T16:35:03.184Z")
}
```

Com podem observar, interactuar amb mongos és igual a fer-ho amb mongosh.

Ara mateix no sabem a quin dels dos shards s'han emmagatzemat les dades. A més,  aquestes dades no estan particionades, és a dir, resideixen en només un dels shards.

Per habilitar el sharding a nivell de base de dades i que les dades es reparteixin entre els fragments disponibles, executarem l'ordre sh.enableSharding(<nomDB>):

[direct: mongos] iabd> sh.enableSharding("iabd") { ok: 1, '$clusterTime': { clusterTime: Timestamp({ t: 1667493383, i: 1 }), signature: { hash: Binary(Buffer.from("0000000000000000000000000000000000000000", "hex"), 0), keyId: Long("0") } }, operationTime: Timestamp({ t: 1667480498, i: 1 }) }

### Pàgina 31

Si tornem a comprovar l'estat del shard, hem creat la nova base de dades i ens indica quin és el seu fragment primari.

```text
[direct: mongos] iabd> sh.status()
...
---
databases
[
{
database: { _id: 'config', primary: 'config', partitioned: true },
collections: {
'config.system.sessions': {
shardKey: { _id: 1 },
unique: false,
balancing: true,
chunkMetadata: [
{ shard: 'iabdshard1', nChunks: 512 },
{ shard: 'iabdshard2', nChunks: 512 }
],
chunks: [
'too many chunks to print, use verbose if you want to force print'
],
tags: []
}
}
},
{
database: {
_id: 'iabd',
primary: 'iabdshard1',
partitioned: false,
version: {
uuid: new UUID("84bce0ad-38a4-4b72-a377-350272542657"),
timestamp: Timestamp({ t: 1667493302, i: 1 }),
lastMod: 1
}
},
collections: {}
}
]
```

Abans d'habilitar el sharding per a una determinada col·lecció, clonem la col·lecció en dues

més per provar diferents plantejaments:

```text
db.usuarios.aggregate([{ $out: "usuariosunique" }])
db.usuarios.aggregate([{ $out: "usuarioshash" }])
```

A continuació, hem de crear un índex sobre la shard key (si la col·lecció és buida, no necessitem crear l'índex, ja que en indicar la shard key, MongoDB automàticament crearà l'índex per nosaltres). Per a cadascuna de les col·leccions, crearem un tipus d'índexs  diferents:

- Per a la col·lecció usuarios, un índex normal sobre login
- Per a la col·lecció usuariosunique, un índex únic sobre login
- Per a la col · lecció usuarioshash, un índex hash sobre login

### Pàgina 32

```text
db.usuarios.createIndex({"login": 1})
db.usuariosunique.createIndex({"login": 1}, {"unique": true})
db.usuarioshash.createIndex({"login": "hashed"})
```

Un cop habilitat el shard ja podem fragmentar les col·leccions:

```text
sh.shardCollection("iabd.usuarios", {"login": 1}, false)
sh.shardCollection("iabd.usuariosunique", {"login": 1}, true)
sh.shardCollection("iabd.usuarioshash", {"login": "hashed"}, false)
```

El mètode shardCollection particiona una col·lecció a partir d'una shard key, ja sigui mitjançant claus hashes o utilitzant rangs, depenent del tipus d'índex.

Per això, rep tres paràmetres:
- nom de la col·lecció, amb nomenclatura de nombreBD.nombreColección

- nom del camp per fragmentar la col·lecció, és a dir, el shard key . Un dels  requisits és que

aquesta clau tingui una alta cardinalitat. Si volguéssim indicar  que volem utilitzar una clau hasheada , ho faríem indicant com a valor hashed,  per exemple, {"login": "hashed"}(tenint en compte que l'índex associat també  ha de ser hash ). Si volem utilitzar rangs, ho indiquem amb valor 1, per  exemple, {"login": 1}.

- booleà que indica si el valor utilitzat com a shard key és únic. Per això, l'índex  que es crea

sobre el camp ha de ser del tipus unique.

```text
Aquesta ordre divideix la col·lecció en fragments (chunks), la qual és la unitat que  utilitza
MongoDB per moure les dades. Un cop s'ha executat, MongoDB començarà a  balancejar la
col·lecció entre els shards del cluster. Aquest procés no és instantani. Si la  col·lecció conté un
gran conjunt de dades pot portar hores completar el balanceig.
Si ara tornem a comprovar l'estat del shard obtindrem:
[direct: mongos] iabd> sh.status()
...
databases
[
{
database: { _id: 'config', primary: 'config', partitioned: true },
...
},
{
database: {
_id: 'iabd',
primary: 'iabdshard2',
```

### Pàgina 33

```text
partitioned: false,
version: {
uuid: new UUID("9e694228-600c-4a50-b11c-174f846a3c64"),
timestamp: Timestamp({ t: 1667489404, i: 1 }),
lastMod: 1
}
},
collections: {
'iabd.usuarios': {
```

```text
shardKey: { login: 1 },
```

```text
unique: false,
balancing: true,
chunkMetadata: [ { shard: 'iabdshard2', nChunks: 1 } ],
chunks: [
{ min: { login: MinKey() }, max: { login: MaxKey() }, 'on shard': 'iabdshard2', 'last
modified': Timestamp({ t: 1, i: 0 }) }
```

```text
],
tags: []
},
'iabd.usuarioshash': {
```

```text
shardKey: { login: 'hashed' },
```

```text
unique: false,
balancing: true,
chunkMetadata: [ { shard: 'iabdshard2', nChunks: 1 } ],
chunks: [
{ min: { login: MinKey() }, max: { login: MaxKey() }, 'on shard': 'iabdshard2', 'last
modified': Timestamp({ t: 1, i: 0 }) }
```

```text
],
tags: []
},
'iabd.usuariosunique': {
```

```text
shardKey: { login: 1 },
```

```text
unique: true,
```

```text
balancing: true,
chunkMetadata: [ { shard: 'iabdshard2', nChunks: 1 } ],
chunks: [
{ min: { login: MinKey() }, max: { login: MaxKey() }, 'on shard': 'iabdshard2', 'last
modified': Timestamp({ t: 1, i: 0 }) }
```

```text
],
tags: []
}
}
}
```

### Pàgina 34

```text
]
```

1. Per a cada col·lecció, podem veure la shard key i si és única.
2. La propietat chunks mostra la quantitat de trossos que conté cada  partició. Així doncs, en

aquest moment tenim un únic chunk a cada  col·lecció.
3. Per a cadascun dels fragments es mostra el rang de valors que alberga  cada chunk, així

com en quin shard s'ubica. Les funcions MinKey() són MinKey() similars a menys infinit i més infinit, és a dir, no hi ha cap  valor per sota ni per sobre d'ells. Per tant, indiquen els topalls de la  col·lecció.

**Treballant amb particions**

En aquest moment, el shard està creat, però tots els nodes resideixen en un únic fragment dins d'una partició. Per obtenir aquesta informació, podeu veure l'estat del sharding o consultar la distribució d'una col·lecció mitjançant el mètode getShardDistribution:

Col·lecció usuarios

```text
[direct: mongos] iabd> db.usuarios.getShardDistribution()
Shard iabdshard2 at iabdshard2/mongo-shard2a:27017,mongo-shard2b:27017
{
data: '852KiB',
docs: 10000,
chunks: 1,
'estimated data per chunk': '852KiB',
'estimated docs per chunk': 10000
}
---
Totals
{
data: '852KiB',
docs: 10000,
chunks: 1,
'Shard iabdshard2': [
'100 % data',
'100 % docs in cluster',
'87B avg obj size on shard'
]
}
```

Col·lecció usuariosunique

```text
[direct: mongos] iabd> db.usuariosunique.getShardDistribution()
Shard iabdshard2 at iabdshard2/mongo-shard2a:27017,mongo-shard2b:27017
{
data: '852KiB',
docs: 10000,
chunks: 1,
'estimated data per chunk': '852KiB',
'estimated docs per chunk': 10000
}
---
Totals
{
data: '852KiB',
```

### Pàgina 35

```text
docs: 10000,
chunks: 1,
'Shard iabdshard2': [
'100 % data',
'100 % docs in cluster',
'87B avg obj size on shard'
]
}
```

Col·lecció usuarioshash

```text
[direct: mongos] iabd> db.usuarioshash.getShardDistribution()
```

```text
Shard iabdshard2 at iabdshard2/mongo-shard2a:27017,mongo-shard2b:27017
```

```text
{
```

```text
data: '852KiB',
```

```text
docs: 10000,
```

```text
chunks: 1,
```

```text
'estimated data per chunk': '852KiB',
```

```text
'estimated docs per chunk': 10000
```

```text
}
```

```text
---
```

```text
Totals
```

```text
{
```

```text
data: '852KiB',
```

```text
docs: 10000,
```

```text
chunks: 1,
```

```text
'Shard iabdshard2': [
```

```text
'100 % data',
```

```text
'100 % docs in cluster',
```

```text
'87B avg obj size on shard'
```

```text
]
```

```text
}
Tornarem a inserir 10.000 usuaris més a veure què passa a cadascuna de les col·leccions:
```

```text
[direct: mongos] iabd> for (var i=10000; i<20000; i++) {
doc = {"login":"usuario" + i, "nombre":"nombre" + i*2, "fcreacion": new Date()}
db.usuarios.insertOne(doc);
db.usuariosunique.insertOne(doc);
db.usuarioshash.insertOne(doc);
}
[direct: mongos] iabd> db.usuarios.countDocuments()
20000
```

Forçant l' split

Si en inserir més documents no es reparteixen les dades de forma automàtica, podem forçar-ho mitjançant les operacions sh.splitAt, on us indiquem el valor on ha de dividir el fragment en dos, i/o sh.splitFind que realitza la divisió per la mitjana, de manera que ambdós fragments haurien de ser semblants.

Per exemple, que els separi automàticament:

### Pàgina 36

```text
sh.splitFind("iabd.usuarios", {"login":1})
sh.splitFind("iabd.usuarioshash", {"login":1})
sh.splitFind("iabd.usuariosunique", {"login":1})
```

O us indiquem per on tallar:

```text
sh.splitAt("iabd.usuarios", { "login": "usuario10000" } )
```

Si ara comprovem l'estat del shard , les dades s'haurien d'haver repartit entre  els shards disponibles:

```text
mongos> sh.status()
{
...
collections: {
'iabd.usuarios': {
shardKey: { login: 1 },
unique: false,
balancing: true,
chunkMetadata: [
{ shard: 'iabdshard1', nChunks: 1 },
{ shard: 'iabdshard2', nChunks: 1 }
```

```text
],
chunks: [
{ min: { login: MinKey() }, max: { login: 'usuario18999' }, 'on shard': 'iabdshard1', 'last
modified': Timestamp({ t: 2, i: 0 }) },
{ min: { login: 'usuario18999' }, max: { login: MaxKey() }, 'on shard': 'iabdshard2', 'last
modified': Timestamp({ t: 2, i: 1 }) }
```

```text
],
tags: []
},
'iabd.usuarioshash': {
shardKey: { login: 'hashed' },
unique: false,
balancing: true,
chunkMetadata: [
{ shard: 'iabdshard1', nChunks: 1 },
{ shard: 'iabdshard2', nChunks: 1 }
],
chunks: [
{ min: { login: MinKey() }, max: { login: Long("-52982393896646437") }, 'on shard': 'iabdshard1',
'last modified': Timestamp({ t: 2, i: 0 }) },
{ min: { login: Long("-52982393896646437") }, max: { login: MaxKey() }, 'on shard': 'iabdshard2',
'last modified': Timestamp({ t: 2, i: 1 }) }
```

```text
],
tags: []
},
'iabd.usuariosunique': {
shardKey: { login: 1 },
unique: true,
balancing: true,
chunkMetadata: [
```

### Pàgina 37

```text
{ shard: 'iabdshard1', nChunks: 1 },
{ shard: 'iabdshard2', nChunks: 1 }
```

```text
],
chunks: [
{ min: { login: MinKey() }, max: { login: 'usuario18999' }, 'on shard': 'iabdshard1', 'last
modified': Timestamp({ t: 2, i: 0 }) },
{ min: { login: 'usuario18999' }, max: { login: MaxKey() }, 'on shard': 'iabdshard2', 'last
modified': Timestamp({ t: 2, i: 1 }) }
],
tags: []
}
}
}
]
Si tornem a comprovar la distribució, ara veiem com heu repartit els documents:
```

```text
Col·lecció usuarios
[direct: mongos] iabd> db.usuarios.getShardDistribution()
Shard iabdshard1 at iabdshard1/mongo-shard1a:27017,mongo-shard1b:27017
```

```text
{
data: '866KiB',
docs: 10000,
chunks: 1,
'estimated data per chunk': '866KiB',
'estimated docs per chunk': 10000
}
---
Shard iabdshard2 at iabdshard2/mongo-shard2a:27017,mongo-shard2b:27017
```

```text
{
data: '855KiB',
docs: 10000,
chunks: 1,
'estimated data per chunk': '855KiB',
'estimated docs per chunk': 10000
}
---
Totals
{
data: '1.68MiB',
docs: 20000,
chunks: 2,
'Shard iabdshard1': [
'50.34 % data',
'50 % docs in cluster',
'88B avg obj size on shard'
],
'Shard iabdshard2': [
'49.65 % data',
'50 % docs in cluster',
'87B avg obj size on shard'
]
}
```

### Pàgina 38

```text
Col·lecció usuariosunique
[direct: mongos] iabd> db.usuariosunique.getShardDistribution()
Shard iabdshard1 at iabdshard1/mongo-shard1a:27017,mongo-shard1b:27017
```

```text
{
data: '866KiB',
docs: 10000,
chunks: 1,
'estimated data per chunk': '866KiB',
'estimated docs per chunk': 10000
}
---
Shard iabdshard2 at iabdshard2/mongo-shard2a:27017,mongo-shard2b:27017
```

```text
{
data: '855KiB',
docs: 10000,
chunks: 1,
'estimated data per chunk': '855KiB',
'estimated docs per chunk': 10000
}
---
Totals
{
data: '1.68MiB',
docs: 20000,
chunks: 2,
'Shard iabdshard1': [
'50.34 % data',
'50 % docs in cluster',
'88B avg obj size on shard'
],
'Shard iabdshard2': [
'49.65 % data',
'50 % docs in cluster',
'87B avg obj size on shard'
]
}
```

Col·lecció usuarioshash

[direct: mongos] iabd> db.usuarioshash.getShardDistribution() Shard iabdshard1 at iabdshard1/mongo-shard1a:27017,mongo-shard1b:27017

```text
{
data: '860KiB',
docs: 10000,
chunks: 1,
'estimated data per chunk': '860KiB',
'estimated docs per chunk': 10000
}
---
Shard iabdshard2 at iabdshard2/mongo-shard2a:27017,mongo-shard2b:27017
```

```text
{
data: '861KiB',
docs: 10000,
chunks: 1,
'estimated data per chunk': '861KiB',
'estimated docs per chunk': 10000
}
---
Totals
{
```

### Pàgina 39

data: '1.68MiB', docs: 20000, chunks: 2, 'Shard iabdshard1': [ '49.99 % data', '50 % docs in cluster', '88B avg obj size on shard' ], 'Shard iabdshard2': [ '50 % data', '50 % docs in cluster', '88B avg obj size on shard' ] }

**Balancejant les dades**

Si comprovem la distribució del particionat només forçar-la, és probable que tinguem  30.000

documents en comptes dels 20.000 reals, pel fet que no ha acabat el procés de  balancejar les dades.

**Moure chunks manualment**

MongoDB internament gestiona quan vol moure les dades de shard. Tenim l’opció de canviar

el shard executant la comanda:

```text
db.adminCommand({ moveChunk: "iabd.usuarios", find: { "login": "usuario50000" }, to:
```

"shard01" })

### Pàgina 40

**Referències**

- Replicació a MongoDB
- Particionat a MongoDB
- How to deploy a MongoDB replica set using docker-compose
- Demo MongoDB (6.0.1) Sharded Cluster with Docker Compose

- Exemples de codi sobre replicació i particionament.

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
