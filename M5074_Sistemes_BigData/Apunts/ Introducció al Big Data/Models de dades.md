# Models de dades

**Mòdul:** M5074 — Sistemes de BigData  

> Apunts d’estudi amb síntesi, exemples complementaris i contingut textual del PDF reorganitzat per pàgines. Les dades numèriques i les previsions històriques del material no s’han actualitzat.

## Models de dades: síntesi complementària

El PDF inclou primer la història de les bases de dades i després els models. Un model de dades és una abstracció de la realitat: selecciona els elements necessaris, les seves relacions i les regles que han de complir.

| Nivell | Pregunta | Exemple |
|---|---|---|
| Conceptual | Quines entitats i relacions existeixen? | Client realitza comanda |
| Lògic | Com es representen les dades? | Taules CLIENT i COMANDA |
| Físic | Com es desen i s'hi accedeix? | Fitxers, índexs, particions |

| Model | Estructura | Cas adequat |
|---|---|---|
| Jeràrquic | Arbre pare-fill | Jerarquia organitzativa |
| Xarxa | Registres amb diversos vincles | Relacions múltiples |
| Relacional | Taules, claus i restriccions | Gestió transaccional |
| Objectes | Objectes i tipus complexos | Dominis amb estructures riques |
| Documents | Documents JSON/BSON | Catàleg variable |
| Clau-valor | Clau única i valor | Sessions i memòria cau |
| Famílies de columnes | Files amb famílies de columnes | Escriptures distribuïdes |
| Grafs | Nodes i arestes | Relacions entre persones o sistemes |

### ACID i CAP

ACID: atomicitat (tot o res), consistència (respectar invariants), aïllament (control de concurrència) i durabilitat (persistència de confirmacions). CAP: consistència de lectura, disponibilitat i tolerància a particions. Durant una partició de xarxa, no es poden garantir simultàniament la consistència forta i la disponibilitat de totes les peticions. La disponibilitat de CAP no és simplement retornar qualsevol error. ACID i CAP no són equivalents; SQL i NoSQL tampoc determinen per si sols aquestes garanties.

Cas del PDF: reserves d'apartaments amb nodes a Europa i Amèrica. Si es talla la comunicació, un enfocament CP pot rebutjar o ajornar algunes reserves per impedir dobles assignacions. Un enfocament AP pot acceptar operacions i resoldre conflictes posteriorment. El negoci ha de decidir quin cost és acceptable.

## Repàs actiu

- Quin nivell és independent de l'emmagatzematge? El conceptual i, en gran mesura, el lògic.
- Què representa una clau forana? Una referència a una clau d'una altra taula.
- Què obliga a triar CAP durant una partició? Entre consistència forta i disponibilitat.
- NoSQL elimina sempre ACID? No, depèn del sistema i de l'abast de les transaccions.


---

## Desenvolupament extens del material original

Aquesta part conserva el contingut textual de la font per facilitar el repàs detallat; els exemples de la síntesi anterior són ampliacions didàctiques.

> Aquest PDF conté dues presentacions: història de les bases de dades (p. 1–15) i models de dades (p. 16–30). Es mantenen totes dues.


## Pàgina 2 del PDF

### Objectius

- Conèixer la evolució de les bases de dades

- Biografia de les persones més influents en BD

- Bases de dades SQL / NO SQL

- Nous paradigmes


## Pàgina 3 del PDF

History of Databases

https://www.youtube.com/watch?v=KG-mqHoXOXY

https://www.youtube.com/watch?v=KG-mqHoXOXY


## Pàgina 4 del PDF

### Història de les Bases de Dades

- La història de les bases de dades comença, quan s’utilitzà aquest terme per primera vegada l’any 1963 als Estats Units; no obstant, segles abans ja s’aplicava la base de dades per recol·lectar informació amb la diferencia que es feia de manera manual.

Automàtic o pseudo-automàtic

Manual


## Pàgina 5 del PDF

### Història de les Bases de Dades(50s)

- Dècada dels 50s: -> Fitxers

