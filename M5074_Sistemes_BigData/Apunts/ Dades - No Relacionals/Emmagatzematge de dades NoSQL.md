# Emmagatzematge de dades NoSQL

> M5074 · Sistemes de Big Data · NoSQL  

## Com utilitzar aquests apunts

La primera part és una guia complementària amb explicacions i exemples didàctics. La segona conserva el desenvolupament del PDF, ordenat per pàgines i blocs de contingut, incloent-hi les consultes i els resultats textuals disponibles. Els resultats del material són exemples, no mesures noves. Les credencials de connexió s’han substituït per marcadors quan s’han detectat.

## Guia d'estudi ampliada

NoSQL significa Not Only SQL. És un conjunt de famílies que complementen el model relacional, no un motor únic. La selecció depèn del patró d'accés, la latència, el volum, la consistència i el cost operacional.

| Família | Unitat | Exemple | Consulta típica |
|---|---|---|---|
| Documental | Document | MongoDB | Perfil amb subdocuments |
| Clau-valor | Clau i valor | Redis | Sessió per identificador |
| Columnes amples | Partició | Cassandra | Historial per sensor i dia |
| Graf | Nodes i relacions | Neo4j | Camins i connexions |

ACID: atomicitat, consistència de regles, aïllament i durabilitat. BASE: disponibilitat bàsica, estat flexible i consistència eventual. No són classificacions absolutes: alguns motors NoSQL ofereixen transaccions ACID. CAP tracta la consistència i disponibilitat durant una partició de xarxa; la consistència CAP no és exactament la mateixa que la C d'ACID.

### Exercici resolt

Una botiga necessita sessions ràpides, catàleg flexible, historial de sensors i recomanacions entre clients. Redis serveix sessions; MongoDB, catàleg; Cassandra, telemetria; Neo4j, relacions. Això és persistència políglota. Cal assumir el cost d'integrar i mantenir més motors.

- Replicació: còpies per disponibilitat; no substitueix backups.
- Sharding: divisió de dades per escalar capacitat.
- Consistència eventual: si no hi ha més actualitzacions i es restableix la comunicació, les rèpliques poden convergir.

---

## Desenvolupament del material original

### Pàgina 2

**Continguts**

Emmagatzematge de Dades NoSQL 3 Not Only SQL 4 Característiques 6 Esquemes dinàmics 6 Particionat 7 Auto-sharding 9 Replicació 11 Mestre-esclau / Primari-secundari 11 Per a parell (peer-to-peer) 12 Implantant NoSQL 14 Models de Dades 16 Documental 16 Característiques 17 Casos d'ús 18 Clau-Valor 19 Casos d'ús 20 Basat en columnes 21 Representació 22 Casos d'ús 25 Grafs 26 Traversing 27 Casos d'ús 28 Consistència 29 Sistemes consistents 29 Sistemes de consistència eventual 29 Teorema de CAP 31 Classificació segons CAP 32 BASE 33 Referències 34

### Pàgina 3

Es pot dir que estem a la tercera etapa de l'emmagatzematge de dades. La primera va arribar amb els primers computadors i es va materialitzar a les bases de dades jeràrquiques i  en xarxa, així com a l'emmagatzematge ISAM. La segona ve de la mà d'Internet i les arquitectures client-servidor, cosa que va donar lloc a les bases de dades relacionals.

La tercera es veu motivada pel Big Data, els dispositius mòbils, les arquitectures Cloud, les xarxes d'IoT i les tecnologies/xarxes socials. És tal el volum de dades que es genera que apareixen nous paradigmes com ara NoSQL, NewSQL i les plataformes de Big Data. En aquest tema ens centrarem en NoSQL.

NoSQL apareix com una necessitat deguda al creixent volum de dades sobre usuaris, objectes i productes que les empreses han d'emmagatzemar, així com la freqüència amb què s'accedeix a les dades. Els SGBD relacionals existents no van ser dissenyats tenint en compte l'escalabilitat ni la flexibilitat necessària per les modificacions freqüents que necessiten les aplicacions modernes; tampoc aprofiten que l'emmagatzematge avui dia és molt barat, ni el nivell de processament que arriben a les màquines actuals.

Motivació de NoSQL

La solució és el desplegament de les aplicacions i les vostres dades en clústers de servidors, distribuint el processament en múltiples màquines.

### Pàgina 4

**Not Only SQL**

Si definim NoSQL formalment, podem dir que es tracta d'un conjunt de tecnologies que

permeten el processament ràpid i eficient de conjunts de dades donant més importància al rendiment, la fiabilitat i l'agilitat.

Si ens basem en l'acrònim, el terme fa la sensació que es refereix a qualsevol magatzem de dades que no segueix un model relacional, les dades no són relacionals i per tant no utilitzen  SQL com a llenguatge de consulta. Realment implica que el No fa referència a not only, és a  dir, que els sistemes NoSQL es centren en sistemes complementaris als SGBD relacionals,  que fixen les seves prioritats en l'escalabilitat i la disponibilitat en contra de l'atomicitat i la  consistència de les dades.

És a dir, més que substituts dels sistemes relacionals, les solucions NoSQL es plantegen com  a alternatives i complementàries als sistemes gestors de bases de dades relacionals.

ACID

Les bases de dades relacionals compleixen les característiques ACID per oferir transaccionalitat sobre les dades:

**• Atomicitat: les transaccions impliquen que es realitzen totes les operacions o**

no se'n realitza cap.

**• Consistència: la base de dades assegura que les dades passen d'un estat vàlid o**

un altre també.

**• Isolation (Aïllament): Una transacció no afecta altres transaccions, de manera**

que la modificació d'un registre/document no és visible per altres lectures.

**•Durabilitat: L'escriptura de les dades assegura que un cop finalitzada una**

operació, les dades no es perdran.

Els diferents tipus de bases de dades NoSQL existents es poden agrupar en quatre categories:

