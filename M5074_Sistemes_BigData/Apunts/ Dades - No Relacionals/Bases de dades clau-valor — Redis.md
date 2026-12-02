# Bases de dades clau-valor — Redis

> M5074 · Sistemes de Big Data · NoSQL  

## Com utilitzar aquests apunts

La primera part és una guia complementària amb explicacions i exemples didàctics. La segona conserva el desenvolupament del PDF, ordenat per pàgines i blocs de contingut, incloent-hi les consultes i els resultats textuals disponibles. Els resultats del material són exemples, no mesures noves. Les credencials de connexió s’han substituït per marcadors quan s’han detectat.

## Guia d'estudi ampliada

Redis és un magatzem clau-valor amb estructures riques i accés principalment en memòria. La clau ha de poder construir-se a partir de la informació coneguda per l'aplicació. L'accés per clau és eficient; les operacions sobre estructures grans no tenen totes cost O(1).

| Tipus | Ordres | Ús |
|---|---|---|
| String | SET, GET, INCR | Comptadors, sessions |
| Hash | HSET, HGETALL | Cistella o perfil |
| List | LPUSH, RPOP | Cua |
| Set | SADD, SMEMBERS | Elements únics |
| Sorted set | ZADD, ZREVRANGE | Rànquing |

```redis
SET sessio:demo C001 EX 1800
TTL sessio:demo
INCR visites:P010
HSET cistella:C001 P010 2
ZINCRBY ranking:vendes 2 P010
ZREVRANGE ranking:vendes 0 4 WITHSCORES
SCAN 0 MATCH cistella:* COUNT 100
```

### Cache-aside

```mermaid
flowchart TD
 A[Aplicació] --> B{Clau a Redis?}
 B -->|Sí| C[Retornar valor]
 B -->|No| D[Llegir base de dades]
 D --> E[Desar amb TTL]
 E --> C
```

En actualitzar la font principal, s'invalida la clau de cau. Això no elimina totes les condicions de cursa; cal dissenyar la coherència segons el cas. RDB desa instantànies; AOF registra operacions, amb garanties segons la política de sincronització. Sentinel facilita failover; Cluster distribueix claus. Un bloqueig distribuït ha de tenir expiració i identificador de propietari.

### Repàs resolt

- TTL -2: clau absent; -1: existeix sense expiració.
- INCR és atòmic, a diferència de GET + SET separats.
- SCAN és incremental, però pot retornar duplicats i cal iterar fins al cursor zero.
- No publicar Redis sense autenticació a Internet.

---

## Desenvolupament del material original

### Pàgina 2 — Objectius

Explicar el model clau-valor i per què és el més ràpid

Posar en marxa Redis (o Valkey) amb Docker i treballar amb redis-cli

Dissenyar noms de clau i triar l'estructura de dades adequada

Aplicar TTL, comptadors atòmics i rànquings a casos reals

Implementar el patró cache-aside i raonar sobre la invalidació

Configurar la persistència (RDB/AOF) segons el valor de les dades

### Pàgina 3 — El model clau-valor

**El més simple i el més ràpid**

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

AVUI

Columnes amples

Cassandra, HBase

Unitat: particions ordenades

Ús: IoT, historials

Grafs

Neo4j

Unitat: nodes i relacions

Ús: xarxes, frau

NoSQL = «Not only SQL»: no és una tecnologia, sinó famílies diferents, cadascuna bona en un patró d'accés.

Pregunta guia: quina consulta he de respondre, amb quina latència i amb quin volum? El patró d'accés tria el motor.

### Pàgina 5 — Com una consigna d'equipatges

```text
tiquet 042
maleta blava
```

```text
tiquet 043
motxilla
```

```text
tiquet 044
maleta vermella
```

Clau = tiquet · Valor = el que hi ha a dins

Es pot fer ✓

- 
Guardar un valor amb una clau (SET)
- 
Llegir-lo amb la clau (GET)
- 
Esborrar-lo (DEL) o fer que caduqui (TTL)

No es pot fer ✗

- 
«Totes les maletes vermelles» (cerca pel valor)
- 
JOIN entre claus
- 
Esquema o validació del valor

### Pàgina 6 — Per què és tan ràpid?

**~0,1 µs**

```text
accés a memòria RAM
~100 µs
```