### Una aplicació treballava amb pocs fitxers per

### generar un nou fitxer (processos batch)

### Es treballava amb cintes magnètiques que

### es llegien de forma seqüencial

CompteCorrent

Número_compte

DNI

Nom_client

Cognoms_client

Adreça_client Telèfon

Saldo_actual Ingressos

Préstecs

Número_préstec

Número_compte DNI

Nom_client

Cognoms_client

Adreça_client

Telèfon

Data_alta_préstec

Data_venciment

Redundància!

No Integritat

No Accés concurrent

No Seguretat

Poca flexibilitat (calia reescriure

les aplicacions si hi havia canvi

en les dades, en les consultes...)

...

Exemple: entitat bancària:


## Pàgina 6 del PDF

### Història de les bases de dades(60s)

- Dècada dels 60s -> BD Jeràrquiques i en Xarxa

- El 1961 Charles Bachman va dissenyar el primer SGBD generalitzat. El magatzem de dades integrats (Integrated Data Store, IDS) de General Electric. La idea fundacional de les Base de Dades (en realitat els SGBD) era solucionar tots els problemes derivats de l’ús aïllat dels diferents fitxers.

- Sistemes centralitzats: gran ordinador (mainframes) i terminals “tontos”

- Van aparèixer les primeres bases de dades basades en el Model de dades jeràrquic i en xarxa.

- Les BD jeràrquiques emmagatzemen la informació en una estructura jeràrquica que podem imaginar amb una forma d’arbre invertit, on cada node pare pot tenir diferents fills. El node superior, que no té pare, es coneix com a arrel. I els nodes que no tenen fills s’anomenen fulles.

- Les BD en xarxa, semblant al model jeràrquic, amb registres interrelacionats mitjançant una estructura en forma d’arbre invertit, però més flexible, ja que permetia que els nodes tinguessin més d’un sol pare.

Charles Bachman


## Pàgina 7 del PDF

### Història de les bases de dades(70s)

- Anys 1970-72

- Edgar Codd (IBM) proposa el  Model de Dades Relacional. es basa en la lògica de predicats i en la teoria de conjunts (àrees de la lògica i de les matemàtiques).

Actualment, és el sistema més àmpliament utilitzat per modelitzar dades.

- Codd va definir un conjunt de 13 regles/lleis (0-12) per establir les característiques que ha de tenir una base de dades relacional. Actualment, tots els SGBD implementen aquestes regles (Wiki cast).

- Tal i com hem dit durant aquesta dècada i gràcies a Codd es van crear els dos SGBD: Relational Software System i System R, creat per IBM i utilitzant el llenguatge de consultes SEQUEL essent el precursor del llenguatge SQL.

- Dècada dels 70s -> Model Relacional

Edgar Frank Codd

- Any 1976

El doctor Peter Chen (Wiki en) va proposar un model conceptual anomenat Entitat-Relació (Entity-Relationship / ER) per tal de dissenyar Base de Dades.

Peter Chen


## Pàgina 8 del PDF

### Història de les bases de dades (70s)

- Dècada dels 70s -> SGBD

### El programari de gestió de fitxers era massa senzill:

- Tractament d’interrelacions no estava suportat.

- Varis usuaris no podien actualitzar dades a l’hora.

Durant la 2ª meitat dels anys 70 sorgeix un programari més sofisticat: els DataBase Management System (DBMS) o Sistemes Gestors de Bases de Dades (SGBD) que permetia resoldre aquestes limitacions.

### Neix Oracle, el SGBD més important en l’actualitat.


## Pàgina 9 del PDF

### Història dels SGBD (80s)

- Dècada dels 80s

- Es consolida el model relacional com la base teòrica dels SGBDs Comercials.

- Durant la dècada dels 80 IBM llança el seu motor de base de dades DB2 basant-se amb el seu System R.

- Encara que el sistema relacional s’inventés en la dècada anterior, és en aquesta a on agafa més volada i es postula com a principal model de dades per moltes empreses utilitzant els SGBD relacionals.