- Clau-Valor: Els magatzems clau-valor són les bases de dades NoSQL més  simples.

Cada element de la base de dades s'emmagatzema amb un nom  d'atribut (o clau)

### Pàgina 5

al costat del seu valor, com a diccionari. Els magatzems més  coneguts són Redis, Riak i AWS DynamoDB. Alguns magatzems, com és el cas  de Redis, permeten que cada valor tingui un tipus (per exemple, integer) la qual  cosa afegeix funcionalitat extra.

- Documentals: Cada clau s'associa a una estructura complexa que es coneix com  a

document. Aquest pot contenir diferents parells clau-valor, o parells de clau- array o fins i tot documents imbricats, com en un document JSON. Els exemples més coneguts són MongoDB i CouchDB.

- Grafs: Els magatzems de grafs s'utilitzen per emmagatzemar informació sobre

xarxes, com ara connexions socials. Els exemples més coneguts són Neo4J, AWS Neptune i ArangoDB.

- Basats en columnes: Els magatzems basats en columnes

com BigTable, Cassandra i HBase estan optimitzats per a consultes sobre grans conjunts de dades, i emmagatzemen les dades com a columnes a vegada de com files.

Sistemes NoSQL

### Pàgina 6

**Característiques**

Si ens centrem en els seus beneficis i els comparem amb les bases de dades relacionals, les

bases de dades NoSQL són més escalables, ofereixen un rendiment més gran i els seus models de dades resolen diversos problemes que no es van plantejar en definir el model relacional:

- Grans volums de dades estructurades, semi-estructurades i sense estructurar.
Gairebé totes les implementacions NoSQL ofereixen algun tipus de representació
per a dades sense esquema, cosa que permet començar amb una estructura i
amb el pas del temps, afegir nous camps, ja siguin senzills o  imbricats a dades ja
existents.

- Sprints àgils, iteracions ràpides i freqüents commits/pushes de codi, en
emprar una sintaxi senzilla per a la realització de consultes i la possibilitat de
tenir un  model que vagi creixent al mateix ritme que el desenvolupament.

- Arquitectura eficient i escalable dissenyada per treballar amb clústers en
comptes d'una arquitectura monolítica i costosa. Les solucions NoSQL suporten
l'escalabilitat de manera transparent per al desenvolupador i ofereixen una
solució Cloud.

Una característica addicional que comparteixen els sistemes NoSQL és que ofereixen un mecanisme de memòria caché de dades integrat (en els sistemes relacionals es poden configurar de manera externa), podent configurar els sistemes perquè les dades es mantinguin en memòria i es persisteixin de manera periòdica. L'ús d'una memòria caché comporta que la consistència de les dades no sigui completa i puguem tenir una eventual consistència.

**Esquemes dinàmics**

Les bases de dades relacionals requereixen definir els esquemes abans d’afegir les dades. Una base de dades SQL necessita saber per avançat les dades que emmagatzemarem; per exemple, si ens centrem en les dades d'un client, serien el nom, els cognoms, el número de telèfon, etcètera…

Això casa força malament amb els enfocaments de desenvolupament àgil, ja que cada vegada que afegim noves funcionalitats, l’esquema de la base de dades sol canviar. De manera que si a meitat de desenvolupament vam decidir emmagatzemar els productes preferits d'un client del qual guardàvem la seva adreça i números de telèfon, hauríem

### Pàgina 7

d'afegir una nova columna a la base de dades i migrar tota la base de dades a un esquema nou.

Si la base de dades és gran, comporta un procés lent que implica aturar el sistema durant un temps considerable. Si sovint canviem les dades que l'aplicació emmagatzema (en utilitzar un desenvolupament iteratiu), també tindrem períodes freqüents d'inactivitat del sistema, tret que utilitzem un desplegament blau/verd i tinguem redundància del nostre sistema d’emmagatzematge. Així doncs, no hi ha una manera efectiva mitjançant una base de dades relacional emmagatzemar les dades que estan desestructurades o que no es coneixen per endavant.

Les bases de dades NoSQL es construeixen per permetre la inserció de dades sense un esquema definit prèviament. Això facilita la modificació de l'aplicació a temps real, sense preocupar-se per interrupcions de servei. Encara que no tinguem un esquema en desar la informació, sí que podem definir esquemes de lectura (schema-on-read) per comprovar que la informació emmagatzemada té el format que espera carregar cada aplicació.

D'aquesta manera s'aconsegueix un desenvolupament més ràpid, integració de codi més robust i menys temps emprat a l'administració de la base de dades. Encara que ho veurem en profunditat més endavant, els models de dades NoSQL  primen la redundància de les dades, denormalitzant les dades per evitar l'ús de joins. Per  això, és important que la definició dels esquemes sigui flexible per poder afegir camps a  mesura que l'aplicació evolucioni.

**Particionat**

Donat la manera com s'estructuren les bases de dades relacionals, normalment escalen verticalment - un únic servidor que emmagatzema tota la base de dades per assegurar la disponibilitat contínua de les dades. Això es tradueix en costos que s'incrementen ràpidament, amb uns límits definits pel maquinari mateix, i en un petit nombre de punts crítics de fallada dins de la infraestructura de dades.

La solució és escalar horitzontalment, afegint nous servidors en comptes de concentrar-se a  incrementar la capacitat d'un únic servidor, cosa que permet tractar amb conjunts de dades  més grans del que seria capaç qualsevol màquina per si sola. Aquest escalat horitzontal es  coneix com Sharding o Particionat.

El particionat no és únic de les bases de dades NoSQL. Les bases de dades relacionals també  ho suporten. Si en un sistema relacional volem particionar les dades, podem distingir entre  particionat:

### Pàgina 8

- Horitzontal: diferents files en diferents particions.

- Vertical: diferents columnes en particions diferents.

Particionar les dades - digitalocean.com

En el cas de les bases de dades NoSQL, el particionat depèn del model de la base de dades:

