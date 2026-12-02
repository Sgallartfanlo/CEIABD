# Columnes amples — Cassandra

> M5074 · Sistemes de Big Data · NoSQL  

## Com utilitzar aquests apunts

La primera part és una guia complementària amb explicacions i exemples didàctics. La segona conserva el desenvolupament del PDF, ordenat per pàgines i blocs de contingut, incloent-hi les consultes i els resultats textuals disponibles. Els resultats del material són exemples, no mesures noves. Les credencials de connexió s’han substituït per marcadors quan s’han detectat.

## Guia d'estudi ampliada

Cassandra combina particions ordenades i arquitectura sense mestre. La clau de partició determina on es guarden les dades; la clau d'agrupació determina l'ordre dins de la partició. No és un format columnar analític com Parquet. El disseny parteix de les consultes previstes.

```sql
CREATE KEYSPACE IF NOT EXISTS iabd WITH replication = {'class':'SimpleStrategy','replication_factor':1};
CREATE TABLE IF NOT EXISTS iabd.lectures (
  sensor_id text, dia date, instant timestamp, temperatura double,
  PRIMARY KEY ((sensor_id,dia),instant)
) WITH CLUSTERING ORDER BY (instant DESC);
INSERT INTO iabd.lectures (sensor_id,dia,instant,temperatura)
VALUES ('S042','2026-11-18','2026-11-18T10:00:00Z',14.2);
SELECT * FROM iabd.lectures WHERE sensor_id='S042' AND dia='2026-11-18' LIMIT 10;
```

Exemple de laboratori d'un sol node; en producció es prefereix NetworkTopologyStrategy i replicació adequada. Si un sensor genera una lectura cada 10 segons, en un dia produeix 8.640 files. Agrupar per dia limita el creixement de la partició. 20.000 sensors generen 172,8 milions de lectures diàries.

Camí d'escriptura: commit log, memtable, flush a SSTable, compaction. Les lectures poden consultar diverses SSTables i reconciliar versions; els filtres Bloom permeten descartar fitxers que segurament no contenen la clau buscada (un negatiu és concloent). Amb RF=3 i QUORUM, es requereixen dues rèpliques per operació. PACELC afegeix el compromís latència/consistència quan no hi ha partició.

### Repàs resolt

- `ALLOW FILTERING`? Pot comportar exploracions costoses; és preferible adaptar el model.
- Upsert? INSERT pot crear o actualitzar la fila de la mateixa clau.
- TTL? Caducitat de dades; pot generar tombstones.
- LWT? Operacions condicionals amb cost de coordinació més alt.

---

## Desenvolupament del material original

### Pàgina 2 — Objectius

Distingir una base de dades de columnes amples d'un format columnar

Raonar amb ACID vs BASE, el teorema CAP i PACELC

Explicar l'arquitectura de Cassandra: anell, tokens, replicació i consistència

Entendre per què escriu tan de pressa (arbre LSM)

Dissenyar taules a partir de les consultes: claus de partició i d'agrupació

Escriure CQL i evitar ALLOW FILTERING

### Pàgina 3 — Què són les columnes amples?

**Escriptura massiva i distribuïda, sense punt únic de fallada**

### Pàgina 4 — On som: les famílies NoSQL

Documents

MongoDB

Unitat: Document

JSON/BSON

Ús: ja vist al Bloc 3

Clau-valor

Redis, Valkey

Unitat: clau → valor

Ús: memòria cau, sessions

Columnes amples

Cassandra, HBase

Unitat: particions ordenades

Ús: IoT, historials

AVUI

Grafs

Neo4j

Unitat: nodes i relacions

Ús: xarxes, frau

NoSQL = «Not only SQL»: no és una tecnologia, sinó famílies diferents, cadascuna bona en un patró d'accés.

Pregunta guia: quina consulta he de respondre, amb quina latència i amb quin volum? El patró d'accés tria el motor.

### Pàgina 5 — Columnes amples ≠ format columnar

Columnes amples (Cassandra)

Partició S042 · 2026-11-18

```text
10:00:20 · 14,2 °C · 81 %
```

```text
10:00:10 · 14,1 °C · 81 %
```

```text
10:00:00 · 14,1 °C · 82 %
```

Partició S042 · 2026-11-17

```text
23:59:50 · 9,8 °C · 90 %
```

