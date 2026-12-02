# Bases de dades de grafs — Neo4j

> M5074 · Sistemes de Big Data · NoSQL  

## Com utilitzar aquests apunts

La primera part és una guia complementària amb explicacions i exemples didàctics. La segona conserva el desenvolupament del PDF, ordenat per pàgines i blocs de contingut, incloent-hi les consultes i els resultats textuals disponibles. Els resultats del material són exemples, no mesures noves. Les credencials de connexió s’han substituït per marcadors quan s’han detectat.

## Guia d'estudi ampliada

Un graf de propietats conté nodes, etiquetes, relacions dirigides i propietats. És adequat quan les consultes recorren connexions de profunditat variable. La cerca inicial pot fer servir un índex; seguir relacions evita alguns joins repetits, però el cost total depèn de quants nodes i arestes es visiten.

```cypher
MERGE (a:Client {id:'C001'}) SET a.nom='Aina'
MERGE (b:Client {id:'C002'}) SET b.nom='Pau'
MERGE (p:Producte {id:'P010'}) SET p.nom='Teclat'
MERGE (a)-[:SEGUEIX]->(b)
MERGE (b)-[:HA_COMPRAT]->(p);
MATCH (a:Client {id:'C001'})-[:SEGUEIX*1..3]->(b:Client)
RETURN DISTINCT b.nom;
MATCH (a:Client {id:'C001'})-[:SEGUEIX]->(b)-[:HA_COMPRAT]->(p:Producte)
WHERE NOT (a)-[:HA_COMPRAT]->(p)
RETURN p.nom, count(DISTINCT b) AS puntuacio ORDER BY puntuacio DESC;
```

| SQL | Cypher |
|---|---|
| SELECT | RETURN |
| FROM / JOIN | MATCH (patró) |
| WHERE | WHERE |
| GROUP BY | Expressions no agregades de RETURN / WITH |
| ORDER BY | ORDER BY |

`CREATE` crea sempre; `MERGE` cerca el patró o el crea si no existeix. Per garantir unicitat sota concurrència cal una restricció. Una taula pont pot convertir-se en relació amb propietats. `WITH` delimita variables entre fases. `LOAD CSV` permet importar dades; cal tenir en compte l'accés al fitxer des del servidor.

### Repàs resolt

- Per què un graf per detectar frau? Permet trobar comptes connectats per dispositius compartits, que són indicis, no proves.
- Camí més curt? Minimitza salts si no es defineixen pesos.
- Quan no escollir-lo? Agregacions massives sense relacions, CRUD senzill o consultes principalment per clau.

---

## Desenvolupament del material original

### Pàgina 2 — Objectius

- 
Reconèixer quan les dades són «connectades» i un graf és millor que SQL
- 
Entendre el model de graf de propietats: nodes, etiquetes, relacions i propietats
- 
Transformar un model relacional en un model de graf i justificar-ne les
decisions
- 
Crear una instància de Neo4j AuraDB Free i fer-ne servir les eines
- 
Escriure consultes Cypher: crear, consultar, agregar, camins i càrrega de CSV
- 
Aplicar els grafs a recomanacions i detecció de frau (PR507410)

### Pàgina 3 — Per què grafs?

**Quan el valor és a les relacions**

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

Grafs

Neo4j

Unitat: nodes i relacions

Ús: xarxes, frau

AVUI

NoSQL = «Not only SQL»: no és una tecnologia, sinó famílies diferents, cadascuna bona en un patró d'accés.

Pregunta guia: quina consulta he de respondre, amb quina latència i amb quin volum? El patró d'accés tria el motor.

### Pàgina 5 — Dades connectades: on apareixen?

Xarxes socials

```text
Qui segueix qui? Amics d'amics,
influència, comunitats.
```

Recomanacions

```text
«Clients com tu també han comprat…»
(Amazon, Netflix, Spotify).
```

Detecció de frau