- Les bases de dades basades en clau-valor i les bases de dades documentals

normalment es  particionen horitzontalment.

- Les bases de dades basades en columnes es poden particionar horitzontalment

o verticalment.

Escalar horitzontalment una base de dades relacional entre moltes instàncies de servidors es pot aconseguir però normalment comporta l'ús de SANs (Storage Area Networks) i altres per fer que el maquinari actuï com un únic servidor.

Com que els sistemes SQL no ofereixen aquesta prestació de forma nativa, els equips de desenvolupament se les han d'enginyar per aconseguir desplegar múltiples bases de dades relacionals en diverses màquines. Per això:

- Les dades s'emmagatzemen a cada instància de base de dades de manera

autònoma.
- El codi d'aplicació es desenvolupa per distribuir les dades i consultes i afegir

els  resultats de les dades a través de totes les instàncies de bases de dades
- S'ha de desenvolupar codi addicional per gestionar les fallades sobre els

recursos, per realitzar joins entre diferents bases de dades, balancejar les dades  i/o replicar-les, etcètera…

### Pàgina 9

A més, molts beneficis de les bases de dades com la integritat transaccional es veuen

compromesos o fins i tot eliminats en emprar un escalat horitzontal.

**Auto-sharding**

Per contra, les bases de dades NoSQL normalment suporten auto-sharding, cosa que implica que de manera nativa i automàticament es divideixen les dades entre un nombre arbitrari de servidors, sense que l’aplicació sigui conscient de la composició del pool de servidors. Les dades i les consultes es balancegen entre els servidors.

El particionat es realitza mitjançant un mètode consistent, com pot ser:

- Per rangs del vostre id: per exemple "els usuaris de l'1 al milió són a la

partició  1" o "els usuaris el nom dels quals va de l'A a la L" en una partició, en una altra  de la M a la Q, i de la R a la Z a la tercera.

Particionat per rang - digitalocean.com

- Per llistes: dividint les dades per la categoria de la dada, és a dir, en el cas de

dades sobre llibres, les novel·les en una partició, les receptes de cuina en una altra, etc.

- Mitjançant una funció hash, la qual torna un valor per a un element que

determini a quina partició pertany.

### Pàgina 10

Particionat per hash - digitalocean.com

Quan particionar

El motiu per particionar les dades és degut a:

- Limitacions d’emmagatzematge: les dades no caben en un únic servidor, tant a
nivell de disc com de memòria RAM.

- Rendiment: en balancejar la càrrega entre particions les escriptures seran més
ràpides que en centrar-les en un únic servidor.

- Disponibilitat: si un servidor està ocupat, un altre servidor pot tornar les dades.  La
càrrega dels servidors es redueix.

No particionarem les dades quan la quantitat sigui petita, ja que el fet de distribuir les dades  comporta uns costos que poden no compensar amb un volum de dades insuficient. Tampoc  no esperarem a particionar quan tinguem moltíssimes dades, ja que el procés de particionat  pot provocar sobrecàrrega del sistema.

El núvol facilita de manera considerable aquest escalat, mitjançant proveïdors com AWS o Azure els quals ofereixen virtualment una capacitat il·limitada sota demanda, i es despreocupen de totes les tasques necessàries per a l'administració de la base de dades.

### Pàgina 11

Els desenvolupadors ja no necessitem construir plataformes complexes per a les nostres aplicacions, de manera que ens podem centrar a escriure codi d'aplicació. Una granja de servidors amb commodity hardware pot oferir el mateix processament i capacitat d'emmagatzematge que un únic servidor d'alt rendiment per molt menys cost.

**Replicació**

La replicació manté còpies idèntiques de les dades en múltiples servidors, cosa que facilita que les aplicacions sempre funcionin i les dades es mantinguin segures, fins i tot si algun dels servidors pateix algun problema.

La majoria de les bases de dades NoSQL també suporten la replicació automàtica, cosa que implica una alta disponibilitat i recuperació davant de desastres sense la necessitat d'aplicacions de tercers encarregades. Des del punt de vista del desenvolupador, l'entorn d'emmagatzematge és virtual i aliè al codi d'aplicació.

Hi ha dues formes de realitzar la replicació:

**Mestre-esclau / Primari-secundari**

Totes les escriptures es fan al node principal i després es repliquen als nodes secundaris. El

node primari és un SPOF (single point of failure).

Replicació primari-secundari

### Pàgina 12

**Per a parell (peer-to-peer)**

Tots els nodes tenen el mateix nivell jeràrquic, de manera que tothom admet escriptures. En

poder haver-hi escriptures simultànies sobre les mateixes dades en diferents nodes, poden donar-se inconsistència en les dades.

Replicació Peer-to-peer

La replicació de les dades s'utilitza per assolir:

- Escalabilitat, incrementant el rendiment en poder distribuir les consultes en  diferents
nodes, i millorar la redundància en permetre que cada node tingui una  còpia de les
dades.

- Disponibilitat, oferint tolerància a fallades de maquinari o corrupció de la base  de
dades. En replicar les dades podrem tenir una còpia de la base de dades,  donar suport a
un servidor de dades agregats, o tenir nodes com a còpies de  seguretat que poden
prendre el control en cas de fallada.

- Aïllament (la i en ACID - isolation), entès com la propietat que defineix quan i  com en
fer canvis en un node es propaguen a la resta de nodes. Si repliquem les  dades podem
crear còpies sincronitzades per separar processos de la base de  dades de producció,
podent executar informes, analítica de dades o còpies de seguretat en nodes secundaris
de manera que no tingui un impacte negatiu al  node principal, així com oferir un sistema
senzill per separar l'entorn de  producció del de preproducció.

### Pàgina 13

Replicació vs particionat

No cal confondre la replicació (còpia de les dades a diverses màquines) amb el particionat (cada màquina té un subconjunt de les dades). L'entorn més segur i amb millor rendiment és aquell que té les dades particionades i replicades (cada màquina que té un subconjunt de les dades està replicada en 2 o més).