```text
23:59:40 · 9,8 °C · 90 %
```

```text
23:59:30 · 9,9 °C · 89 %
```

Format columnar (Parquet, Redshift)

```text
instant
temperatura
humitat
```

Cada columna, contigua al disc

Columnes amples: llegir i escriure per clau a gran escala (operacional).

Columnar: sumar o fer mitjanes sobre milions de files llegint poques columnes (analític).

### Pàgina 6 — D'on ve: Bigtable, Dynamo i Cassandra

Google Bigtable

model de dades

Amazon Dynamo

arquitectura sense mestre

Cassandra a Facebook

s'allibera com a codi obert

Apache Cassandra

projecte de primer nivell

Cassandra 5.0

índexs SAI, cerca vectorial

```text
Motor
Basat en
Arquitectura
Qui el fa servir
```

```text
Apache Cassandra
Bigtable + Dynamo
Sense mestre
Netflix, Apple, Uber
```

```text
ScyllaDB
Compatible amb Cassandra (C++)
Sense mestre
Discord
```

```text
Apache HBase
Bigtable sobre HDFS
Amb mestre
Clústers Hadoop
```

Idea clau: model de dades de Bigtable + distribució sense mestre de Dynamo = Cassandra.

### Pàgina 7 — Quan té sentit? Les xifres del nostre cas

**8.640**

lectures/dia d'un sensor (86.400 s ÷ 10) 172,8 M

```text
lectures/dia de 20.000 sensors
≈ 63.000 M
```

lectures/any

Encaix ✓

- 
Moltíssimes escriptures, sovint més que lectures
- 
Consultes per clau coneguda (sensor, usuari, dia)
- 
Cal funcionar encara que caigui un servidor
- 
Dades repartidas en diversos centres de dades

No encaix ✗