```text
lectura aleatòria en SSD
~10 ms
```

lectura aleatòria en disc dur

Ordres de magnitud aproximats

1. Tot a memòria

No cal anar al disc per llegir. Una lectura sencera, xarxa inclosa, sol trigar menys d'1 ms.

2. Taula de hash

La clau es converteix en una posició: cost O(1). Amb 1.000 o 100 milions de claus triga el mateix.

3. Ordres atòmiques

Redis executa les ordres d'una en una. Un INCR no es pot barrejar amb un altre: no calen bloquejos.

El preu: la RAM és cara i limitada. Redis complementa la base de dades principal; no la substitueix.

### Pàgina 7 — La família clau-valor

```text
Motor
Tipus
Llicència
Ús típic
```

```text
Redis
En memòria, estructures riques
AGPLv3 / RSAL / SSPL (Redis 8)
Cau, sessions, rànquings, cues
```

```text
Valkey
Bifurcació de Redis
BSD (lliure)
El mateix; adoptat per AWS i
Google Cloud
```

```text
Memcached
En memòria, només cadenes
BSD
Memòria cau simple
```

```text
Amazon DynamoDB
Gestionat, persistent
Servei d'AWS
Base de dades principal a gran
escala
```

```text
etcd
Persistent, consistent (Raft)
Apache 2.0
Configuració de Kubernetes
```

Redis = REmote DIctionary Server

Creat per Salvatore Sanfilippo el 2009.

Al núvol

ElastiCache (AWS), Azure Cache, Redis Cloud (30 MB gratuïts).

### Pàgina 8 — Primers passos

**Docker, redis-cli i disseny de claus**

### Pàgina 9 — Redis amb Docker i redis-cli

Arrencar i connectar

```text
docker run -d --name redis-nom -p 6379:6379 redis:8
docker exec -it redis-nom redis-cli
```

```text
# Valkey: valkey/valkey:8 i valkey-cli
```

Una primera sessió

```text
127.0.0.1:6379> PING
PONG
127.0.0.1:6379> SET salutacio "Hola"
OK
127.0.0.1:6379> GET salutacio
"Hola"
127.0.0.1:6379> EXISTS salutacio
(integer) 1
127.0.0.1:6379> DEL salutacio
(integer) 1
127.0.0.1:6379> GET salutacio
(nil)
```

```text
Resposta
Significat
```

```text
OK
Ordre executada
```

```text
"text"
Valor de text
```

```text
(integer) n
Número (comptadors, resultats)
```

```text
(nil)
La clau no existeix
```

### Pàgina 10 — Dissenyar bé les claus

**entitat : identificador : atribut**

```text
Clau
Bona?
Per què
```

client:C001:cistella
✓
Jeràrquica i llegible

cache:top-productes:2026-11
✓
Inclou la versió/període

dades
✗
Massa genèrica: col·lisions

Cistella del client C001
✗
Espais, difícil de construir

c1c
✗
Críptica: ningú no la entén

Explorar claus sense bloquejar

KEYS client:* recorre totes les claus i bloqueja el servidor.

En producció: SCAN 0 MATCH client:* COUNT 100 (per lots).

Regla: si l'aplicació no pot construir la clau a partir del que ja sap, el disseny no funciona.

### Pàgina 11 — Les estructures de dades

**Redis no només guarda text**

### Pàgina 12 — Cadenes i comptadors atòmics

Ordres

```text
SET producte:P010:nom "Teclat"
INCR visites:producte:P010     # 1
INCRBY visites:producte:P010 10 # 11
DECR estoc:P010
```

Usos

- 
Visites, m'agrada, descàrregues
- 
Estoc disponible
- 
Generar identificadors seqüencials

Sense atomicitat: es perd una visita

```text
Usuari A
GET → 10
```

```text
Usuari B
GET → 10
```

```text
Usuari A
SET 11
```

```text
Usuari B
SET 11  ✗ (havia de ser 12)
```

Amb INCR: Redis les executa una darrere l'altra

```text
INCR → 11 · INCR → 12  ✓
```

### Pàgina 13 — Caducitat: TTL

t = 0

```text
SET sessio:9f3a C001 EX 1800
```

t = 10 min

```text
TTL → 1200
```

t = 20 min

```text
EXPIRE … 3600 (l'usuari
```