Replicació i particionament - codingexplained.com

### Pàgina 14

**Implantant NoSQL**

Normalment, les empreses començaran amb una prova de baixa escalabilitat d'una base de dades NoSQL, de manera que els permeti comprendre la tecnologia assumint molt poc risc. La majoria de les bases de dades NoSQL també són open-source, i per tant es poden provar sense cap cost extra. Com que tenen uns cicles de desenvolupament més ràpids, les

empreses poden innovar amb més velocitat i millorar l'experiència dels seus clients a un cost més baix.

Escollir la base de dades correcta per al projecte és un tema important. Cal considerar les diferents alternatives a les infraestructures legacy tenint en compte diversos factors:

- escalabilitat o rendiment més enllà de les capacitats del sistema existent.

- identificar alternatives viables respecte del programari propietari.

- incrementar la velocitat i agilitat del procés de desenvolupament.

Així doncs, en triar una base de dades hem de tenir en compte les dimensions següents:

- Model de dades: A triar entre un model documental, basat en columnes, de  grafs o

mitjançant clau-valor.
- Model de consultes: Depenent de l'aplicació, pot ser acceptable un model de

consultes que només accedeix als registres per la clau primària. En canvi, altres
aplicacions poden necessitar consultar diferents valors de cada registre. A més,  si
l'aplicació necessita modificar els registres, la base de dades necessita  consultar les
dades per un índex secundari.
- Model de consistència: Els sistemes NoSQL normalment mantenen múltiples  còpies

de les dades per oferir disponibilitat i escalabilitat al sistema, cosa que  defineix la
consistència del mateix. Els sistemes NoSQL tendeixen a ser  consistents o
eventualment consistents.
- APIs: No hi ha un estàndard per interactuar amb els sistemes NoSQL. Cada  sistema

presenta diferents dissenys i capacitats per als equips de  desenvolupament. La
maduresa d’un API pot suposar una inversió en temps i  diners alhora de
desenvolupar i mantenir el sistema NoSQL.
- Suport comercial i de la comunitat: Els usuaris han de considerar la salut de la

companyia o dels projectes en avaluar una base de dades. El producte ha d'evolucionar i mantenir-se per introduir noves prestacions i corregir errors.  Una base de dades amb una comunitat forta d'usuaris:

- permet trobar i contractar desenvolupadors amb destreses al producte.
- facilita trobar informació, documentació i exemples de codi.

### Pàgina 15

- ajuda les empreses a retenir el talent.
- afavoreix que altres empreses de programari integrin els seus productes

i participin a l'ecosistema de la base de dades. Casos d'ús

Un cop coneixem els diferents sistemes i quins elements pot fer que ens decidim per una o altra solució, convé repassar els casos d'ús més comuns:

- si crearem una aplicació web els camps de la qual siguin personalitzables,

farem  servir una solució documental.
- com una capa de memòria caché, mitjançant un magatzem clau-valor.
- per emmagatzemar arxius binaris sense preocupar-se de la gestió de

permisos  del sistema de fitxers, i poder realitzar consultes sobre les seves
metadades, ja  sigui mitjançant una solució documental o un magatzem
clau-valor.
- per emmagatzemar un enorme volum de dades, on la consistència no és el

més  important, però si la disponibilitat i la capacitat de ser distribuïda, mitjançant  una solució documental o basada en columnes.

### Pàgina 16

**Models de Dades**

La principal classificació dels sistemes de bases de dades NoSQL es realitza respecte dels diferents models de dades:

**Documental**

Mentre les bases de dades relacionals emmagatzemen les dades en files i columnes, les bases de dades documentals fan servir documents. Aquests documents utilitzen una estructura JSON, oferint una manera natural i intuïtiva per modelar dades de manera similar  a l'orientació a objectes, on cada document és un objecte.

Representació d’un document

Els documents s'agrupen en col·leccions o bases de dades, depenent del sistema, cosa que permet agrupar documents.

Els documents contenen un o més camps, on cada camp conté un valor amb un tipus, ja sigui cadena, sencer, flotant, data, binari o array o un altre document. En comptes d'estendre les dades entre múltiples columnes i taules, cada registre i les dades associades s'emmagatzemen de manera unida en un únic document. Això simplifica l'accés a les dades i redueix (i de vegades elimina) la necessitat de joins i transaccions complexes.

Dit d'una altra manera, a les bases de dades documentals, les dades que van juntes i s'empren junts, s'emmagatzemen junts.

### Pàgina 17

**Característiques**

En una base de dades documental, la noció d’esquema és dinàmic: cada document pot contenir diferents camps. Aquesta flexibilitat pot ser útil per modelar dades desestructurades i polimòrfiques, cosa que facilita l'evolució del desenvolupament perquè permet afegir nous camps de manera dinàmica.

Perfectament podem tenir dos documents que pertanyen a la mateixa col·lecció, però amb atributs diferents. Per exemple, un primer document pot ser el següent:

```text
{
"_id": "BW001",
"nombre": "Bruce",
"apellido": "Wayne",
"edad": 35,
"salario": 10000000
}
```

Mentre que un segon document dins de la mateixa col·lecció podria ser:

```text
{
"_id": "JK1",
"nombre": "Joker",
"edad": 34,
"salario": 5000000,
"direccion": {
"calle": "Asilo Arkham",
"ciudad": "Gotham"
},
"proyectos": [
"desintoxicacion-virus",
"top-secret-007"
]
}
```

Normalment, cada document conté un element clau, sobre el qual es pot obtenir un document de manera unívoca. De tota manera, les bases de dades documentals ofereixen un mecanisme complet de consultes, possibilitant obtenir informació per qualsevol camp del document. Alguns productes ofereixen opcions d'indexat per optimitzar les consultes, com ara índexs compostos, dispersos, amb temps de vida (TTL), únics, de text o geoespacials.