- 
Consultes ad hoc i JOIN → relacional
- 
Agregacions sobre tot → DW / Parquet
- 
Transaccions entre files → relacional
- 
Poques dades (un sol servidor n'hi ha prou)

Casos típics: IoT i telemetria, missatgeria, historials d'activitat, catàlegs de productes a escala global.

### Pàgina 8 — Sistemes distribuïts

**ACID, BASE, CAP i PACELC**

### Pàgina 9 — ACID vs BASE

ACID — relacionals, Neo4j

```text
A
Atomicity
tot o res
```

```text
C
Consistency
regles sempre complertes
```

```text
I
Isolation
transaccions aïllades
```

```text
D
Durability
el que es confirma no es perd
```

BASE — Cassandra, DynamoDB

```text
BA
Basically Available
sempre respon
```

```text
S
Soft state
l'estat canvia mentre es sincronitza
```

```text
E
Eventual consistency
les rèpliques acaben convergint
```

Exemple: un «m'agrada» que apareix 2 segons tard és acceptable (BASE); un pagament duplicat, no (ACID).

### Pàgina 10 — El teorema CAP

**C**

```text
A
P
```

En partició (P):

tria C o A

C — Consistència

Tota lectura retorna l'última escriptura (o un error).

A — Disponibilitat

Tota petició rep resposta, encara que no sigui la més recent.

P — Tolerància a particions

El sistema continua funcionant tot i perdre missatges entre nodes.

Classificació: CP → HBase, MongoDB (per defecte) · AP → Cassandra, DynamoDB.

Atenció: «tria 2 de 3» és una simplificació: P sempre hi és; la tria real és C o A durant la partició.

### Pàgina 11 — PACELC: i quan tot funciona?

Hi ha partició?

Sí → A o C

No → L o C

```text
Sistema
PACELC
```

```text
Cassandra (per defecte)
PA / EL
```

```text
DynamoDB
PA / EL
```

```text
HBase
PC / EC
```

```text
Cloud Bigtable
PC / EC
```

La gràcia de Cassandra: la posició es tria a cada consulta amb el nivell de consistència (ONE, QUORUM, ALL).

Ho veurem: amb QUORUM, Cassandra s'acosta a la consistència forta a canvi de més latència.

### Pàgina 12 — Arquitectura de Cassandra

**Un anell de nodes iguals**

### Pàgina 13 — Un anell sense mestre

Coord.

N2

N3

N4

N5

N6

Client

```text
INSERT
sensor S042
```

Verd: les 3 rèpliques de la partició (RF = 3)

Sense punt únic de fallada

Si cau un node, els altres continuen atenent peticions.

Coordinador

El node que rep la petició la reenvia a les rèpliques i n'espera la resposta.

Escala lineal

Doblar els nodes ≈ doblar la capacitat d'escriptura.

### Pàgina 14 — Com sap on va cada fila? Tokens

```text
(S042, 2026-11-18)
Murmur3
token = 4.611.686…
Node 3
```

A

B

C

D

E

F

−2^63 … 2^63−1

Repartiment uniforme

Un bon hash reparteix les claus de manera homogènia: cap node no rep més dades que els altres (si la clau té prou valors diferents).

Nodes virtuals (vnodes)

Cada node físic té diversos trams petits (16 per defecte a Cassandra 4+). Afegir un node reparteix la càrrega entre tots.

### Pàgina 15 — Replicació: factor i estratègia

Proves (un sol node)

```text
CREATE KEYSPACE agro WITH replication =
{'class': 'SimpleStrategy',
'replication_factor': 1};
```

Producció (dos centres de dades)

```text
CREATE KEYSPACE agro WITH replication =
{'class': 'NetworkTopologyStrategy',
'girona': 3, 'barcelona': 3};
```

CPD girona

```text
Rack 1
còpia
```

```text
Rack 2
còpia
```

```text
Rack 3
còpia
```

CPD barcelona

```text
Rack 1
còpia
```

```text
Rack 2
còpia
```

```text
Rack 3
còpia
```

Resultat: 6 còpies de cada partició; pot caure un rack sencer o fins i tot un centre de dades.

Regla habitual: RF = 3 per centre de dades: permet perdre un node i continuar llegint i escrivint amb QUORUM.

### Pàgina 16 — Nivells de consistència

```text
Nivell
Rèpliques (RF = 3)
Característica
```

```text
ONE
Ràpid, pot llegir antic
```

```text
QUORUM
2 (majoria)
Equilibri habitual
```

```text
ALL
Si cau un node, falla
```

```text
LOCAL_QUORUM
majoria del CPD local
Multiregió
```

A cqlsh

```text
CONSISTENCY QUORUM;
SELECT * FROM lectures_per_sensor WHERE …;
```

```text
W=QUORUM, R=QUORUM
```

```text
2 + 2 = 4 > 3
Consistència forta
```

```text
W=ONE, R=ONE
```

```text
1 + 1 = 2 ≤ 3
Eventual, més ràpid
```

```text
W=ALL, R=ONE
```

```text
3 + 1 = 4 > 3
Forta, però escriure falla si cau
un node
```

Si una rèplica estava caiguda: en tornar, s'actualitza amb hinted handoff, read repair i nodetool repair.

Recomanació: LOCAL_QUORUM per a escriptures i lectures en la majoria d'aplicacions.

### Pàgina 17 — Per què escriu tan de pressa: el camí d'escriptura

Commit log

Escriptura seqüencial al

disc (durabilitat)

Memtable

A memòria i ordenada per

clau

SSTable

Fitxer immutable en bolcar

la memtable

Compactació

Fusiona SSTables i elimina

versions velles

Per què «LSM» és ràpid

Afegir al final d'un fitxer és molt més ràpid que buscar i reescriure una posició concreta del disc.

Els esborrats també s'escriuen

DELETE escriu una marca (tombstone) que la compactació elimina passats 10 dies (gc_grace_seconds).

Conseqüència: cada node pot absorbir milers d'escriptures per segon, i n'hi ha prou d'afegir nodes per absorbir-ne més.

### Pàgina 18 — I llegir? El camí de lectura

```text
SELECT …
Memtable
SSTable 1
```

Bloom: no

SSTable 2

Bloom: potser → llegir

SSTable 3

Bloom: no

Fusionar versions: guanya la de timestamp més recent

Filtre de Bloom

Estructura probabilística: pot dir «potser», però mai s'equivoca dient «no».

Last write wins

```text
Cada valor porta un timestamp; en cas
de conflicte, guanya el més nou.
```

Compte amb els tombstones

```text
Molts esborrats en una partició fan les
lectures lentes.
```

### Pàgina 19 — Model de dades i CQL

**Primer les consultes, després les taules**

### Pàgina 20 — Anatomia de la clau primària

```text
PRIMARY KEY ( (sensor_id, dia) , instant )
```

Clau de partició: (sensor_id, dia)

- 
Hash → token → node
- 
Totes les files amb el mateix valor viuen juntes
- 
A les consultes cal donar-la sencera (=)

Columna d'agrupació: instant

- 
Ordena les files dins la partició
- 
Permet rangs: instant >= … AND instant < …
- 
CLUSTERING ORDER BY (instant DESC)

### Pàgina 21 — El mateix, en una taula CQL

```text
CREATE TABLE
```

```text
CREATE TABLE lectures_per_sensor (
sensor_id   text,
dia         date,
instant     timestamp,
temperatura float,
humitat     float,
PRIMARY KEY ((sensor_id, dia), instant)
) WITH CLUSTERING ORDER BY (instant DESC);
```

Partició (S042, 2026-11-18) → node 3

```text
10:00:20 · 14,2 °C · 81 %
```

```text
10:00:10 · 14,1 °C · 81 %
```

```text
10:00:00 · 14,1 °C · 82 %
```

Partició (S042, 2026-11-17) → node 5

```text
23:59:50 · 9,8 °C · 90 %
```

```text
23:59:40 · 9,8 °C · 90 %
```

```text
…
```

```text
Concepte Cassandra
Keyspace
Taula
Partició
Fila
```

```text
Equivalent aproximat
Base de dades + replicació
Taula (sense JOIN ni FK)
Grup de files juntes en uns
nodes
```

```text
Fila ordenada dins la
partició
```

### Pàgina 22 — Modelatge orientat a consultes

Relacional

```text
Entitats
Taules normalitzades
Consultes amb JOIN
```

Cassandra

```text
Consultes
1 taula per consulta
Dades duplicades
```

```text
Cada consulta llegeix una sola partició
o molt poques
```

Particions acotades ~100 MB i ~100.000 files com a màxim recomanat

Repartiment uniforme una clau amb pocs valors (pais) crea particions calentes

### Pàgina 23 — Exemple: tres consultes, tres taules

Q1 · lectures d'un sensor i dia

```text
PRIMARY KEY (
(sensor_id, dia),
instant)
CLUSTERING ORDER BY
(instant DESC)
```

Q2 · última lectura per finca

```text
PRIMARY KEY (
(finca_id),
sensor_id)
-- l'upsert sobreescriu:
-- sempre la més nova
```

Q3 · alertes de bateria

```text
PRIMARY KEY (
(finca_id, dia),
instant, sensor_id)
-- només si bateria < 15
```

```text
Nova lectura
→ Q1
→ Q2
→ Q3 (si bateria < 15)
```

Duplicar és normal: el disc és barat; una consulta que ha de visitar molts nodes és cara.

Pregunta per a l'alumnat: per què la clau de Q1 no pot ser només sensor_id? (pista: 3,15 milions de files/any)

### Pàgina 24 — Mida de la partició: buckets temporals

```text
Clau de partició
Files per partició
Al cap d'1 any
Valoració
```

(sensor_id)
8.640 cada dia
3,15 milions i creixent
✗ Partició sense límit

```text
(sensor_id, mes)
≈ 259.000
Fixa
△ Massa gran
```

(sensor_id, dia)
8.640
Fixa
✓ Acotada

(finca_id)
milers de sensors × lectures
Enorme
✗ Partició calenta

Com triar el bucket

Volum per entitat i unitat de temps × mida de fila < ~100 MB. Si encara és massa, bucket d'hora.

Cost del bucket

Una consulta d'una setmana ha de llegir 7 particions (7 consultes o un IN).

### Pàgina 25 — CQL: s'assembla a SQL, però no ho és

Correcte: partició sencera + rang

```text
SELECT instant, temperatura
FROM lectures_per_sensor
WHERE sensor_id = 'S042' AND dia = '2026-11-18'
AND instant >= '2026-11-18 08:00';
```

Error: sense clau de partició

```text
SELECT * FROM lectures_per_sensor
WHERE temperatura > 30;
-- InvalidRequest: … use ALLOW FILTERING
```

ALLOW FILTERING: per què no

- 
Llegeix totes les particions de tots els nodes
- 
Funciona amb poques dades… i col·lapsa a producció
- 
Solució: crear una altra taula pensada per a la consulta

```text
SQL
CQL
```

```text
JOIN, subconsultes
No existeixen
```

```text
GROUP BY lliure
Només dins la partició
```

```text
INSERT duplicat → error
INSERT = upsert
```

```text
Índexs secundaris
SAI (Cassandra 5), amb mesura
```

Si una consulta nova no encaixa: nova taula, índex SAI amb filtre de partició, o anàlisi fora de línia (Spark, Parquet).

### Pàgina 26 — Upserts, TTL i transaccions lleugeres

Upsert

```text
INSERT INTO ultima_lectura
(finca_id, sensor_id, temp)
VALUES ('F01','S042',14.2);
-- si existeix: sobreescriu
```

TTL de 90 dies

```text
INSERT INTO lectures_per_sensor
(…) VALUES (…)
USING TTL 7776000;
-- o default_time_to_live
```

Transacció lleugera

```text
INSERT INTO usuaris
(email, nom)
VALUES ('a@b.cat','Aina')
IF NOT EXISTS;
```

**90 dies**

= 7.776.000 segons

Per a l'activitat AC5074/03/10

Les lectures en brut només es guarden 90 dies: amb default_time_to_live a la taula no cal cap procés d'esborrat. La compactació elimina les dades caducades.

### Pàgina 27 — Provar Cassandra amb Docker

Arrencar i connectar

```text
docker run -d --name cassandra-nom -p 9042:9042 \
-e MAX_HEAP_SIZE=512M -e HEAP_NEWSIZE=128M \
cassandra:5.0
```

```text
docker exec -it cassandra-nom nodetool status
docker exec -it cassandra-nom cqlsh
```

Primeres ordres a cqlsh

```text
CREATE KEYSPACE IF NOT EXISTS agro WITH replication =
{'class':'SimpleStrategy','replication_factor':1};
USE agro;
DESCRIBE TABLES;
```

nodetool status

```text
UN = Up/Normal (llest)
UJ = Up/Joining (arrencant)
DN = Down
```

Sense Docker?

DataStax Astra DB ofereix Cassandra gestionat amb un nivell gratuït.

### Pàgina 28 — Ecosistema

**HBase, ScyllaDB i Bigtable**

### Pàgina 29 — Cassandra vs HBase vs ScyllaDB

```text
Cassandra
HBase
ScyllaDB
Cloud Bigtable
```

```text
Arquitectura
Sense mestre
Mestre + RegionServers
Sense mestre
Gestionat
```

```text
CAP
AP (configurable)
CP
AP (configurable)
CP
```

```text
Emmagatzematge
Disc local
HDFS
Disc local
Google (Colossus)
```

```text
Llenguatge
CQL
API Java, Phoenix (SQL)
CQL
API, HBase API
```

```text
Punt fort
Multiregió
Ecosistema Hadoop
Rendiment per node
Sense gestió
```

Família columnes amples: agrupen columnes en famílies (HBase) o particions (Cassandra); totes pensades per a escriptura massiva.

Al curs: l'ecosistema Hadoop (HDFS, HBase, Spark) es treballa al mòdul 5075.

### Pàgina 30 — Activitat

**AC5074/03/10**

### Pàgina 31 — AC5074/03/10 — Sensors agrícoles de la Selva

```text
Consulta
Què demana
```

Q1 Lectures d'un sensor en un dia (més recent primer)

Q2 Última lectura de cada sensor d'una finca

Q3 Alertes de bateria < 15 % d'una finca, per dia

Càlculs lectures/dia i /any; per què no només sensor_id

```text
Disseny
una taula CQL per consulta
```

```text
Implementació
Docker, keyspace agro, dades de prova
```

```text
ALLOW FILTERING
provocar l'error i proposar una solució
```

```text
TTL
conservar 90 dies sense esborrar
```

Lliurament: fitxer .cql comentat (DDL, insercions i consultes) + document breu amb els càlculs.

Pista

Q2 té una partició per finca i una fila per sensor: l'upsert fa la resta.

### Pàgina 32 — Punts clau

Columnes amples ≠ columnar Particions de files ordenades per a escriptura massiva, no analítica

CAP i PACELC Cassandra és AP/EL, però la consistència es tria a cada consulta (W + R > RF)

Anell sense mestre Tokens Murmur3, replicació per racks i CPD, sense punt únic de fallada

LSM Commit log + memtable + SSTables: escriure és seqüencial i barat

Modelatge Primer les consultes; una taula per consulta; particions acotades; mai ALLOW FILTERING

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