```text
Comptes que comparteixen telèfon,
targeta o dispositiu.
```

Rutes i logística

```text
Camí més curt entre parades,
connexions de transport.
```

Infraestructures

```text
Si cau aquest commutador, quins serveis
deixen de funcionar?
```

Grafs de coneixement

Conceptes i entitats connectats; base de GraphRAG per a IA.

Pregunta clau: si la consulta parla de «connectats amb», «a N salts de» o «el camí entre», probablement és un problema de grafs.

### Pàgina 6 — El problema en SQL: un JOIN per salt

```text
origen
desti
```

```text
C001
C002
```

```text
C002
C007
```

```text
C007
C013
```

```text
C001
C014
```

Taula segueix

Clients a exactament 3 salts de C001

```text
SELECT DISTINCT s3.desti
FROM segueix s1
JOIN segueix s2 ON s2.origen = s1.desti   -- 2n salt
JOIN segueix s3 ON s3.origen = s2.desti   -- 3r salt
WHERE s1.origen = 'C001';
-- I si volem de 1 a 5 salts? → CTE recursiva
```

**1 salt**

0 JOIN

**2 salts**

1 JOIN

**3 salts**

2 JOIN

**N salts**

CTE recursiva

Cost: cada JOIN fa cerques d'índex sobre una taula que pot tenir milions de files; el cost creix amb la mida total de les dades.

### Pàgina 7 — La idea clau: adjacència sense índex

Relacional: buscar a l'índex

```text
C001
Índex B-Tree
```

```text
C000…C099
```

```text
C100…C199
```

```text
…
```

```text
C900…C999
```

files de segueix

Cada salt = una nova cerca: O(log N)

Graf: seguir el punter

Aina

Pau

Marc

Laia

Cada salt = seguir un punter: O(1)

Index-free adjacency: cada node guarda referències directes a les seves relacions al disc.

Conseqüència: una consulta de 3 salts triga el mateix amb 1.000 o amb 10 milions de clients si visita els mateixos nodes.

### Pàgina 8 — El model de graf de propietats

**Nodes, etiquetes, relacions i propietats**

### Pàgina 9 — Els quatre elements

Client

Aina

Client

Pau

Producte

Teclat

Categoria

```text
:SEGUEIX
```

```text
:HA_COMPRAT
{valoracio: 5}
```

```text
:HA_COMPRAT
```

```text
:PERTANY_A
```

Node

una entitat concreta: l'Aina, el teclat

Etiqueta

el tipus del node (:Client); en pot tenir diverses (:Client:VIP)

Relació

connexió dirigida amb un sol tipus (:SEGUEIX)

Propietat

parella clau-valor a nodes i relacions ({valoracio: 5})

### Pàgina 10 — De taules a graf

clients

```text
client_id
PK
```

nom

ciutat

compres

```text
client_id
FK
```

```text
producte_id
FK
```

valoracio

productes

```text
producte_id
PK
```

nom

preu

:Client

:Producte

:Ciutat

```text
:HA_COMPRAT
{valoracio}
```

```text
:VIU_A
```

```text
Fila d'entitat
→ node amb etiqueta
```

```text
Clau forana
→ relació
```

```text
Taula pont
→ relació amb propietats
```

```text
Valor repetit i consultat
→ node propi (ciutat)
```

### Pàgina 11 — Decisions de modelatge

Node o propietat?

- 
ciutat com a propietat: només per mostrar-la
- 
ciutat com a node: «clients de la mateixa ciutat», «què es
compra a Blanes»
- 
Si es fa servir per connectar, és un node

Relació o node?

- 
Compra d'1 producte: relació HA_COMPRAT
- 
Comanda amb diversos productes, pagament i enviament:
node :Comanda
- 
Si té vida pròpia, és un node

Direcció de la relació

Tria la que es llegeix natural: (Client)-[:HA_COMPRAT]->(Producte). Es pot consultar en qualsevol direcció; no cal crear la relació inversa.