A més, aquests sistemes ofereixen productes que permeten analitzar les dades mitjançant funcions d'agregació o implementació de MapReduce. Pel que fa a les modificacions, els documents es poden actualitzar en una única sentència,  sense necessitat de donar embuts per triar les dades a modificar.

### Pàgina 18

**Casos d'ús**

Les bases de dades documentals serveixen per a propòsit general, vàlids per a un ampli ventall d'aplicacions gràcies a la flexibilitat que ofereix el model de dades, cosa que permet

consultar qualsevol camp i modelar de manera natural de manera semblant a la programació orientada a objectes.

Entre els casos d'èxit d'aquests sistemes cal destacar:

- Sistemes de flux d´esdeveniments: entre diferents aplicacions dins d'una  empresa
- Gestors de contingut, plataformes de Blogging: en emmagatzemar els  documents

mitjançant JSON, facilita l'estructura de dades per guardar els  comentaris, registres
d'usuaris, etcètera…
- Analítiques Web, dades a Temps Real: en permetre modificar parts d'un

document, i inserir nous atributs a un document quan es necessita una nova
mètrica
- Aplicacions eCommerce: conforme les aplicacions creixen, l'esquema també ho  fa

Si ens centrem en aquells casos on no convé aquest tipus de sistemes podem destacar:

- Sistemes operacionals amb transaccions complexes.
- Sistemes amb consultes agregades que en modifiquen l'estructura. Si els criteris  de

les consultes no paren de canviar, acabarem normalitzant les dades.

Els productes més destacats són:

- MongoDB: http://www.mongodb.com
- CouchDB: http://couchdb.apache.org

### Pàgina 19

**Clau-Valor**

Un magatzem clau-valor és una simple taula hash on tots els accessos a la base de dades es realitzen a través de la clau primària. Des d'una perspectiva de model de dades, els magatzems de clau-valor són els més bàsics.

El seu funcionament és similar a tenir una taula relacional amb dues columnes, per  exemple id i nom, sent id la columna utilitzada com a clau i nom com a valor. Mentre  que en una base de dades al camp nom només podem emmagatzemar dades de tipus  cadena o numèric, en un magatzem clau-valor, el valor pot ser d'una dada simple o un  objecte. En molts casos, s'emmagatzema un objecte binari BLOB (Binary Large Object). Quan  una aplicació accedeix mitjançant la clau i el valor, s'emmagatzemen el parell d'elements. Si  la clau ja existeix, el valor es modifica.

Representació d'un magatzem clau-valor

El client pot tant obtenir el valor per la clau, assignar un valor a una clau o eliminar una clau  del magatzem. El valor, però, és opac al sistema, el qual no sap que hi ha dins seu, ja que les  dades només es poden consultar per la clau, cosa que pot ser un inconvenient. Així doncs,  l'aplicació és responsable de saber què hi ha emmagatzemat a cada valor.

Per exemple, Riak utilitza el concepte de bucket (cub) com una manera d'agrupar claus, de manera similar a una taula.

Per exemple, Riak permet interactuar amb la base de dades mitjançant peticions HTTP:

### Pàgina 20

curl -v -X PUT <http://localhost:8087/riak/heroes/ace> -H "Content-Type: application/json" -d {"nombre" : "Batman", "color"

: "Negro"}

Alguns magatzems clau-valor, com pot ser Redis, permeten emmagatzemar dades amb

qualsevol estructura, com ara llistes, conjunts, hashes, permetent realitzar operacions com la intersecció, unió, diferència i rang.

```text
Comandes de REDIS
SET nombre "Bruce Wayne"      // String
HSET heroe nombre "Batman"    // Hash – set
HSET heroe color "Negro"
SADD "heroe:amigos" "Robin" "Alfred"   // Set – create/update
Comandes amb Python
import redis
r = redis.Redis()
r.mset({"Croatia": "Zagreb", "Bahamas": "Nassau"})
r.get("Bahamas")
# b'Nassau'
```

Aquestes prestacions fan que Redis s'extrapoleixi a àmbits aliens a un magatzem clau-valor.

Una altra característica que ofereix alguns magatzems és que permeten crear un segon nivell de consulta o fins i tot definir més d'una clau per a un mateix objecte.

Com que els magatzems clau-valor sempre utilitzen accessos per clau primària, de manera general tenen un gran rendiment i són fàcilment escalables.

Si volem que el seu rendiment sigui màxim, es poden configurar perquè mantinguin la informació en memòria i que es serialitzi de manera periòdica, a costa de tenir una consistència eventual de les dades.

**Casos d'ús**

Aquest model és molt útil per representar dades desestructurades o polimòrfiques, ja que

no forcen cap esquema més enllà dels parells de clau-valor. Entre els casos d’ús d’aquests magatzems podem destacar l’emmagatzematge de:

- Informació sobre la sessió de navegació
- Perfils d'usuari, preferències
- Dades de la cistella de la compra
- Registrar dades

### Pàgina 21

Totes aquestes operacions van associades a operacions de recuperació, modificació o

inserció de les dades d'una sola vegada, per això la tria.

En canvi, no convé utilitzar aquests magatzems quan volem fer:

- Relacions entre dades
- Transaccions entre diverses operacions
- Consultes per les dades del valor
- Operacions amb conjunts de claus

Els magatzems més emprats són:

- Riak: https://riak.com
- Redis: http://redis.io
- AWS DynamoDB: http://aws.amazon.com/dynamodb
- Voldemort: http://www.project-voldemort.com/voldemort

**Basat en columnes**

Les bases de dades relacionals utilitzen la fila com a unitat d'emmagatzematge, cosa que permet un bon rendiment d'escriptura. No obstant això, quan les escriptures són ocasionals i és més comú haver de llegir unes quantes columnes de moltes files alhora, és millor utilitzar com a unitat d’emmagatzematge un grups de columnes. És a dir, el que fem és girar el model 90 graus, de manera que els registres s'emmagatzemen a columnes en comptes de fer-ho per files.