```text
torna)
```

t = 80 min

```text
Expira: GET → (nil)
```

```text
Ordre
Què fa
```

```text
SET clau valor EX 1800
Guarda amb 1800 s de vida
```

```text
EXPIRE clau 3600
Canvia el temps de vida
```

TTL clau Segons que queden (-1 sense TTL, -2 no existeix)

```text
PERSIST clau
Treu la caducitat
```

Usos

- 
Sessions d'usuari
- 
Memòria cau
- 
Codis de verificació (5 min)

### Pàgina 14 — Hashes: objectes petits

Opció A: cadena amb JSON

```text
SET client:C001 '{"nom":"Aina",
"punts":120}'
# Per sumar 15 punts:
# 1. GET  2. parsejar  3. sumar
# 4. serialitzar  5. SET (tot l'objecte)
```

Opció B: hash

```text
HSET client:C001 nom Aina punts 120
HINCRBY client:C001 punts 15
HGET client:C001 nom
HGETALL client:C001
```

```text
camp
valor
```

```text
nom
Aina
```

punts

Ideal per a

Perfils, cistelles (producte → quantitat), configuració.

### Pàgina 15 — Llistes: cues i historials

Historial dels 5 últims productes vistos

```text
P031
P022
P010
P007
P002
```

```text
← LPUSH (nou)
LTRIM 0 4 →
```

```text
LPUSH vistos:C001 P031
LTRIM vistos:C001 0 4
LRANGE vistos:C001 0 -1
```

Cua de tasques (FIFO)

```text
Web
correu
factura
correu
```

Treballador

```text
RPUSH cua:correus "benvinguda:C060"
LPOP cua:correus
BLPOP cua:correus 30   # espera
```

