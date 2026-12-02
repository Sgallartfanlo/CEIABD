# Activitat 5: Replicació i particionament

**Mòdul:** M5074 – Sistemes de BigData · **Curs:** 2026/2027  
> Guia ampliada i transcripció del contingut textual de la pràctica. Les captures originals no s’incrusten; els resultats llegibles es recullen a la guia. Les ampliacions són explicatives i no representen una nova execució.


## Guia de la pràctica

La replicació manté còpies de les mateixes dades; el particionament reparteix subconjunts de dades entre shards. L'exercici crea un replica set de quatre nodes i, separadament, un clúster de tres shards.

```mermaid
flowchart TD
 C[Client] --> P[mongo1 primari inicial]
 P --> S2[mongo2]
 P --> S3[mongo3]
 P --> S4[mongo4]
```

Els quatre membres tenen vot i requereixen majoria de tres per elegir primari. El PDF documenta 99.838 documents importats, malgrat que l'enunciat parla de 1.000 ciutats. Les captures de les pàgines 10 i 16 mostren el canvi de primari de mongo1 a mongo2. La lectura directa al secundari retorna Sar-e Pul; l'escriptura directa falla amb `NotWritablePrimary`. `rs.stepDown(120)` força una elecció; no equival a apagar el servidor.

```mermaid
flowchart TD
 C[Client] --> M[mongos 27117]
 M --> CF[configRS 27019]
 M --> S1[shardRS1 27018]
 M --> S2[shardRS2 27018]
 M --> S3[shardRS3 27018]
```

Cada shard té un únic membre en aquest laboratori, igual que el config server: això no proporciona alta disponibilitat de producció. La clau de partició és `{name:1}`, amb rangs alfabètics. Dividir chunks no implica automàticament que cada shard en tingui un. El resultat final del PDF és:

| Rang | Shard |
|---|---|
| MinKey – H | shardRS2 |
| H – P | shardRS2 |
| P – MaxKey | shardRS3 |

ShardRS2 té 62.908 documents propis; shardRS3 en té 36.930. El PDF registra 36.930 documents orfes a shardRS2 pendents de neteja. No s'han de sumar als documents propis com si fossin dades addicionals. El `deleteMany({})` conserva la col·lecció i la configuració de sharding; és una operació destructiva que només s'ha de repetir al laboratori. No s'ha reproduït el desplegament.


## Desenvolupament original per pàgines

Es conserva l’ordre dels exercicis i les explicacions de la font. Les comandes llargues poden aparèixer repartides entre pàgines; no s’han inventat sortides de les captures.


### Pàgina 5 del PDF


Activitat 5: Replicació i particionament
Nom i cognoms: Sergi Gallart Fanlo
1. Es demana crear una conjunt de 4 rèpliques de nom iabdrs4 en la qual inserirem les dades
de 1000 ciutats.
- Instal·lar Mongosh: https://www.mongodb.com/try/download/shell
- Instal·lar mongoimport: https://www.mongodb.com/try/download/database-tools
- Afegir variable de entorn: C:\Program Files\MongoDB\Tools\100\bin


```text
mongoimport --uri "mongodb://localhost:27017" -d iabd -c ciutats --legacy --file .\1000cities.json
Creació del conjunt de 4 rèpliques:
```


### Pàgina 6 del PDF


Comandes creació de la xarxa Docker (PowerShell):


```text
docker network create iabd-network
docker network ls
```


Comandes creació dels quatre contenidors: (PowerShell):


```text
docker run -d --name mongo1 --network iabd-network mongo --replSet iabdrs4 --
bind_ip_all
docker run -d --name mongo2 --network iabd-network mongo --replSet iabdrs4 --
bind_ip_all
docker run -d --name mongo3 --network iabd-network mongo --replSet iabdrs4 --
bind_ip_all
docker run -d --name mongo4 --network iabd-network mongo --replSet iabdrs4 --
bind_ip_all
```


Creem quatre contenidors MongoDB connectats a la mateixa xarxa Docker, iabd-network.
Configurem els quatre nodes perquè pertanyin al conjunt de rèpliques iabdrs4. Com que la
comunicació es realitza internament mitjançant la xarxa Docker, no és necessari publicar els
ports a Windows, evitant així conflictes amb altres contenidors.


### Pàgina 7 del PDF


Inicialitzem el conjunt de rèpliques iabdrs4 mitjançant la comanda rs.initiate(). Definim els
quatre membres del conjunt, assignant un identificador únic i el nom de cada contenidor
amb el seu port intern. MongoDB iniciarà automàticament el procés d'elecció del node
primari i els altres nodes actuaran com a secundaris.
Comandes d’inicialització del conjunt de rèpliques (PowerShell):