Suposem que tenim les dades següents:

Exemple de taula

### Pàgina 22

Depenent de l'emmagatzematge en files o columnes tindríem la representació següent:

Comparació files i columnes

En un format columnar les dades del mateix tipus s'agrupen, cosa que permet codificar les/comprimir-les, cosa que millora el rendiment d'accés i redueix la mida:

Comparació files i columnes

No obstant això, a mesura que s'incrementa la utilització d'anàlisi de dades en memòria, amb solucions com Spark, els beneficis relatius de la base de dades columnars comparades amb les de les bases de dades orientades a files poden arribar a ser menys importants.

**Representació**

Un model basat en columnes es representa com una estructura agregada de dos nivells. El primer nivell format per un magatzem clau-valor, la clau és l'identificador de la fila, i el valor  un nou mapa amb les dades agregades de la fila (famílies de columnes). Els valors del segon  nivell són les columnes. D'aquesta manera, podem accedir a les dades d'una fila o una  determinada columna:

### Pàgina 23

Representació de magatzem basat en columnes

BigTable

Els models de dades basats en columnes es basen en la implementació de Google de la tecnologia BigTable, la qual consisteix en columnes separades i sense esquema, com a mapa  de dos nivells.

Així, els magatzems basats en columnes utilitzen un mapa ordenat multidimensional i distribuït per emmagatzemar les dades. Estan pensats perquè cada fila tingui un gran nombre de columnes (de l'ordre del milió), emmagatzemant les diferents versions que tingui una fila (podent emmagatzemar de l'ordre de milers de milions de files).

Famílies de columnes

Una columna consisteix en una parella name-value, on el nom fa de clau. A més, conté un atribut timestamp per poder expirar dades i resoldre conflictes d'escriptura.

Un exemple de columna podria ser:

```text
{
name: "nombre",
value: "Bruce",
timestamp: 12345667890
}
```

### Pàgina 24

Una fila és una col·lecció de columnes agrupades a una clau.

```text
{
{
name: "nombre",
value: "Bruce",
timestamp: 12345667890
},
{
name: "nombre",
value: "Clark",
timestamp: 12345667891
},
{
name: "nombre",
value: "Barbara",
timestamp: 12345667892
}
}
```

Si agrupem files similars tindrem una família de columnes (similar al concepte de taula):

// familia de columnas { // fila "tim-gordon" : { nombre: "Tim", apellido: "Gordon", ultimaVisita: "2015/12/12" } // fila "bruce-wayne" : { nombre: "Bruce", apellido: "Wayne", lugar: "Gotham" } }

Amb aquest exemple, podem veure com les diferents files de la mateixa taula (família de

columnes) no han de compartir el mateix conjunt de columnes.

A més, les columnes es poden anidar dins d'altres formant super-columnes, on el valor és

un nou mapa de columnes.

```text
{
name: "libro:978-84-16152-08-7",
value: {
autor: "Grant Morrison",
titulo: "Batman - Asilo Arkham",
isbn: "978-84-16152-08-7"
}
}
```

### Pàgina 25

Quan es fan servir super columnes per crear famílies de columnes tindrem una família de super columnes.

En resum, les bases de dades basades en columnes emmagatzemen les dades en famílies de  columnes com a files, les quals tenen moltes columnes associades a l'identificador d'una fila.  Les famílies de columnes són grups de dades relacionades, a les quals normalment s'hi  accedeix de manera conjunta.

A l'hora de consultar les dades, aquestes es poden obtenir per la clau primària de la família. Així doncs, podem obtenir tota una família o la columna d'una família:

// MitjançantCassandra GET Clientes['bruce-wayne']; // familia GET Clientes['bruce-wayne']['lugar']; // columna

Alguns productes ofereixen un suport limitat per a índexs secundaris, però amb restriccions.  Per exemple, Cassandra ofereix el llenguatge CQL similar a SQL però sense joins, ni  subconsultes on les restriccions de where són senzilles:

```text
SELECT * FROM Clientes
SELECT nombre,email FROM Clientes
SELECT nombre,email FROM Clientes WHERE lugar='Gotham'
```

Les actualitzacions es fan en dos passos: primer trobar el registre i segon modificar-lo. En aquests sistemes, una modificació pot suposar una reescriptura completa del registre independentment que hagin canviat uns quants bytes del mateix.

**Casos d'ús**

Les bases de dades columnars s'han fet servir durant dècades oferint beneficis a les aplicacions de negoci modernes, com l'analítica de dades, business intelligence i data warehousing.

Són multipropòsit, encara que el seu ús se centra en el mercat del big data, l'analítica de

dades, els cubs multidimensionals OLAP i/o emmagatzemar metadades i realitzar  analítica en temps real.

A més de poder comprimir les dades, les dades estan autoindexades, cosa que implica que utilitza menys espai en disc, i accelera l'execució de consultes agregades entre múltiples

### Pàgina 26

taules que implica l'ús de joins.

En canvi, no se'n recomana l'ús en aplicacions de processament transaccional (OLTP), ja que  les bases de dades relacionals gestionen millor el processament concurrent i l'aïllament de  les operacions.

Els productes més destacats són:

- HBase : http://hbase.apache.org, el qual es basa en - Hadoop
- Cassandra : http://cassandra.apache.org
- Amazon Redshift: https://aws.amazon.com/ca/redshift/

**Grafs**

Les bases de dades de grafs emmagatzemen entitats i les relacions entre aquestes entitats. Les entitats es coneixen com a nodes, els quals tenen propietats. Cada node és semblant a una instància d'un objecte. Les relacions, també conegudes com a vèrtexs, tenen propietats, i el seu sentit és important.

Representació d'un graf

### Pàgina 27

Els nodes s'organitzen mitjançant relacions que faciliten trobar patrons d'informació entre els nodes. Aquest tipus d’organització permet emmagatzemar les dades una vegada i interpretar les dades de diferents maneres depenent de les seves relacions.