- Una anys més tard, IBM crea el llenguatge SQL (Structured Query Language), un potent llenguatge de consultes per manipular la informació de base de dades relacionals.

- El 1986, l'Institut Nacional Nord-americà de Normalització (American National Standards Institute, o ANSI, en anglès) va publicar les primeres normes que enunciaven la sintaxi i la semàntica de l'SQL i aquest es converteix en el llenguatge estàndard de les BD relacionals.


## Pàgina 10 del PDF

### Història dels SGBD (90s)

- Dècada dels 90s

- Els fabricants de SGBD consoliden els seus productes i proporcionen extensions pel suport de nous tipus de dades (imatges, multimèdia,...) SGBD són el pilar de molts sistemes Client / Servidor a través d’Internet

- Apareixen els primers prototips de SGBD orientats a objectes (Object Database Management  Systems, ODBMS, XML, documentals, Datawarehouse, Geolocalització...

- A mitjans del 90s, IBM treu una versió de DB2 capaç de dividir una base de dades enorme en varis servidors comunicats per línies de gran velocitat, creant d’aquesta manera les base de dades paral·leles.

- A finals de dècada IBM i Oracle incorporen a les seves BD la capacitat de manipular objecte, creant així, les base de dades orientades a objectes. Aquestes base de dades orientades a objectes es basen en la existència d’objectes persistents que s’emmagatzemen per el seu processament mitjançant programes orientats a objectes. En comptes d’emmagatzemar relacions i taules.

- Finalment, durant els anys noranta, la implantació arreu de les BD, fins i tot en petits sistemes personals, va motivar l'aparició dels anomenats llenguatges de quarta generació ( fourth generation languages, o 4GL, en anglès), els quals es continuen utilitzant en l'actualitat.


## Pàgina 11 del PDF

### Història dels SGBD (Actualitat)

- Actualitat

- Tot i que a dia d’avui els sistemes relacionals encara són els que  predominen en el mercat i la gran majoria d’aplicacions els utilitzen, en la  última dècada estan prenent força un nou tipus de base de dades  anomenades NoSQL (MongoDB, Hadoop/Hbase, Cassandra, CouchDB, Riak...)

- Capacitat de tractar grans volums de dades de forma òptima

- Escalabilitat

- Exemple: Facebook, Amazon, Google...

- Un altre paradigma que ha aparegut recentment es el cloud computing, on tenim no hem fer inversions en l’adquisició de SGBD i es fa un pagament per ús.

- BigData


## Pàgina 12 del PDF

### Evolució dels SGBD (NoSQL)

### Panorama actual NoSQL Databases

El terme NoSQL sobre l’any 1998 s’utilitzava per referenciar a bases de dades relacionals de codi obert que no utilitzava llenguatge de consulta SQL. A partir del 2009 s’utilitza aquest terme per bases de dades distribuïdes de codi obert no relacionals.

Dintre de totes les implementacions actuals de base de dades NoSQL es troben algunes que no utilitzen SQL com MongoDB que utilitza JSON, per hi ha altres que continuen utilitzant-ho com BigTable(GQL)

El terme NoSQL en bases de dades, intenta resoldre les limitacions dels models relacionals en qüestió d'emmagatzemament massiu de dades on es necessita tenir servidors molts potents i amb carrega balancejada.


## Pàgina 13 del PDF

### Evolució dels SGBD (noSQL)

### Exemples de NoSQL Databases

MongoDB

- És la base de dades NoSQL líder i permet a empreses ser més àgils i escalables.

- Ha estat creada per brindar rendiment i gran disponibilitat.

- Està orientada a documents, els quals són emmagatzemats en BSON, que és una representació binària de JSON.

- Utilitzat per companyies de contes com SourceForge, Foursquare, MTV, Disney, IGN, Guardian, NYTimes, Doodle.

Hadoop/Hbase

- Hadoop és un framework que permet el processament de grans volums de dades a través de

clusters.

- És un sistema distribuït que utilitza una arquitectura Master-Slave, usant per emmagatzemar el seu

Hadoop Distribuite File System (HDFS) i algoritmes de MapReduce per fer càlculs.

- HBase és la base de dades de Hadoop, la qual no admet SQL i no segueix l' esquema relacional. La

utilitzen Amazon, Adobe, AOL, Ebay, Facebook, IBM, Microsoft, Twitter, Yahoo.


## Pàgina 14 del PDF

### Pregunta

- Perquè creieu que van aparèixer les bases de dades i la necessitat d’organitzar

la informació?


## Pàgina 15 del PDF

### BIBLIOGRAFIA I WEBGRAFIA

- Biografia Charles Bachman, Wikipedia, https://es.wikipedia.org/wiki/Charles_Bachman

- Biografia Peter Chen, Wikipedia, https://es.wikipedia.org/wiki/Peter_Chen

- Biografia Edgar Frank Codd, Wikipedia, https://es.wikipedia.org/wiki/Edgar_Frank_Codd


## Pàgina 16 del PDF

Cicle: ASIX-DAW-DAM-CEIABD

Curs: 2025/2026

Mòdul: M0372/M0377 Base de dades

M5074 Introducció al BigData

### Models de dades


## Pàgina 17 del PDF

### Objectius

- Definició dels models de dades

- Models de dades més utilitzats

- Eines per treballar amb models de dades

- Separació entre el model conceptual, d’implementació o lògic i el físic


## Pàgina 18 del PDF

Data models

### Vídeo

https://www.youtube.com/watch?v=zTcUj4xTnnA

https://www.youtube.com/watch?v=zTcUj4xTnnA


## Pàgina 19 del PDF

### Models de dades

- Una BD és una representació de la realitat. És a dir, un model de la realitat. Nosaltres volem transformar la realitat i plasmar-la en un entorn el qual el puguem tractar manipular i gestionar.

- Model de dades conceptual: model de representació d'alt nivell capaç de representar part de la realitat i sense dependre de cap tipus de llenguatge. Per exemple ER/ERE, UML, etc...

- Model de dades d'implementació / lògic: Conceptes que els usuaris poden entendre, però no estan massa allunyats de l'organització de dades físiques. S'amaguen alguns detalls d'emmagatzematge. Per exemple: model jeràrquic, model de xarxa, model relacional, model relacional amb objectes,..

- Per exemple, el component fonamental per a modelar en un SGBD relacional són les taules, però en altres tipus de SGBD s’utilitzen altres components.

- Model de dades físic: Conceptes a baix nivell que descriuen en detall de quina manera s'emmagatzemen les dades.


## Pàgina 20 del PDF

### Models de dades


## Pàgina 21 del PDF

### Eines models de dades

- Estructures de dades amb les quals es pot construir la BD: taules, arbres, etc..

- Diferents tipus de restriccions ( o regles) d’integritat que el SGBD haurà de fer complir a les dades: dominis, claus, etc..

- Tot un seguit d’operacions per a treballar amb les dades. Per exemple, en el model relacional l’operació SELECT per seleccionar o llegir files que compleixen una condició. Un exemple d’operació dels models jeràrquic i en xarxa podria ser la que ens diu si un determinat registre té fills o no.


## Pàgina 22 del PDF

### Models de Base de dades

Els models de dades més utilitzats al llarg del temps han estat els següents, exposats en ordre d’aparició:

- Model Jeràrquic: Tal i com hem explicat en l’apartat d’història el primer model de BD utilitzat va aparèixer a principis dels anys seixanta i va ser el model jeràrquic.

Les seves estructures són registres interrelacionats en forma d’arbres. El SGBD clàssic d’aquest model és l’IMS/DL1 d’IBM. El model jeràrquic va ser desenvolupat per permetre la representació de situacions de la vida real a on predominen les relacions de tipus 1:N (Un curs(1) hi ha diferent alumnes(N))

- Model En xarxa: El model de dades en xarxa representa les entitats en forma de nodes d’un graf i les relacions entre aquestes mitjançant arcs que uneixen els diferents nodes. Amb aquest model es millorava l’anterior de tal manera que es donava una solució més eficient al problema de redundància de dades, però tot i així la dificultat d’administrar la informació d’una base de dades en xarxa ha significa que els seus usuaris siguin purament tècnics.


## Pàgina 23 del PDF

### Models de Base de dades

- Model Relacional :els models pre-relacionals i el model relacional és que aquest es limita al nivell lògic, no fa absolutament cap consideració sobre les representacions físiques i d’aquesta forma aconsegueix una independència física de dades total. Tal i com hem dit anteriorment aquest model va ser introduït per Codd (1970). Així com els models pre-relacionals (jeràrquic i en xarxa) les estructures de dades consten de dos elements bàsics, els registres i les interrelacions, en el model relacional la forma informal d’un sol element, la taula, formada per files I columnes. Les interrelacions s’han de modelitzar utilitzant les taules.

- Model Orientat a Objectes : Els últims anys s’han estès el model de BD relacional amb objectes. Es tracta d’ampliar el model relacional, afegint-hi la possibilitat que els tipus de dades siguin tipus abstractes de dades, TAD. Des de fa poc, han entrat en joc els SGBD anomenats noSQL considerades la pròxima generació de SGBD amb els següents punts característics: no relacionals, distribuïdes, no tenir un esquema fix, open-source (algunes), fàcilment escalables de forma horitzontal.


## Pàgina 24 del PDF

### Models de Base de dades - NoSQL

- Des de fa poc, han entrat en joc els SGBD anomenats noSQL considerades la pròxima generació de SGBD amb els següents punts característics: no relacionals, distribuïdes, no tenir un esquema fix, open-source (algunes), fàcilment escalables de forma horitzontal.

Per què NoSQL?

- La majoria dels SGBD clàssics es basen en transaccions per tal de garantir la integritat de les dades. Això assegura la consistència de les dades en totes les situacions de gestió de les dades de forma concurrent. Aquestes característiques transaccionals també conegudes com ACID (Atomicity, Consistency, Isolation, Durability) fan que no sigui fàcil ampliar-los i escalar-los tal com es demostra en el teorema CAP.

- Teorema de CAP

https://es.wikipedia.org/wiki/Teorema_CAP

https://www.youtube.com/watch?v=Jw1iFr4v58M


## Pàgina 25 del PDF

### Models de Base de dades - NoSQL

En informàtica teòrica, el teorema CAP (Consistency, Availability, Partition Tolerance), també conegut com a teorema de Brewer (Eric Brewer), formula que és impossible garantir simultàniament les tres característiques següents en una aplicació distribuïda:

- Consistència: Tots els nodes veuen la mateixa dada al mateix temps.

- Disponibilitat: La garantia que cada petició a un node rep una resposta de si ha tingut èxit o a fallat.

- Tolerància a la partició: El sistema continua operant malgrat la partició arbitrària a causa d'errors en la xarxa i això és totalment transparent pels clients

Molts del SGBD NoSQL, s’han preocupat més per tenir una alta disponibilitat i partionat disminuint les seves característiques de Consistència/Coherència.

Un dels principals objectius dels sistemes NoSQL és l’escalabilitat horitzontal (augmentar el número de màquines) i per fer això es necessita d’una forta tolerància de partició de xarxa que requereix renuncia a qualsevol consistència o disponibilitat.


## Pàgina 26 del PDF

### Aplicació distribuïda de reserves

- Per exemple imaginem que tenim una aplicació distribuïda de reserves

### d'apartaments .

- Per millorar el rendiment tenim la base de dades distribuïda en dos continents:

Europa i Amèrica.

- Imaginem que la comunicació entre Europa i Amèrica falla. Què fem amb els

clients que volen fer una reserva en el mateix apartament? Els deixem fer

reserves o no? Què premiem?


## Pàgina 27 del PDF

### Aplicació distribuïda de reserves

- Consistència: No deixem fer la reserva, perquè no sabem si Europa o Amèrica

tenen una reserva per aquell apartament concret.

- Disponibilitat: Deixem fer la reserva i ja arreglarem els possibles problemes de

consistència més endavant.

Important: ÉS EL NEGOCI/CLIENT QUE DECIDIRÀ QUÈ VOL FER!!!


## Pàgina 28 del PDF

### Relacional vs NoSQL

### Quan utilitzar Relacional?

- Estem al davant d’una mitjana o gran escala de base de dades (10-100GB) amb poca concurrència (cents d’usuaris com a màxim);

- Quan necessitem de ACID, especialment l’Atomicitat i la Consistència; Les dades tenen moltes relacions entre elles (jerarquies, mestre-esclau, etc..);

- Quan volem emmagatzemar una àmplia varietat de dades

en cents o milers de taules normalitzades.

Els sistemes relacions estan dissenyats per ser escalats verticalment i de bon inici necessiten màquines amb molta quantitat de memòria, ràpid I/O throughput mitjançant SANs i SSDs. S’escalen ocasionalment a través de clustering i partició de les dades

### Quan utilitzar NoSQL?

- Volem implementar a gran escala una base de dades d’alta concurrència (cents de GB, milers d’usuaris).

- No requerim de les regles ACID

- No requerim de relacions i restriccions a l’esquema de dades

- Quan utilitzem poques taules (5-10 taules en el model relacional).

- Quan volem implementar alta disponibilitat amb costos baixos.

Aquests sistemes són bons en molts dels llocs web (web sites).

Per exemple, Google, Twitter Creieu que és realment

important si es retrassen uns segons alguns tweets o fins i tot que es perdin? I si Google no mostra la informació de resultats de l’última pàgina web que s’ha creat o ell ha escanejat? O per exemple si els resultats de Google perd algun enllaç pel camí?


## Pàgina 29 del PDF

### Classificació bases de dades NoSQL

### Si considerem el Teorema CAP trobem 4 tipus de SGBD:

Orientats a columnes

- Aquest tipus de base de dades estan pensades per realitzar consultes i agregacions sobre grans quantitats de dades. El seu model de dades és similar al de les BD relacionals, però emmagatzemen columnes de dades en comptes de registres.

- Exemples: HBase, Cassandra (aquesta és un híbrid entre orientada a columnes i clau-valor).

Orientats a documents

- Són SGBD que gestionen dades semi estructurades. És a dir documents. Aquest documents normalment són formats estàndard (XML, JSON, ...)

- Exemples: MongoDB, CouchDB. (JSON document)

Orientats a Clau-Valor

- Aquestes són les més senzilles d’entendre. Simplement guarden una dada (string, enter, JSON) mitjançant una clau única. Cada vegada que volem fer referència aquella dada ho hem de fer mitjanç ant aquesta clau.

- Exemples: DynamoDB, Redis, Memcaché (només a

memòria principal i no es consideraria SGBD).

Graf

- Basades en la teoria de grafs utilitzant nodes i arestes per representar les dades emmagatzemades. Són molt útils per guarda informació en models amb moltes relacions, com xarxes, I connexions socials. Fan pensar amb els models de xarxa.

- Exemples: Infinite Graph, Neo4j, MongoDB


## Pàgina 30 del PDF

### BIBLIOGRAFIA I WEBGRAFIA

- Batini, C.; Ceri, S.; Navathe, S.B. (1992). Conceptual Database Design: An Entity-Relationship Approach.

Reading, Massachusetts: Addison Wesley.

- Teorey, T.J. (1999). Database Modeling & Design. The Fundamental Principles (3a ed.). San Francisco: Morgan

Kaufmann Publishers, Inc.

- Teorema de CAP https://es.wikipedia.org/wiki/Teorema_CAP

- Video funcionament teorema CAP, Setembre 2023, https://www.youtube.com/watch?v=Jw1iFr4v58M

---

*Font: material docent indicat a la capçalera. Adaptació per a estudi personal.*