```text
docker exec -it mongo1 mongosh
Mongosh:
rs.initiate({
  _id: "iabdrs4",
  members: [
    { _id: 0, host: "mongo1:27017" },
    { _id: 1, host: "mongo2:27017" },
    { _id: 2, host: "mongo3:27017" },
    { _id: 3, host: "mongo4:27017" }
  ]
})
```


### Pàgina 8 del PDF


Comandes per a l’importació de les ciutats (PowerShell):


```text
cd "$HOME\Downloads"
docker cp .\1000cities.json mongo1:/tmp/1000cities.json
docker exec -it mongo1 mongoimport --uri "mongodb://
mongo1:27017,mongo2:27017,mongo3:27017,mongo4:27017/?replicaSet=iabdrs4" -d
```


iabd -c ciutats --legacy --file /tmp/1000cities.json


### Pàgina 9 del PDF


Copiem el fitxer 1000cities.json al contenidor Docker i utilitzem l'eina mongoimport per
importar les ciutats a la col·lecció ciutats de la base de dades iabd. Tot i que l'enunciat indica
1.000 ciutats, el fitxer utilitzat conté 99.838 documents, que s'han importat correctament
sense errors. Posteriorment, comprovem les dades mitjançant les comandes
countDocuments() i findOne().
Comandes de comprovació de les dades (PowerShell):


```text
docker exec -it mongo1 mongosh "mongodb://
mongo1:27017,mongo2:27017,mongo3:27017,mongo4:27017/?replicaSet=iabdrs4"
Mongosh:
use iabd
db.ciutats.countDocuments()
db.ciutats.findOne()
Un cop creat, es demana:
```


### Pàgina 10 del PDF


a. Obtenir l'estat del conjunt de rèpliques
Mitjançant la comanda rs.status() obtenim l'estat del conjunt de rèpliques
iabdrs4. Simplifiquem la sortida per visualitzar el nom, l'estat i la salut de
cada node. Comprovem que el conjunt està format per un node primari i tres
nodes secundaris, tots operatius.


### Pàgina 11 del PDF


Comandes per obtenir l'estat del conjunt de rèpliques:


Mongosh:


```text
rs.status()
rs.status().members.map(m => ({
  nom: m.name,
  estat: m.stateStr,
```


salut: m.health


```text
}))
```


b. Consulteu una ciutat en un node secundari.
Ens connectem directament a un node secundari del conjunt de rèpliques
iabdrs4. Seleccionem la base de dades iabd i executem la comanda


```text
db.ciutats.findOne(). La consulta retorna correctament les dades de la ciutat
```


Sar-e Pul, fet que demostra que les dades s'han replicat al node secundari.


### Pàgina 12 del PDF


Comandes per consultar una ciutat en un node secundari:


PowerShell:


```text
docker exec -it mongo2 mongosh "mongodb://localhost:27017/?
```


directConnection=true&readPreference=primary"
Mongosh:


```text
use iabd
db.ciutats.findOne()
```


c. Habilitar les lectures als nodes secundaris.
Configurem explícitament la preferència de lectura de la connexió en mode
secondary mitjançant el mètode setReadPref(). Posteriorment, comprovem la
configuració amb el mètode getReadPrefMode().
En el nostre entorn, la connexió directa ja permetia consultar el node
secundari. Aquest comportament està documentat a les versions actuals de
Mongosh.
Comandes per habilitar les lectures als nodes secundaris:


Mongosh:


```text
db.getMongo().setReadPref("secondary")
db.getMongo().getReadPrefMode()
```


### Pàgina 13 del PDF


d. Tornar a consultar la ciutat al node secundari.
Després de configurar explícitament la preferència de lectura en els nodes
secundaris, tornem a consultar la ciutat Sar-e Pul. Comprovem que MongoDB
retorna correctament les dades emmagatzemades al node secundari,
confirmant el funcionament de la replicació i de les lectures secundàries.
Comanda per tornar a consultar la ciutat al node secundari:


Mongosh:


```text
db.ciutats.findOne({ name: "Sar-e Pul" })
```


e. Inserir una ciutat al node secundari.
Intentem inserir una nova ciutat a la col·lecció ciutats des d'un node
secundari mitjançant la comanda insertOne(). MongoDB rebutja l'operació, ja
que únicament el node primari accepta les escriptures dels clients. Els nodes


### Pàgina 14 del PDF


secundaris repliquen les modificacions efectuades al node primari, garantint
la consistència de les dades del conjunt de rèpliques.
Comanda per inserir una ciutat al node secundari:


Mongosh:


```text
db.ciutats.insertOne({
  name: "Blanes",
  country: "ES",
```


timezone: "Europe/Madrid",
population: 42000,
location: {
longitude: 2.79,
latitude: 41.67


```text
  }
})
```


f. Degradar el node primari


### Pàgina 15 del PDF


Mitjançant la comanda rs.stepDown(120) forcem la degradació del node
primari del conjunt de rèpliques iabdrs4. El node deixa d'exercir la funció de
primari i no pot tornar a ser elegit durant 120 segons. MongoDB inicia
automàticament un procés d'elecció entre els nodes secundaris per
seleccionar un nou primari i mantenir l'alta disponibilitat del sistema.
Comandes per degradar el node primari:
PowerShell:


```text
docker exec -it mongo1 mongosh "mongodb://
mongo1:27017,mongo2:27017,mongo3:27017,mongo4:27017/?
replicaSet=iabdrs4"
Mongosh:
db.hello().primary
rs.stepDown(120)
```


g. Esbrinar quin és el nou node primari.
Després de degradar el node primari, consultem novament l'estat del conjunt
de rèpliques mitjançant les comandes db.hello().primary i rs.status().
Comprovem que MongoDB ha elegit automàticament un nou node primari i
que l'anterior ha passat a ser secundari. D'aquesta manera, es demostra el
funcionament del mecanisme d'elecció automàtica i l'alta disponibilitat de
MongoDB.


### Pàgina 16 del PDF


Comandes per esbrinar quin és el nou node primari:
Mongosh:


```text
db.hello().primary
rs.status().members.map(m => ({
 nom: m.name,
  estat: m.stateStr,
```


salut: m.health


```text
}))
```


Adjunta un document amb els scripts de creació, ordres emprades i les sortides generades.


### Pàgina 17 del PDF


2. Es demana crear un clúster de MongoDB amb tres nodes i tres particions i tornar a importar
les 1000 ciutats.


```text
mongoimport --uri "mongodb://localhost:27117" -d iabd -c ciutats --legacy --file .\1000cities.json
```


Creem una nova xarxa Docker anomenada iabd-sharding per permetre la
comunicació entre els diferents components del clúster de MongoDB. Aquesta
xarxa és independent de la utilitzada a l'exercici anterior i permet aïllar l'entorn
de particionament.
Pas 1. Creació de la xarxa Docker

Comandes de creació de la xarxa Docker (PowerShell):


```text
docker network create iabd-sharding
docker network ls
```


### Pàgina 18 del PDF


Creem el primer contenidor Docker del clúster de particionament, anomenat
configsvr, que actuarà com a servidor de configuració de MongoDB.
Pas 2. Creació del Config Server

Comandes de creació del servidor de configuració (PowerShell):


```text
docker run -d --name configsvr --network iabd-sharding mongo --configsvr --replSet
```


configRS --port 27019 --bind_ip_all


### Pàgina 19 del PDF


Inicialitzem el conjunt de rèpliques configRS del servidor de configuració. Aquest
servidor serà l'encarregat d'emmagatzemar les metadades del clúster i gestionar
la informació sobre la distribució de les dades entre les tres particions.
Pas 3. Configuració del Config Server


Comandes d'inicialització del servidor de configuració:


PowerShell:


```text
docker exec -it configsvr mongosh --port 27019
```


### Pàgina 20 del PDF


Mongosh:


```text
rs.initiate({
  _id: "configRS",
  configsvr: true,
  members: [
    { _id: 0, host: "configsvr:27019" }
  ]
})
rs.status().members.map(m => ({
  nom: m.name,
  estat: m.stateStr,
```


salut: m.health


```text
}))
```


Pas 4. Creació dels tres Shards


### Pàgina 21 del PDF


Creem tres contenidors Docker anomenats shard1, shard2 i shard3. Mitjançant
el paràmetre --shardsvr, configurem cada instància de MongoDB perquè actuï
com una partició del clúster. Cada contenidor disposa del seu propi conjunt de
rèpliques i està connectat a la xarxa iabd-sharding.
Comandes de creació dels tres Shards (PowerShell)


```text
docker run -d --name shard1 --network iabd-sharding mongo --shardsvr --replSet
shardRS1 --port 27018 --bind_ip_all
docker run -d --name shard2 --network iabd-sharding mongo --shardsvr --replSet
shardRS2 --port 27018 --bind_ip_all
docker run -d --name shard3 --network iabd-sharding mongo --shardsvr --replSet
shardRS3 --port 27018 --bind_ip_all
```


Pas 5. Configuració dels tres Shards
1. Configuració del Shard 1


### Pàgina 22 del PDF


Comandes de configuració del shard 1
PowerShell:


```text
docker exec -it shard1 mongosh --port 27018
Mongosh:
rs.initiate({
  _id: "shardRS1",
  members: [
    { _id: 0, host: "shard1:27018" }
  ]
})
rs.status().members.map(m => ({
nom: m.name,
```


estat: m.stateStr


```text
}))
```


### Pàgina 23 del PDF


2. Configuració del Shard 2
Comandes de configuració del shard 2
PowerShell:


```text
docker exec -it shard2 mongosh --port 27018
Mongosh:
rs.initiate({
  _id: "shardRS2",
  members: [
    { _id: 0, host: "shard2:27018" }
  ]
})
rs.status().members.map(m => ({
  nom: m.name,
```


estat: m.stateStr


```text
}))
```


### Pàgina 24 del PDF


3. Configuració del Shard 3
Inicialitzem els tres conjunts de rèpliques shardRS1, shardRS2 i shardRS3. Cada conjunt està format
per un únic membre que assumeix el rol de node primari. Aquesta configuració permetrà incorporar
les tres particions al clúster de MongoDB.
Comandes de configuració del shard 3
PowerShell:


```text
docker exec -it shard3 mongosh --port 27018
Mongosh:
rs.initiate({
  _id: "shardRS3",
  members: [
    { _id: 0, host: "shard3:27018" }
  ]
})
rs.status().members.map(m => ({
  nom: m.name,
```


estat: m.stateStr


```text
}))
```


### Pàgina 25 del PDF


Pas 6. Creació del contenidor Mongos
Creem el contenidor mongos, que actuarà com a encaminador de consultes del clúster de MongoDB.
El connectem al conjunt de rèpliques configRS mitjançant el paràmetre --configdb i configurem el
port intern 27117, tal com indica l'enunciat. Finalment, verifiquem que el servei funciona
correctament.
Comandes de creació del contenidor Mongos (PowerShell)


```text
docker run -d --name mongos --network iabd-sharding --entrypoint mongos mongo --
configdb configRS/configsvr:27019 --port 27117 --bind_ip_all
```


Comandes de connexió al Mongos (PowerShell)


```text
docker exec -it mongos mongosh --port 27117
```


Mongosh


```text
db.hello().msg
```


### Pàgina 26 del PDF


Pas 7. Incorporació dels tres Shards al clúster
Comandes per incorporar els tres Shards (Mongosh)


```text
sh.addShard("shardRS1/shard1:27018")
sh.addShard("shardRS2/shard2:27018")
sh.addShard("shardRS3/shard3:27018")
```


Comandes per comprovar les particions (Mongosh)


```text
db.adminCommand({ listShards: 1 }).shards.map(s => ({
  nom: s._id,
```


host: s.host


```text
}))
```


### Pàgina 27 del PDF


Mitjançant la comanda sh.addShard() incorporem els tres conjunts de rèpliques al clúster de
MongoDB. Posteriorment, utilitzem la comanda listShards per comprovar que les tres particions
s'han registrat correctament i estan disponibles per distribuir les dades.
Un cop creat, es demana:
A. Particionar les dades pel nom de la ciutat.
Habilitem el particionament de la base de dades iabd mitjançant la comanda


```text
sh.enableSharding(). A continuació, creem la col·lecció ciutats i un índex
```


ascendent sobre el camp name. Finalment, configurem el nom de la ciutat
com a clau de particionament mitjançant la comanda sh.shardCollection(),
permetent distribuir les dades per rangs alfabètics entre els diferents Shards
del clúster.
Comandes per particionar les dades (Mongosh)


```text
sh.enableSharding("iabd")
use iabd
db.createCollection("ciutats")
db.ciutats.createIndex({ name: 1 })
sh.shardCollection("iabd.ciutats", { name: 1 })
```


### Pàgina 28 del PDF


B. Un cop carregades les dades, obtindreu l'estat del sharding .


### Pàgina 30 del PDF


Una vegada importats els 99.838 documents del fitxer 1000cities.json,
consultem l'estat del particionament mitjançant la comanda sh.status().
També utilitzem el mètode getShardDistribution() per comprovar la
distribució dels documents entre els diferents Shards.
Observem que el 100% dels documents es troben emmagatzemats al
shardRS2, en un únic chunk. Per aquest motiu, a l'apartat següent forçarem
manualment la divisió dels chunks i la seva distribució entre les particions del
clúster.
Comandes d'importació de les ciutats (PowerShell)


```text
docker cp .\1000cities.json mongos:/tmp/1000cities.json
docker exec mongos ls -lh /tmp/1000cities.json
docker exec -it mongos mongoimport --uri "mongodb://
localhost:27117" -d iabd -c ciutats --legacy --file /tmp/
1000cities.json
```


### Pàgina 31 del PDF


Comandes de connexió al Mongos (PowerShell)


```text
docker exec -it mongos mongosh --port 27117
```


Comandes per obtenir l'estat del sharding (Mongosh)


```text
use iabd
db.ciutats.countDocuments()
sh.status()
db.ciutats.getShardDistribution()
```


### Pàgina 32 del PDF


C. Si les dades no estan particionades, forçar-ne l'split .


### Pàgina 33 del PDF


Forcem manualment la divisió dels chunks mitjançant la comanda sh.splitAt(),
establint les lletres H i P com a punts de separació. Posteriorment, utilitzem


```text
sh.moveChunk() per migrar un dels chunks a una altra partició. Finalment,
```


comprovem que la col·lecció està dividida en tres chunks distribuïts entre dos
dels tres Shards disponibles.


### Pàgina 34 del PDF


Comandes per forçar l'split (Mongosh)


```text
sh.splitAt("iabd.ciutats", { name: "H" })
sh.splitAt("iabd.ciutats", { name: "P" })
sh.moveChunk("iabd.ciutats", { name: "P" }, "shardRS3")
db.ciutats.getShardDistribution()
```


D. Després, buidar la col·lecció i tornar a importar les dades. Un cop importats,
obtenir de nou l'estat del sharding.
Sortida simplificada de l'estat final del sharding (sh.status())
[direct: mongos] iabd> sh.status()
shards
[
{ _id: 'shardRS1', host: 'shardRS1/shard1:27018' },
{ _id: 'shardRS2', host: 'shardRS2/shard2:27018' },


### Pàgina 35 del PDF


{ _id: 'shardRS3', host: 'shardRS3/shard3:27018' }
]
---
balancer
{
'Currently enabled': 'yes',
'Currently running': 'no',
'Failed balancer rounds in last 5 attempts': 0,
'Migration Results for the last 24 hours': { '1': 'Success' }


```text
}
```


---
shardedDataDistribution
[
{
ns: 'iabd.ciutats',
shards: [
{
shardName: 'shardRS3',
numOrphanedDocs: 0,
numOwnedDocuments: 36930


```text
      },
      {
```


shardName: 'shardRS2',


### Pàgina 36 del PDF


numOrphanedDocs: 36930,
numOwnedDocuments: 62908


```text
      }
    ]
  }
]
```


---
databases
[
{
database: {
_id: 'iabd',
primary: 'shardRS2'


```text
    },
```


collections: {
'iabd.ciutats': {
shardKey: { name: 1 },
unique: false,
balancing: true,
allowMigrations: true,
chunkMetadata: [
{ shard: 'shardRS2', nChunks: 2 },
{ shard: 'shardRS3', nChunks: 1 }
],
chunks: [


### Pàgina 37 del PDF


{ min: { name: MinKey() }, max: { name: 'H' }, 'on shard': 'shardRS2' },
{ min: { name: 'H' }, max: { name: 'P' }, 'on shard': 'shardRS2' },
{ min: { name: 'P' }, max: { name: MaxKey() }, 'on shard': 'shardRS3' }
]


```text
      }
    }
  }
]
```


### Pàgina 38 del PDF


Eliminem tots els documents de la col·lecció ciutats mitjançant la comanda
deleteMany({}), mantenint la configuració del particionament.


### Pàgina 39 del PDF


Posteriorment, tornem a importar els 99.838 documents del fitxer
1000cities.json amb l'eina mongoimport.
Finalment, consultem l'estat del sharding i comprovem que es mantenen els
tres chunks distribuïts entre els Shards 2 i 3. També observem la presència de
36.930 documents orfes al Shard 2, conseqüència de la migració anterior dels
chunks i pendents de neteja automàtica per part de MongoDB.
1. Comandes per buidar la col·lecció (Mongosh)


```text
db.ciutats.deleteMany({})
db.ciutats.countDocuments()
```


2. Comandes per tornar a importar les dades (PowerShell)


```text
docker exec -it mongos mongoimport --uri "mongodb://
localhost:27117" -d iabd -c ciutats --legacy --file /tmp/
1000cities.json
```


3. Comandes de connexió al Mongos (PowerShell)


```text
docker exec -it mongos mongosh --port 27117
```


4. Comandes per obtenir l'estat final del sharding (Mongosh)


```text
use iabd
db.ciutats.countDocuments()
sh.status()
db.ciutats.getShardDistribution()
```


Adjunta un document amb els scripts de creació, les ordres emprades i les sortides generades.