Els nodes són entitats que tenen propietats, com ara el nom. Per exemple, al gràfic cada node té una propietat name. També podem veure que les relacions tenen tipus, com  ara label, since, etc… Aquestes propietats permeten organitzar els nodes. Les relacions poden tenir múltiples propietats, i a més tenen direcció, de manera que si volem incloure bidireccionalitat hem d'afegir dues relacions en sentits oposats. Tant els nodes com les relacions tenen un atribut id que els identifica.

Per exemple, podem començar a crear el graf anterior mitjançant Neo4J de la següent manera:

Node alice = graphDb.createNode(); alice.setProperty("name", "Alice");

Node bob = graphDb.createNode(); bob.setProperty("name", "Bob");

alice.createRelationshipTo(bob, FRIEND);

bob.createRelationshipTo(alice, FRIEND);

Els nodes permeten tenir diferents tipus de relacions entre ells i així representar relacions entre les entitats del domini, i tenir relacions secundàries per a característiques com a categoria, camí, arbres de temps, llistes enllaçades per a accés ordenat, etcètera… Al no existir un límit en el nombre ni el tipus de relacions que pot tenir un node, totes es poden representar a la mateixa base de dades.

**Traversing**

Un cop tenim creat un graf de nodes i relacions, podem consultar el graf de moltes maneres;  per exemple "obtenir tots els nodes que són membres del grup d'escacs i que tenen més de  20 anys". Realitzar una consulta es coneix com fer un traversing (recorregut) del mateix.

Un exemple de traversing mitjançant Neo4J seria:

Node ajedrez = nodeIndex.get("name", "chess").getSingle(); allRelationships = ajedrez.getRelationships(Direction.INCOMING);

Un avantatge a destacar de les bases de dades basades en grafs és que podem canviar els requisits de traversing sense haver de canviar els nodes o les seves relacions.

A les bases de dades de grafs, recórrer les relacions és molt ràpid, ja que no es calculen en

### Pàgina 28

temps de consulta, sinó que es persisteixen com una relació, i per tant no cal fer cap càlcul.

En canvi, en una base de dades relacional, per crear una estructura de graf es realitza per a una relació senzilla (Qui és el meu cap?). Per poder afegir altres relacions necessitem molts canvis a l'esquema i traslladar dades entre taules. A més, necessitem per endavant saber quines consultes volem fer per modelar les taules i les relacions d'acord amb les consultes.

Així, aquests sistemes ofereixen models rics de consultes on es poden investigar les

relacions simples i complexes entre els nodes per obtenir informació directa i indirecta de les dades del sistemes. Els tipus d’anàlisi que es realitzen sobre aquests sistema se cenyeixen als tipus de relació existent entre les dades.

**Casos d'ús**

Mentre que el model de grafs no és molt intuïtiu i té una corba d'aprenentatge important, es pot utilitzar en un gran nombre d'aplicacions.

El seu atractiu principal és que faciliten emmagatzemar les relacions entre entitats d'una aplicació, com per exemple en una xarxa social, o les interseccions existents entre carreteres. És a dir, s'utilitzen per emmagatzemar dades que es representen com a nodes interconnectats.

Per tant, els casos d’ús són:

- Dades connectades: xarxes socials amb diferents tipus de connexions entre

els  usuaris.
- Enrutament, lliurament o serveis basats en la posició: si les relacions

emmagatzemen la distància entre els nodes, podem fer consultes sobre
llocs  propers, trajecte més curt, etc…
- Motors de recomanacions: de compres, de llocs visitats, etc…

En canvi, no se'n recomana l'ús quan necessitem modificar tots o un subconjunt d'entitats, ja que modificar una propietat a tots els nodes és una operació complexa.

Els productes més destacats són:

- Neo4j: http://neo4j.com
- ArangoDB: https://www.arangodb.com/
- Apache TinkerPop: https://tinkerpop.apache.org/
- Amazon Neptune: https://aws.amazon.com/ca/neptune/

### Pàgina 29

**Consistència**

En un sistema consistent, les escriptures d'una aplicació són visibles a les consultes següents. Amb una consistència eventual, les escriptures no són visibles immediatament.

Per exemple, en un sistema de control d'estoc, si el sistema és consistent, cada consulta obtindrà l'estat real de l'inventari, mentre que si té consistència eventual, pot ser que no sigui l'estat real en un moment concret però s'acabarà sent en breu.

**Sistemes consistents**

Cada aplicació té diferents requisits per a la consistència de les dades. Per a moltes aplicacions, és imprescindible que les dades siguin consistents en tot moment. Com que els equips de desenvolupament han estat treballant amb un model de dades relacional durant dècades, aquest enfocament sembla natural. No obstant això, altres vegades, la consistència eventual és una ensopegada acceptable si comporta més flexibilitat en la disponibilitat del sistema.

Les bases de dades documentals i de grafs poden ser consistents o eventualment consistents. Per exemple, MongoDB ofereix una consistència configurable. Per defecte, les dades són consistents, de manera que totes les escriptures i lectures es realitzen sobre la còpia principal de les dades. Però com a opció, les consultes de lectura, es poden fer amb les còpies secundàries on les dades tindran consistència eventual. L'elecció de la consistència es fa a nivell de consulta.

**Sistemes de consistència eventual**

Amb els sistemes eventualment consistents, hi ha un període de temps en què totes les

còpies de les dades no estan sincronitzades. Això pot ser acceptable per a aplicacions de només-lectura i magatzems de dades que no canvien freqüentment, com els fitxers històrics. Dins del mateix sac podem ficar les aplicacions amb alta taxa d'escriptura on les lectures siguin poc freqüents, com ara un fitxer de log.

Un exemple clar de sistema eventualment consistent és el servei DNS, on després de registrar un domini, pot trigar diversos dies a propagar les dades a través d'Internet, però sempre estan disponibles encara que contingui una versió antiga de les dades.