Errors habituals

- 
Guardar llistes d'ids com a propietat (pensament relacional)
- 
Relacions genèriques (:RELACIONAT_AMB)
- 
Un supernode amb milions de relacions

Eina: dibuixa el model abans de carregar dades amb Arrows.app (gratuïta, de Neo4j).

### Pàgina 12 — Neo4j i AuraDB Free

**Un servidor de grafs al núvol, sense instal·lar res**

### Pàgina 13 — Les maneres de fer servir Neo4j

```text
Opció
On s'executa
Cost
Quan fer-la servir
```

```text
AuraDB Free
Núvol de Neo4j
Gratuït (amb límits)
Classe i pràctica PR507410
```

```text
AuraDB Professional / Enterprise
Núvol de Neo4j
De pagament
Producció gestionada
```

```text
Docker (neo4j:5.26-community)
El teu ordinador
Gratuït
Treballar sense connexió, proves
```

```text
Neo4j Desktop
El teu ordinador
Gratuït
Provar connectors com GDS
```

```text
Community / Enterprise Server
Servidor propi
Lliure / llicència
Instal·lació a l'empresa
```

Alternativa local amb Docker (navegador a http://localhost:7474, protocol Bolt al 7687)

```text
docker run -d --name neo4j-nom -p 7474:7474 -p 7687:7687 -e NEO4J_AUTH=neo4j/canviaaixo123 neo4j:5.26-community
```

Estàndard: Cypher és la base de GQL (ISO/IEC 39075:2024), el primer estàndard ISO de consultes de grafs.

### Pàgina 14 — Neo4j AuraDB Free

**200.000**

```text
nodes màxims
400.000
```

```text
relacions màximes
3 dies
```

sense activitat → pausa

console.neo4j.io →

registre

Create instance →

AuraDB Free

Descarrega les

credencials

Espera l'estat Running

Connect → Query

URI de connexió: neo4j+s://xxxxxxxx.databases.neo4j.io (el «+s» vol dir connexió xifrada).

Credencials: mai en un repositori públic ni en una captura de l'informe. Si es filtren, esborra la instància i crea'n una altra.

### Pàgina 15 — Les eines de la consola d'Aura

**Q**

Query

Consola Cypher. Si retornes nodes o

camins, veus el graf; si retornes

propietats, una taula.

**E**

Explore

Visualització interactiva: cercar un node,

expandir-ne les relacions, acolorir per

etiqueta.

**I**

Import

Carrega CSV locals amb un assistent

gràfic: defineixes nodes i relacions

arrossegant.

Retorna un graf

```text
MATCH p = (c:Client)-[:SEGUEIX]->()
RETURN p LIMIT 25;
```

Retorna una taula

```text
MATCH (c:Client)
RETURN c.nom, c.ciutat LIMIT 25;
```

Consell: posa sempre LIMIT quan exploris: dibuixar milers de nodes bloqueja el navegador.

### Pàgina 16 — Cypher pas a pas

**Dibuixar el patró que busquem**

### Pàgina 17 — Llegir patrons: art ASCII

```text
(c:Client)
un node c amb l'etiqueta Client
```

```text
(c:Client {ciutat: 'Blanes'})
un client de Blanes
```

```text
(a)-[:SEGUEIX]->(b)
a segueix b (amb direcció)
```

```text
(a)-[:SEGUEIX]-(b)
a i b connectats, en qualsevol direcció
```

```text
(c)-[r:HA_COMPRAT]->(p)
c ha comprat p; r és la relació (té propietats)
```

```text
(a)-[:SEGUEIX*1..3]->(b)
b és a 1, 2 o 3 salts d'a
```

```text
(a)-->(b)<--(c)
a i c apunten al mateix node b
```

Recorda: parèntesis = nodes (cercles) · claudàtors = relacions · fletxa = direcció · {…} = propietats.

### Pàgina 18 — Crear dades: CREATE vs MERGE

CREATE: crea sempre

```text
CREATE (a:Client {client_id:'C001', nom:'Aina'})
CREATE (t:Producte {producte_id:'P010',
nom:'Teclat', preu:89.90})
CREATE (a)-[:HA_COMPRAT {valoracio:5}]->(t);
```

MERGE: crea si no existeix

```text
MERGE (a:Client {client_id:'C001'})
SET a.nom = 'Aina'
MERGE (t:Producte {producte_id:'P010'})
MERGE (a)-[:HA_COMPRAT]->(t);
```

```text
Execució
Amb CREATE
Amb MERGE
```

```text
1a execució
1 client
1 client
```

```text
2a execució
2 clients ✗
1 client ✓
```

```text
3a execució
3 clients ✗
1 client ✓
```

Compte amb MERGE de patrons

```text
MERGE (a)-[:R]->(b:X {...}) busca TOT el patró; si no el
troba, el crea sencer (b inclòs, encara que ja existís). Fes
MERGE dels nodes per separat i després de la relació.
```

Bona pràctica: MERGE només sobre l'identificador i SET per a la resta de propietats.

### Pàgina 19 — Consultar: MATCH, WHERE i RETURN

Consulta

```text
MATCH (c:Client)-[:VIU_A]->(ci:Ciutat)
WHERE ci.nom IN ['Blanes', 'Calella']
RETURN ci.nom AS ciutat, count(c) AS clients
ORDER BY clients DESC;
```

```text
ciutat
clients
```

Blanes

Calella

Patró negatiu: qui no ha comprat res?

```text
MATCH (c:Client)
WHERE NOT (c)-[:HA_COMPRAT]->()
RETURN c.nom;
```

Filtrar dins o fora del patró

- 
{nom:'Aina'} dins del patró: igualtat simple
- 
WHERE per a <, >, IN, STARTS WITH, CONTAINS, =~
(regex)
- 
WHERE també pot contenir patrons: NOT (a)-->(b)

Àlies: AS posa nom a les columnes de sortida, com en SQL.

### Pàgina 20 — Agregar sense GROUP BY i encadenar amb WITH

Agrupació implícita

```text
MATCH (c:Client)-[r:HA_COMPRAT]->(p:Producte)
RETURN p.nom,                     // clau
count(c) AS compradors,    // agregat
round(avg(r.valoracio), 2)
ORDER BY compradors DESC LIMIT 3;
```

```text
p.nom
compradors
```

Switch 8 ports

Router Wi-Fi 7

Càmera de seguretat

WITH: filtrar sobre un agregat (com HAVING)

```text
MATCH (c:Client)-[:HA_COMPRAT]->(p)
WITH c, collect(p.nom) AS productes
WHERE size(productes) >= 8
RETURN c.nom, productes;
```

```text
Funció
Fa
```

```text
count()
compta
```

```text
sum(), avg(), min(), max()
estadístiques
```

```text
collect()
construeix una llista
```

### Pàgina 21 — Camins de longitud variable

Aina

El número indica a quants salts està de l'Aina

Entre 1 i 3 salts

```text
MATCH (:Client {nom:'Aina'})
-[:SEGUEIX*1..3]->(b)
RETURN DISTINCT b.nom;
```

Exactament 2 salts

```text
MATCH (:Client {nom:'Aina'})
-[:SEGUEIX*2]->(b)
RETURN DISTINCT b.nom;
```

```text
*  → qualsevol longitud (perillós)
*..5 → fins a 5 salts
```

### Pàgina 22 — El camí més curt

Menys salts

```text
MATCH p = shortestPath(
(a:Client {client_id:'C001'})
-[:SEGUEIX*..6]-(b:Client {client_id:'C050'}))
RETURN [n IN nodes(p) | n.nom] AS cami,
length(p) AS salts;
```

Menys minuts (suma de costos)

```text
MATCH p = (:Parada {nom:'Blanes'})
-[:CONNECTA*]->(:Parada {nom:'Girona'})
RETURN [n IN nodes(p) | n.nom] AS ruta,
reduce(t = 0, r IN relationships(p)
| t + r.minuts) AS minuts
ORDER BY minuts;
```

### Pàgina 23 — Modificar i esborrar

```text
SET i REMOVE
```

```text
MATCH (c:Client {client_id:'C001'})
SET c.vip = true, c:VIP;
MATCH (c:Client {client_id:'C001'})
REMOVE c.vip;
```

Esborrar una relació

```text
MATCH (:Client {client_id:'C001'})
-[r:SEGUEIX]->(:Client {client_id:'C002'})
DELETE r;
```

DELETE d'un node amb relacions → error

```text
MATCH (c:Client {client_id:'C002'}) DELETE c;
// Cannot delete node<…>, because it still
// has relationships
```

DETACH DELETE → esborra node i relacions

```text
MATCH (c:Client {client_id:'C002'})
DETACH DELETE c;
```

Buidar la base de dades: MATCH (n) DETACH DELETE n;  — només en entorns de proves!

Un truc: abans d'esborrar, executa el mateix MATCH amb RETURN per veure què s'esborrarà.

### Pàgina 24 — Carregar dades: LOAD CSV

Clients i les seves ciutats

```text
LOAD CSV WITH HEADERS FROM
'https://www.asixsapa.cat/m5074/bloc3/
altres_nosql/dades/clients.csv' AS fila
MERGE (c:Client {client_id: fila.client_id})
SET c.nom = fila.nom,
c.data_alta = date(fila.data_alta)
MERGE (ci:Ciutat {nom: fila.ciutat})
MERGE (c)-[:VIU_A]->(ci);
```

```text
Text del CSV
Conversió
```

```text
"89.90"
toFloat()
```

```text
"3"
toInteger()
```

```text
"2025-03-26"
date()
```

```text
"true"
toBoolean()
```

```text
CSV
fila
MERGE node
MERGE relació
```

Ordre: crea primer les restriccions, després els nodes i, al final, les relacions (que fan MATCH dels nodes).

Fitxers grans: CALL { … } IN TRANSACTIONS OF 1000 ROWS divideix la càrrega en lots.

### Pàgina 25 — Índexs, restriccions i PROFILE

Restricció i índex

```text
CREATE CONSTRAINT client_id IF NOT EXISTS
FOR (c:Client) REQUIRE c.client_id IS UNIQUE;
CREATE INDEX client_ciutat IF NOT EXISTS
FOR (c:Client) ON (c.ciutat);
```

Veure el pla

```text
PROFILE MATCH (c:Client {client_id:'C001'})
RETURN c.nom;
```

Sense índex

```text
NodeByLabelScan → Filter
```

60 nodes examinats

Amb índex

```text
NodeUniqueIndexSeek
```

1 node examinat

```text
Neo4j
MongoDB
PostgreSQL
```

```text
NodeByLabelScan
COLLSCAN
Seq Scan
```

```text
NodeIndexSeek
IXSCAN
Index Scan
```

### Pàgina 26 — Taula d'equivalències SQL ↔ Cypher

```text
SQL
Cypher
Comentari
```

```text
SELECT … FROM taula
MATCH (n:Etiqueta) RETURN …
L'etiqueta fa de taula
```

```text
WHERE
WHERE o {…} dins del patró
Igual de potent
```

```text
JOIN … ON …
(a)-[:REL]->(b)
La relació ja és desada
```

```text
GROUP BY / HAVING
implícit / WITH … WHERE
Columnes no agregades agrupen
```

```text
INSERT / UPSERT
CREATE / MERGE
MERGE = idempotent
```

```text
UPDATE / DELETE
SET / DELETE, DETACH DELETE
```

```text
CTE recursiva
-[:REL*1..n]->
Camins variables
```

```text
UNIQUE / CREATE INDEX
CREATE CONSTRAINT / CREATE INDEX
```

```text
EXPLAIN ANALYZE
PROFILE
db hits ≈ files llegides
```

### Pàgina 27 — Casos d'ús

**Recomanacions i detecció de frau amb les dades de Sapa-Shop**

### Pàgina 28 — Recomanació col·laborativa pas a pas

```text
Jo (C001)
Els meus productes
Clients similars
Els seus productes
Treure els que tinc
```

Cypher

```text
MATCH (jo:Client {client_id:'C001'})
-[:HA_COMPRAT]->(:Producte)
<-[:HA_COMPRAT]-(similar:Client)
-[:HA_COMPRAT]->(rec:Producte)
WHERE similar <> jo
AND NOT (jo)-[:HA_COMPRAT]->(rec)
RETURN rec.nom AS recomanacio,
count(DISTINCT similar) AS punts
ORDER BY punts DESC LIMIT 5;
```

```text
Recomanació per a C001
Punts
```

Targeta SD 256GB

Auriculars Bose QC

Auriculars Sony WH-1000XM5

Objectiu 50mm

Teclat mecànic Keychron

Problema: arrencada en fred

Un client nou no té compres → cap recomanació.

### Pàgina 29 — Detecció de frau: anells de dispositius

```text
D900
D901
```

C013

C031

C027

C044

```text
C058
C052
```

Anell de 6 clients connectats per D900 i D901

Tot l'anell a partir de C027

```text
MATCH (c:Client {client_id:'C027'})
-[:FA_SERVIR*2..10]-(altre:Client)
WHERE altre <> c
RETURN DISTINCT altre.nom;
```

I D114? Possible fals positiu

- 
Només 2 clients, sense més connexions
- 
Pot ser un ordinador familiar
- 
Decisions automatitzades: RGPD art. 22

### Pàgina 30 — Quan NO fer servir un graf

Bon encaix ✓

- 
Relacions a molts nivells
- 
Profunditat variable o desconeguda
- 
Camins, influència, comunitats
- 
Esquema que canvia sovint

Mal encaix ✗

- 
Vendes per mes de 50 M de línies → DW/Parquet
- 
Transaccions bancàries simples → relacional
- 
Dades sense relacions rellevants
- 
Comptadors a alta velocitat → Redis

Algorismes de grafs (GDS)

PageRank, Louvain… No inclosos a AuraDB Free.

Grafs i IA: GraphRAG

Grafs de coneixement + LLM; índexs vectorials a Neo4j.

### Pàgina 31 — Activitat i pràctica

**AC5074/03/08 · PR507410**

### Pàgina 32 — AC5074/03/08 — Xarxa de transport

Blanes

```text
Lloret
Tossa
```

Malgrat

Palafolls

Calella

Maçanet

Girona

(Lloret → Girona: 45 min, no dibuixat)

Connexions directes des de Blanes

Parades a exactament 2 trams

Menys trams Tossa → Calella

Temps total de cada camí Blanes → Girona

Trajectes només en tren

Restricció d'unicitat i PROFILE

### Pàgina 33 — PR507410 — Recomanacions i frau amb Neo4j

clients

productes

compres

SEGUEIX

usos de dispositius

Què cal descobrir

- 
Un client molt influent
- 
Recomanacions combinades i
parametritzades
- 
Un anell de frau amagat… i un fals positiu

### Pàgina 34 — Punts clau

Dades connectades Si la pregunta parla de salts, camins o «connectat amb», pensa en un graf

Adjacència sense índex Recórrer una relació costa el mateix sigui quina sigui la mida del graf

Model de propietats Nodes amb etiquetes, relacions dirigides amb tipus, propietats a tots dos

Cypher Es dibuixa el patró: MATCH, MERGE idempotent, *1..n, shortestPath, PROFILE

Encaix Recomanacions i frau sí; agregacions massives no (DW, Parquet)

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