LTRIM: evita que una llista creixi sense límit (i que s'esgoti la RAM).

Cues més serioses: Redis Streams (grups de consumidors, confirmacions) o Kafka (mòdul 5075).

### Pàgina 16 — Conjunts: elements únics

mecanic

```text
rgb
usb-c
wireless
```

```text
tags:P010
tags:P011
```

Ordres

```text
SADD tags:P010 mecanic usb-c rgb
SADD tags:P011 usb-c wireless
SINTER tags:P010 tags:P011   # usb-c
SUNION tags:P010 tags:P011
SISMEMBER tags:P010 rgb      # 1
```

Usos

- 
Etiquetes i interessos comuns
- 
Visitants únics d'un dia
- 
Llistes de bloqueig

### Pàgina 17 — Conjunts ordenats: rànquings en temps real

P022

P010

P031

P007

P002

Ordres

```text
ZINCRBY ranking:vendes 1 P010
ZREVRANGE ranking:vendes 0 2 WITHSCORES
ZREVRANK ranking:vendes P010   # 1
ZSCORE ranking:vendes P010     # "4"
```

Usos

- 
Rànquings de jocs i vendes
- 
Cues amb prioritat
- 
Finestres temporals (puntuació = temps)

Posicions: ZREVRANK compta des de 0 (el primer és la posició 0).

### Pàgina 18 — Altres estructures útils

```text
Estructura
Ordres
Per a què
Exemple
```

Streams XADD, XREAD, XGROUP Registre d'esdeveniments i cues amb grups Comandes a processar

HyperLogLog PFADD, PFCOUNT Comptar únics amb ~0,8 % d'error en 12 KB Visitants únics diaris

```text
Bitmaps
SETBIT, BITCOUNT
Un bit per usuari i dia
Usuaris actius
```

```text
Geoespacial
GEOADD, GEOSEARCH
Punts a menys de X km
Botigues properes
```

```text
JSON i cerca (Redis 8)
JSON.SET, FT.SEARCH
Documents i índexs secundaris
Catàleg en memòria
```

Pregunta guia: quina operació necessito fer sobre el valor? Això tria l'estructura.

Exemple: comptar visitants únics d'un milió d'usuaris amb un set ocupa megues; amb HyperLogLog, 12 KB.

### Pàgina 19 — Patrons d'ús

**Memòria cau, sessions, límits i bloquejos**

### Pàgina 20 — Patró cache-aside

```text
Aplicació
Redis
PostgreSQL
```

1. GET cache:top-productes

2a. hit → resultat (< 1 ms)

2b. miss → (nil)

3. SELECT … (centenars de ms)

4. SET … EX 300

Taxa d'encert (hit ratio): si el 95 % de peticions són hits, PostgreSQL rep 20 vegades menys càrrega.

Python: redis-py (r.get / r.set(clau, valor, ex=300)); exemple complet a la pàgina del web.

### Pàgina 21 — Cache-aside pas a pas

```text
Navegador
portada de Sapa-Shop
```

Servidor web

Python / Flask

```text
PostgreSQL
linies_comanda: 5 M files
```

```text
SELECT … GROUP BY …
```

1. Sense memòria cau

Cada visita a la portada mostra el top 3 de productes més venuts. Per calcular-lo, PostgreSQL suma 5 milions de línies de comanda a cada visita.

```text
SELECT p.nom, sum(l.quantitat) AS unitats
FROM linies_comanda l JOIN productes p USING (producte_id)
GROUP BY p.nom ORDER BY unitats DESC LIMIT 3;
```

```text
Temps de resposta
454 ms
```

per cada visita

Consultes a PostgreSQL: 1

Memòria cau: no n'hi ha

### Pàgina 22 — Cache-aside pas a pas

```text
Navegador
portada de Sapa-Shop
```

Servidor web

Python / Flask

```text
PostgreSQL
linies_comanda: 5 M files
```

```text
Redis
en memòria (RAM)
```

```text
cache:top-productes:3
(la clau no existeix)
```

2. Posem Redis al mig

El resultat és el mateix per a tothom i canvia poc: el podem guardar a Redis. Ara el servidor web pregunta primer a Redis, i només va a PostgreSQL si cal.

```text
clau = "cache:top-productes:3"
# patró cache-aside: 1r Redis, després (si cal) PostgreSQL
```

```text
Temps de resposta
—
```

encara no hi ha cap petició

Consultes a PostgreSQL: 0

Memòria cau: buida

### Pàgina 23 — Cache-aside pas a pas

```text
Navegador
portada de Sapa-Shop
```

Servidor web

Python / Flask

```text
PostgreSQL
linies_comanda: 5 M files
```

```text
Redis
en memòria (RAM)
```

```text
cache:top-productes:3
(la clau no existeix)
GET → (nil)
```

3. 1a visita: MISS

El servidor web demana la clau a Redis. Redis no la té i respon (nil) en 0,07 ms: és un cache miss.

```text
> GET cache:top-productes:3
(nil)
```

```text
Temps de resposta
0,07 ms
```

de moment, només la pregunta a Redis

Consultes a PostgreSQL: 0

Memòria cau: MISS

### Pàgina 24 — Cache-aside pas a pas

```text
Navegador
portada de Sapa-Shop
```

Servidor web

Python / Flask

```text
PostgreSQL
linies_comanda: 5 M files
```

```text
Redis
en memòria (RAM)
```

```text
cache:top-productes:3
(la clau no existeix)
```

```text
SELECT … GROUP BY …
```

4. Anem a PostgreSQL

Com que Redis no la té, executem la consulta costosa de sempre. Resultat real amb les dades de Sapa-Shop:

```text
Router Wi-Fi 7       407062
Switch 8 ports       361012
Càmera de seguretat  282905
```

```text
Temps de resposta
454 ms
```

aquesta visita paga la consulta

Consultes a PostgreSQL: 1

Memòria cau: MISS

### Pàgina 25 — Cache-aside pas a pas

```text
Navegador
portada de Sapa-Shop
```

Servidor web

Python / Flask

```text
PostgreSQL
linies_comanda: 5 M files
```

```text
Redis
en memòria (RAM)
```

```text
cache:top-productes:3
[["Router Wi-Fi 7", 407062],
["Switch 8 ports", 361012],
["Càmera de seguretat", 282905]]
90 bytes · TTL 300 s
```

```text
SET … EX 300
```

5. Desem el resultat a Redis

Guardem el resultat en JSON (90 bytes) amb una caducitat de 300 s. La 1a visita ha tardat el mateix que sense cau, però ara les següents seran ràpides.

```text
> SET cache:top-productes:3 '[["Router Wi-Fi 7",407062],…]' EX 300
OK
```

```text
Temps de resposta
454 ms
```

total de la 1a visita

Consultes a PostgreSQL: 1

Memòria cau: plena (TTL 300 s)

### Pàgina 26 — Cache-aside pas a pas

```text
Navegador
portada de Sapa-Shop
```

Servidor web

Python / Flask

```text
PostgreSQL
linies_comanda: 5 M files
```

```text
Redis
en memòria (RAM)
```

```text
cache:top-productes:3
[["Router Wi-Fi 7", 407062],
["Switch 8 ports", 361012],
["Càmera de seguretat", 282905]]
90 bytes · TTL 300 s
```

```text
GET → 90 bytes
```

6. 2a visita (i següents): HIT

Redis té la clau: respon des de la RAM, sense tocar PostgreSQL. 0,07 ms en lloc de 454 ms: unes 6.800 vegades més ràpid.

```text
> GET cache:top-productes:3
"[[\"Router Wi-Fi 7\",407062],…]"
```

```text
Temps de resposta
0,07 ms
```

PostgreSQL ni s'assabenta

Consultes a PostgreSQL: 1

Memòria cau: HIT

### Pàgina 27 — Cache-aside pas a pas

```text
Navegador
portada de Sapa-Shop
```

Servidor web

Python / Flask

```text
PostgreSQL
linies_comanda: 5 M files
```

```text
Redis
en memòria (RAM)
```

```text
cache:top-productes:3
(la clau no existeix)
TTL → 0
```

7. Al cap de 5 minuts

El TTL arriba a 0 i Redis esborra la clau tot sol. La visita següent torna a ser un MISS (pas 3): el top 3 s'actualitza amb les vendes noves.

```text
> TTL cache:top-productes:3
(integer) -2      # la clau ja no existeix
```

```text
Temps de resposta
TTL 300 s
```

només 1 visita cada 5 minuts va a PostgreSQL

Consultes a PostgreSQL: 1

Memòria cau: caducada

### Pàgina 28 — Cache-aside: el resultat

200 visites a la portada, mesurades amb PostgreSQL 16 i Redis 7 (Docker), 95 % d'encerts

Temps total

```text
Sense memòria cau
98 s
```

```text
Amb Redis
4,6 s
```

Consultes a PostgreSQL

Sense memòria cau

Amb Redis

21 vegades menys temps i 20 vegades menys càrrega a PostgreSQL. Les 10 consultes que queden són els miss (1 de cada 20); la resta, 0,07 ms des de la RAM.

### Pàgina 29 — El problema difícil: la invalidació

TTL curt

La còpia caduca sola al cap de N

segons.

Simple. S'accepta mostrar dades una

mica antigues.

DEL en escriure

Quan l'aplicació escriu a la BD, esborra

la clau.

Dades al dia. Cal no oblidar cap camí

d'escriptura.

Write-through

S'escriu a la BD i a Redis alhora.

Sempre al dia. Escriptures més lentes i

més codi.

Quina triar? un catàleg pot tolerar 5 minuts d'antiguitat (TTL); un saldo bancari no ha d'estar mai a la cau.

Estampida: si caduca una clau molt demanada, mil peticions van a la BD alhora: TTL amb variació aleatòria o un bloqueig.

### Pàgina 30 — Sessions, límits de peticions i bloquejos

Sessió

```text
SET sessio:a7c2 C014 EX 1200
# servidors web sense estat:
# qualsevol servidor
# pot llegir la sessió
```

Límit: 5 peticions/minut

```text
INCR limit:10.0.0.7:1030
EXPIRE limit:10.0.0.7:1030 60 NX
# si INCR > 5 → HTTP 429
```

Bloqueig distribuït

```text
SET bloqueig:factura-77 w1 NX EX
# OK → el tinc jo
# (nil) → un altre el té
```

```text
Petició 1 ✓
Petició 2 ✓
Petició 3 ✓
Petició 4 ✓
Petició 5 ✓
Petició 6 ✗
dins el mateix minut
```

Error típic: fer EXPIRE a cada petició: la finestra no s'acaba mai. Per això EXPIRE … NX (només la primera vegada).

Pub/sub: Redis també pot enviar missatges entre serveis (PUBLISH / SUBSCRIBE), sense guardar-los.

### Pàgina 31 — Redis en producció

**Persistència, alta disponibilitat i alternatives**

### Pàgina 32 — Persistència: RDB i AOF

RDB: fotografies

caiguda Es perd el que hi ha després de l'última fotografia

AOF: diari d'escriptures

Com a molt ~1 segon perdut (appendfsync everysec)

```text
Configuració
Pèrdua en una caiguda
Rendiment
Per a
```

```text
Sense persistència
Tot
Màxim
Cau pura, límits de peticions
```

```text
RDB (save 60 10000)
Des de l'última fotografia
Molt bo
Comptadors, visites
```

```text
AOF everysec
~1 segon
Bo
Cistelles, rànquings
```

```text
RDB + AOF
Mínima
Bo
Dades amb valor de negoci
```

### Pàgina 33 — Alta disponibilitat i escala

Rèpliques + Sentinel

Primari

Rèplica 1

Rèplica 2

Sentinel ×3

Si cau el primari → promoció automàtica

Redis Cluster: 16.384 hash slots

```text
0 – 5460
5461 – 10922
10923 – 16383
```

```text
slot = CRC16("client:C001") mod 16384
```

```text
Una instància
Primari + rèpliques + Sentinel
Cluster
```

```text
Tolerància a fallades
No
Sí
Sí
```

```text
Escala d'escriptura
1 node
1 node
N nodes
```

```text
Complexitat
Mínima
Mitjana
Alta
```

A classe: una sola instància en Docker és suficient. A producció, com a mínim primari + 2 rèpliques + 3 Sentinel.

Recorda: la replicació de Redis és asíncrona: si cau el primari es poden perdre les últimes escriptures.

### Pàgina 34 — Redis vs DynamoDB

```text
Redis / Valkey
DynamoDB
```

```text
Emmagatzematge
Memòria (+ disc opcional)
SSD gestionat
```

```text
Latència
< 1 ms
ms d'un sol dígit
```

```text
Model
Estructures riques
Partició + ordenació
```

```text
Escala
Cluster (manual)
Automàtica
```

```text
Pagament
Servidor / instància
Per lectures, escriptures i GB
```

```text
Ús principal
Cau, temps real
Base de dades principal
```

Tria Redis si…

- 
Necessites < 1 ms
- 
Les dades són efímeres
- 
Vols estructures (rànquings)

Clau de partició + clau d'ordenació

DynamoDB reparteix els elements per la clau de partició i els ordena dins de cada partició per la clau d'ordenació: la mateixa idea que Cassandra.

Tria DynamoDB si…

- 
És la BD principal
- 
Volum enorme i variable
- 
Ja ets a AWS

### Pàgina 35 — Redis dins de Sapa-Shop

```text
Usuari web
API de
Sapa-Shop
```

```text
Redis
sessions, cistella, cau, rànquings,
recomanacions precalculades (TTL 24 h)
```

```text
PostgreSQL
comandes i pagaments (ACID)
```

```text
MongoDB
catàleg amb atributs variables
```

```text
Neo4j
càlcul de recomanacions i frau
```

Neo4j → Redis cada nit (procés batch)

### Pàgina 36 — Activitat

**AC5074/03/09**

### Pàgina 37 — AC5074/03/09 — Redis per a Sapa-Shop

Sessió a7c2 de C014 amb 20 min de vida; allargar-la a 1 hora

Cistella hash amb 3 productes; incrementar-ne un i treure'n un altre

Visites 20 visites repartides entre 4 productes amb INCR

Rànquing vendes de 6 productes, top 3 i posició d'un producte

```text
Límit de peticions
màxim 5 per minut per IP
```

Reflexió què es perd si el contenidor es reinicia? RDB, AOF o res?

```text
Apartat
Estructura
```

1. Sessió
string + TTL

2. Cistella
hash

3. Visites
string (INCR)

4. Rànquing
sorted set

5. Límit
string + EXPIRE NX

Pista: el TTL de la sessió s'ha de comprovar abans i després d'allargar-lo.

### Pàgina 38 — Punts clau

Clau-valor Accés només per clau: senzill, sense consultes pel contingut

Velocitat RAM + taula de hash + ordres atòmiques = menys d'1 ms

Estructures strings, hashes, llistes, sets i sorted sets: tria segons l'operació

TTL i cache-aside La caducitat fa la neteja; la invalidació és el problema difícil

Producció RDB/AOF segons el valor de les dades; Sentinel i Cluster per escalar

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