Pel que fa a les bases de dades NoSQL, els magatzems de clau-valor i els basats en columnes  són sistemes eventualment consistents. Aquests han de suportar conflictes a les

### Pàgina 30

actualitzacions de registres individuals.

Com que les escriptures es poden aplicar a qualsevol còpia de les dades, pot passar, i no seria gaire estrany, que hi hagués un conflicte d'escriptura.

Alguns sistemes com Riak utilitzen vectors de rellotge per determinar l'ordre dels

esdeveniments i assegurar que l'operació més recent guanya en cas d'un conflicte. Altres sistemes com CouchDB, retenen tots els valors conflictius i permeten a l'usuari

resoldre el conflicte. Un altre enfocament seguit per Cassandra senzillament assumeix que el valor més gran és el correcte.

Per aquests motius, les escriptures tendeixen a comportar-se bé en sistemes eventualment consistents, però les actualitzacions poden comportar sacrificis que compliquen l’aplicació.

### Pàgina 31

**Teorema de CAP**

Proposat per Eric Brewer l'any 2000, prova que podem crear una base de dades distribuïda que esculli dues de les tres característiques següents:

**● Consistència: les escriptures són atòmiques i totes les peticions posteriors**

obtenen el nou valor, independentment del lloc de la petició.

**● Disponibilitat (Available): la base de dades tornarà sempre un valor. A la**

pràctica vol dir que no hi ha downtime.

**● Tolerància aParticions: el sistema funcionarà fins i tot si la comunicació amb**

un servidor s'interromp de manera temporal (per això, ha de dividir dades entre  diferents nodes). És a dir, implica que es poden rebre lectures des d'uns nodes  que no contenen informació escrita a d'altres.

En altres paraules, podem crear un sistema de base de dades que sigui consistent i tolerant a particions (CP), un sistema que sigui disponible i tolerant a particions (AP) o un sistema que sigui consistent i disponible (CA). Però no és possible crear una base de dades distribuïda que sigui consistent, disponible i tolerant a particions alhora.

### Pàgina 32

El teorema CAP és útil quan considerem el sistema de base de dades que necessitem, ja que  ens permet decidir quina de les tres característiques descartarem. L'elecció realment se centra entre la disponibilitat i la consistència, ja que la tolerància a les particions és una decisió d'arquitectura (sigui distribuïda o no).

Tot i que el teorema dicti que si en un sistema distribuït triem disponibilitat no podem tenir

consistència, encara podem obtenir consistència eventual. És a dir, cada node sempre estarà  disponible per servir peticions, encara que aquests nodes no puguin assegurar que la  informació que contenen sigui consistent (però si força precisa), en algun moment ho serà.

Algunes bases de dades tolerants a particions es poden ajustar per ser més o menys

consistents o disponibles a nivell de petició. Per exemple, Riak treballa així, permetent als clients decidir en temps de petició quin nivell de consistència necessiten.

**Classificació segons CAP**

El gràfic següent mostra com depenent d'aquests atributs podem classificar els sistemes NoSQL:

Classificació segons CAP

### Pàgina 33

Així doncs, les bases de dades NoSQL es classifiquen en:

- CP: Consistent i tolerants a les particions. Tant MongoDB com HBase són CP, ja  que

dins d'una partició poden no estar disponibles per respondre una  determinada
consulta (per exemple, evitant lectures als nodes secundaris), encara que són
tolerants a fallades perquè qualsevol node secundari es pot  convertir en principal i
assumir el rol del node caigut.
- AP: Disponibles i tolerants a particions. DynamoDB permet replicar les dades  entre

els seus nodes encara que no garanteix la consistència en cap dels seus  servidors.
- CA: Consistents i disponible. Aquí és on situaríem els SGDB relacionals. Per

exemple, PostgreSQL és CA (encara que ofereix un producte complementari per donar suport al particionat, com PgCluster), ja que no distribueixen les dades i  per tant la partició no és restricció.

El millor és que la gran majoria de sistemes permeten configurar-se per canviar el seu tipus CAP, cosa que permet que MongoDB passi de CP a AP , o CouchDB d'AP a CP.

**BASE**

De forma anàloga al model transaccional ACID per a les bases de dades relacionals que donen suport a la transaccionalitat oferint en tot moment un sistema consistent, les bases de dades distribuïdes segueixen el model transaccional BASE, que se centra en l'alta disponibilitat i significa:

- Bàsicament disponible (Basically Available): la base de dades sempre respon a  les

sol·licituds rebudes, ja sigui amb una resposta exitosa o amb un error, encara  que el
sistema suporti la tolerància a particions (de manera que caigui algun no  estigui
accessible per problemes de la xarxa). Això puc implicar lectures des de  nodes que
no han rebut la darrera escriptura, de manera que el resultat pot no  ser consistent.
- Estat tou (Soft State): la base de dades es pot trobar en un estat inconsistent  quan

es produeix una lectura, de manera que és possible fer dues vegades la  mateixa
lectura i obtenir dos resultats diferents tot i que no hi ha hagut cap  escriptura entre
les dues operacions, sinó que l'escriptura s'havia fet abans en el  temps i no s'havia
persistit fins aquell moment.
- Consistència eventual (Eventual consistency): després de cada escriptura, la

consistència de la base de dades només s'assoleix un cop el canvi ha estat  propagat a tots els nodes. Durant el temps que triga a produir-se la consistència,  observem un estat tou de la base de dades.

Una base de dades que segueix el model transaccional BASE prefereix la disponibilitat abans que la consistència (és a dir, des del punt de vista del teorema CAP és AP).

### Pàgina 34

**Referències**

- Next Generation Databases: NoSQL, NewSQL i Big Data
- NoSQL Distilled: El Brief Guide per l'Emerging World of Polyglot Persistence

- Row vs Column Oriented Databases

- Understanding Database Sharding
- Aitor Medrano Apuntes Curso BigData

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
