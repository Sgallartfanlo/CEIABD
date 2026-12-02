# Emmagatzematge de dades NOSQL

**Mòdul:** M5074 – Sistemes de BigData  

## Índex

- [1. Qüestionari sobre NoSQL](#1-qüestionari-sobre-nosql)
- [2. El moviment NewSQL](#2-el-moviment-newsql)
- [3. Resum comparatiu](#3-resum-comparatiu)
- [4. Exercicis de repàs](#4-exercicis-de-repàs)
- [5. Conclusions](#5-conclusions)

## Objectius

- Comprendre el significat de NoSQL i el seu paper dins del Big Data.
- Diferenciar replicació i particionament.
- Escollir un model de dades segons les necessitats d'una aplicació.
- Entendre la persistència poliglota i el teorema CAP.
- Comparar SQL, NoSQL i NewSQL, especialment CockroachDB i VoltDB.

---

## 1. Qüestionari sobre NoSQL

### 1.a. Què significa el prefix No de l'acrònim NoSQL?

**Resposta de la pràctica:** NoSQL significa *Not Only SQL*, és a dir, «No només SQL». Aquestes tecnologies complementen o ofereixen alternatives als sistemes relacionals tradicionals, amb un èmfasi habitual en la flexibilitat, l'escalabilitat i la disponibilitat.

#### Ampliació: per què apareix NoSQL?

Les aplicacions web, els sensors IoT i els serveis distribuïts generen grans volums de dades amb estructures i patrons d'accés diversos. Una única estructura relacional no sempre és l'opció més eficient per a totes aquestes càrregues.

NoSQL engloba diverses famílies de bases de dades, no un únic producte ni un únic llenguatge de consulta. Alguns motors NoSQL ofereixen transaccions ACID; per tant, no s'ha d'identificar NoSQL automàticament amb absència de consistència o atomicitat.

| Família | Unitat principal | Exemple | Cas d'ús |
|---|---|---|---|
| Documental | Document JSON/BSON | MongoDB | Catàlegs i continguts |
| Clau-valor | Parella clau-valor | Redis | Sessions i memòria cau |
| Columnes amples | Particions amb files ordenades | Cassandra, HBase | Telemetria i historials |
| Grafs | Nodes i relacions | Neo4j | Recomanacions i xarxes |
| Relacional (SQL) | Taula i fila | PostgreSQL | Comptabilitat i gestió acadèmica |

#### Escalabilitat vertical i horitzontal

- **Vertical (scale-up):** augmentar la CPU, RAM o capacitat de disc d'un servidor.
- **Horitzontal (scale-out):** afegir nodes per repartir el treball o les dades.

```mermaid
flowchart LR
    A[Servidor inicial] --> B[Servidor amb més recursos]
    C[Servidor inicial] --> D[Clúster]
    D --> E[Node 1]
    D --> F[Node 2]
    D --> G[Node 3]
```

L'escalabilitat horitzontal també comporta costos: comunicació per xarxa, coordinació, distribució desigual de càrrega i administració més complexa.

### 1.b. Un sistema pot suportar al mateix temps replicació i particionat?

**Resposta de la pràctica:** Sí. Les dades es poden dividir en particions i mantenir diverses còpies de cadascuna en diferents nodes. La combinació permet distribuir la càrrega i millorar la tolerància a fallades.

#### Replicació

Consisteix a mantenir còpies de les mateixes dades en diversos servidors. En un model primari-secundari, el primari accepta les escriptures i els secundaris reprodueixen els canvis.

Beneficis:

- Alta disponibilitat si es compleixen les condicions d'elecció i quòrum.
- Possibilitat de recuperar el servei davant determinades fallades.
- Distribució de lectures quan el motor i la configuració ho permeten.

Limitacions: cost addicional d'emmagatzematge, retard de replicació i possibles lectures desactualitzades. La replicació no substitueix una còpia de seguretat: una eliminació accidental també es pot replicar.

#### Particionament (sharding)

Divideix un conjunt de dades en subconjunts. Una clau de partició determina on s'ubica cada registre. Es pot repartir per rangs o mitjançant una funció hash, entre altres estratègies.

| Aspecte | Replicació | Particionament |
|---|---|---|
| Objectiu | Redundància i disponibilitat | Distribuir volum i càrrega |
| Dades | Còpies del mateix subconjunt | Subconjunts diferents |
| Cost | Espai per a còpies | Coordinació i encaminament |
| Problema habitual | Retard de replicació | Particions desequilibrades |

#### Exemple combinat

```mermaid
flowchart TD
    A[Aplicació] --> R[Router]
    R --> P1[Partició A - primari]
    R --> P2[Partició B - primari]
    P1 --> S1[Rèplica A1]
    P1 --> S2[Rèplica A2]
    P2 --> S3[Rèplica B1]
    P2 --> S4[Rèplica B2]
```

Si tenim 900 GB de dades dividides uniformement en tres particions, cada partició conté 300 GB. Amb un factor de replicació de tres (inclosa la còpia principal), l'espai total per a les dades és aproximadament 2.700 GB, sense comptar índexs ni altres despeses.

Una distribució equilibrada no està garantida: depèn de la clau escollida, la càrrega i la mida dels registres.

### 1.c. Quin model de dades utilitzaries en cada supòsit?

#### 1. Wiki sobre personatges de còmics

**Resposta original:** model documental (o de grafs).

El model documental permet emmagatzemar atributs diferents per a cada personatge, com ara poders, identitat, equip, aparicions i biografia. Això facilita que les fitxes evolucionin sense exigir una estructura rígida comuna.

Exemple JSON il·lustratiu:

```json
{
  "_id": "P001",
  "nom": "Heroi A",
  "univers": "Univers fictici",
  "poders": ["vol", "força"],
  "aparicions": [
    {"comic": "Aventures", "numero": 1}
  ],
  "equip": "Guardians"
}
```

Consulta amb mongosh:

```javascript
db.personatges.find({ poders: "vol" }, { _id: 0, nom: 1 })
```

El model de grafs seria especialment útil si l'objectiu fos navegar per relacions entre personatges, equips i còmics: enemics, aliats, aparicions conjuntes o connexions indirectes.

```mermaid
flowchart LR
    A[Heroi A] -->|PERTANY_A| B[Guardians]
    A -->|APAREIX_A| C[Aventures]
    D[Heroi B] -->|PERTANY_A| B
    A -->|ALIAT_DE| D
```

Exemple Cypher il·lustratiu:

```cypher
MATCH (p:Personatge)-[:PERTANY_A]->(e:Equip {nom: 'Guardians'})
RETURN p.nom
```

Decisió: documents si la consulta principal és recuperar fitxes; grafs si el valor principal és explorar connexions.

#### 2. Informació acadèmica d'un país

**Resposta original:** model relacional.

Les dades acadèmiques oficials requereixen integritat referencial, restriccions, transaccions i relacions entre centres, estudiants, professors, assignatures i qualificacions. El model relacional permet representar aquestes relacions amb claus primàries i foranes.

```mermaid
erDiagram
    CENTRE ||--o{ ALUMNE : escolaritza
    ALUMNE ||--o{ MATRICULA : formalitza
    ASSIGNATURA ||--o{ MATRICULA : inclou
    PROFESSOR ||--o{ ASSIGNATURA : imparteix
```

Exemple SQL simplificat (ampliació):

```sql
CREATE TABLE alumnes (
    id INTEGER PRIMARY KEY,
    nom VARCHAR(100) NOT NULL
);

CREATE TABLE assignatures (
    id INTEGER PRIMARY KEY,
    nom VARCHAR(100) NOT NULL
);

CREATE TABLE matricules (
    alumne_id INTEGER REFERENCES alumnes(id),
    assignatura_id INTEGER REFERENCES assignatures(id),
    nota DECIMAL(4,2) CHECK (nota BETWEEN 0 AND 10),
    PRIMARY KEY (alumne_id, assignatura_id)
);
```

Consulta de les qualificacions d'un alumne:

```sql
SELECT a.nom, s.nom AS assignatura, m.nota
FROM matricules m
JOIN alumnes a ON a.id = m.alumne_id
JOIN assignatures s ON s.id = m.assignatura_id
WHERE a.id = 1;
```

#### Propietats ACID

| Propietat | Significat | Exemple acadèmic |
|---|---|---|
| Atomicitat | Totes les operacions o cap | Matrícula i registre associat dins una transacció |
| Consistència | Respecte de les regles d'integritat | Una nota no pot superar 10 |
| Aïllament | Control de les interferències entre transaccions | Dos professors actualitzen registres simultàniament |
| Durabilitat | Persistència de les operacions confirmades segons garanties del sistema | Una nota confirmada es conserva després d'una fallada prevista |

Matís: MongoDB també ofereix transaccions multidocument. L'elecció relacional en aquest exercici es justifica per les relacions i restriccions del domini, no perquè NoSQL sigui incapaç de gestionar transaccions.

### 1.d. En què consisteix la persistència poliglota?

**Resposta original:** és un patró arquitectònic que utilitza diferents tecnologies de bases de dades dins d'una mateixa aplicació, assignant cada tipus de dada al motor més adequat.

#### Exemple: plataforma de comerç electrònic

| Subsistema | Motor possible | Justificació |
|---|---|---|
| Comandes i pagaments | PostgreSQL | Integritat transaccional |
| Catàleg | MongoDB | Atributs variables |
| Sessions | Redis | Accés ràpid i caducitat |
| Recomanacions | Neo4j | Exploració de relacions |
| Telemetria | Cassandra | Escriptures distribuïdes |

```mermaid
flowchart TD
    A[Aplicació] --> B[SQL: comandes]
    A --> C[MongoDB: catàleg]
    A --> D[Redis: sessions]
    A --> E[Neo4j: recomanacions]
    A --> F[Cassandra: telemetria]
```

Avantatges: especialització, flexibilitat i adaptació al patró d'accés. Inconvenients: més complexitat operativa, sincronització entre motors, seguretat, còpies de seguretat i monitorització diferenciades.

Cal definir una font de veritat per a cada dada. Per exemple, si el preu oficial és al catàleg, la còpia a la memòria cau ha de poder caducar o invalidar-se. Una transacció en una base de dades no garanteix automàticament atomicitat sobre les altres.

### 1.e. Classificació segons el teorema CAP

El teorema CAP descriu una limitació dels sistemes distribuïts quan es produeix una partició de xarxa.

- **C – Consistency:** les operacions es comporten com si hi hagués una única còpia coherent, amb consistència linealitzable en el sentit del teorema.
- **A – Availability:** cada petició a un node no fallit rep una resposta vàlida segons el model del teorema.
- **P – Partition tolerance:** el sistema ha d'afrontar la pèrdua o el retard de missatges entre nodes.

Durant una partició, no es poden garantir simultàniament C i A per a totes les operacions. No és simplement una elecció arbitrària de dues de les tres propietats en qualsevol moment.

```mermaid
flowchart TD
    A[Partició de xarxa] --> B{Prioritat}
    B -->|Consistència| C[CP: pot rebutjar operacions]
    B -->|Disponibilitat| D[AP: pot retornar dades no actualitzades]
```

#### Classificació de la pràctica original (pàgina 5 del PDF)

| Base de dades | Classificació original |
|---|---|
| BigTable | CP |
| Cassandra | AP |
| CouchDB | AP |
| DynamoDB | AP |
| HBase | CP |
| MongoDB | CP |
| Redis | CP |
| Riak | AP |
| Voldemort | AP |

#### Aclariments tècnics addicionals

La taula anterior reprodueix la resposta entregada. És una simplificació orientativa, no una classificació universal de totes les configuracions.

- **CP:** un sistema pot limitar les operacions durant una partició per preservar la consistència.
- **AP:** pot continuar responent a parts aïllades, amb una possible divergència temporal que haurà de reconciliar.
- **CA:** descriu consistència i disponibilitat quan no s'exigeix tolerància a particions; no garanteix aquestes dues propietats davant una partició real.

Cassandra i DynamoDB tenen opcions de consistència que afecten les garanties i la disponibilitat. MongoDB depèn, entre altres factors, de read concern, write concern i read preference. La classificació original de Redis com a CP requereix especial cautela: la replicació asíncrona i el failover poden comportar pèrdua d'escriptures confirmades; no és correcte considerar-lo universalment CP. Les garanties concretes s'han de valorar per desplegament i operació.

#### Exemple resolt

Dos nodes perden la comunicació mentre un client vol modificar un valor. Si tots dos accepten modificacions independents, el servei pot continuar però els valors poden divergir. Si un dels nodes rebutja la modificació fins a recuperar la coordinació necessària, es protegeix la consistència a costa de disponibilitat.

#### ACID i BASE

BASE és un enfocament associat a alguns sistemes distribuïts:

- Basically Available: prioritat a la disponibilitat.
- Soft State: l'estat pot evolucionar mentre es replica o sincronitza.
- Eventual Consistency: si deixen d'arribar canvis i es restableix la comunicació, les rèpliques poden convergir segons les garanties del sistema.

ACID i BASE no són una divisió absoluta entre SQL i NoSQL. La consistència d'ACID (regles d'integritat) tampoc no és exactament la mateixa que la C de CAP.

---

## 2. El moviment NewSQL

**Enunciat original:** crear una presentació de 5–6 diapositives que expliqui què és NewSQL, la seva relació amb NoSQL i què ofereixen CockroachDB i/o VoltDB.

A continuació es conserva el contingut de la resposta original, reorganitzat en sis apartats equivalents a diapositives i ampliat per facilitar l'estudi.

### Diapositiva 1. Què és NewSQL?

NewSQL és un moviment tecnològic orientat a combinar el model relacional, SQL i les transaccions ACID amb l'escalabilitat i el rendiment dels sistemes distribuïts moderns.

El repte consisteix a gestionar moltes transaccions simultànies sense concentrar necessàriament tota la càrrega en un únic servidor.

### Diapositiva 2. Característiques principals

| Característica | Explicació |
|---|---|
| SQL | Consultes declaratives i model relacional |
| ACID | Garanties transaccionals |
| Escalabilitat horitzontal | Distribució del treball entre nodes |
| Alta disponibilitat | Continuïtat davant determinades fallades |
| Rendiment | Optimització de càrregues transaccionals |

Les transaccions distribuïdes poden exigir coordinació entre nodes, fet que incrementa la latència. Afegir servidors no implica necessàriament que totes les consultes siguin més ràpides.

### Diapositiva 3. Relació entre NewSQL i NoSQL

La pràctica explica que NoSQL va sorgir en part per donar resposta a limitacions d'escalabilitat i que NewSQL adopta tècniques distribuïdes mantenint el model relacional.

```mermaid
flowchart TD
    A[SQL tradicional] -->|Model relacional i ACID| C[NewSQL]
    B[NoSQL] -->|Distribució i escalabilitat| C
```

Això no significa que tots els sistemes SQL tradicionals només puguin escalar verticalment, ni que tots els NoSQL siguin horitzontalment escalables de la mateixa manera.

### Diapositiva 4. CockroachDB

CockroachDB és una base de dades SQL distribuïda centrada en escalabilitat, consistència i alta disponibilitat.

Característiques descrites al PDF:

- SQL i compatibilitat amb el protocol PostgreSQL.
- Distribució i replicació entre nodes.
- Transaccions ACID i consistència forta.
- Tolerància a determinades fallades de servidors.

La compatibilitat amb el protocol PostgreSQL no implica que totes les funcionalitats siguin idèntiques. L'arquitectura distribuïda coordina les rèpliques; quan no hi ha el quòrum necessari, determinades operacions no es poden completar.

Exemple original: botiga en línia que gestiona comandes i pagaments mantenint la coherència de les dades.

Exemple SQL conceptual (no executat):

```sql
BEGIN;
UPDATE inventari SET estoc = estoc - 1
WHERE producte_id = 101 AND estoc > 0;
-- L'aplicació ha de comprovar que s'ha modificat una fila.
-- Si no hi ha estoc, ha de fer ROLLBACK en lloc de crear la comanda.
INSERT INTO comandes (id, producte_id, quantitat)
VALUES (1, 101, 1);
COMMIT;
```

Aquest fragment pressuposa les taules creades i el control de l'aplicació indicat als comentaris. En una aplicació real també cal gestionar els errors i possibles reintents de transacció.

### Diapositiva 5. VoltDB

VoltDB és una base de dades relacional orientada a processar transaccions a gran velocitat. Utilitza principalment memòria per reduir la latència, i pot distribuir el processament entre diversos nodes.

Característiques descrites al PDF:

- Llenguatge SQL.
- Transaccions ACID.
- Processament de moltes transaccions amb baixa latència.
- Distribució del processament.

Exemple original: una empresa de telecomunicacions que processa esdeveniments i detecta activitats sospitoses gairebé en temps real.

Ampliació: una càrrega amb operacions curtes sobre dades ben particionades pot beneficiar-se d'aquesta arquitectura. Treballar en RAM no significa prescindir necessàriament de mecanismes de persistència; cal configurar-los i valorar les garanties de recuperació.

### Diapositiva 6. Conclusions de NewSQL

CockroachDB prioritza especialment la distribució i la consistència de les dades. VoltDB destaca per l'enfocament transaccional de baixa latència. Ambdós exemplifiquen la idea de mantenir SQL i les garanties transaccionals mentre s'exploren arquitectures escalables.

| Criteri | CockroachDB | VoltDB |
|---|---|---|
| Model | Relacional distribuït | Relacional transaccional |
| Llenguatge | SQL | SQL |
| Enfocament | Consistència i distribució | Velocitat de processament |
| Cas d'ús del PDF | Comerç electrònic | Telecomunicacions |

---

## 3. Resum comparatiu

| Aspecte | SQL tradicional | NoSQL | NewSQL |
|---|---|---|---|
| Model | Relacional | Diversos models | Relacional |
| Esquema | Habitualment definit | Depèn del motor | Habitualment definit |
| Transaccions | Habitualment ACID | Depèn del motor | ACID |
| Escalabilitat | Vertical i/o horitzontal | Sovint horitzontal | Horitzontal com a objectiu central |
| Exemples | PostgreSQL | MongoDB, Redis, Cassandra | CockroachDB, VoltDB |

### Guia de selecció

1. Identificar les consultes més freqüents i les operacions crítiques.
2. Estimar volum, ritme d'escriptures i latència necessària.
3. Determinar les garanties de consistència i integritat.
4. Avaluar les fallades que s'han de tolerar.
5. Escollir el model més senzill que cobreixi els requisits.
6. Mesurar el comportament amb una càrrega representativa abans de desplegar.

---

## 4. Exercicis de repàs

> Ampliacions didàctiques no presents com a exercicis al PDF original.

### Preguntes amb resposta

1. **Què vol dir NoSQL?** Not Only SQL.
2. **Replicar equival a particionar?** No. Replicar crea còpies; particionar divideix dades.
3. **Per què combinar les dues tècniques?** Per repartir volum i càrrega mantenint redundància.
4. **Quin motor escolliries per a una sessió temporal?** Un clau-valor amb TTL, com Redis.
5. **Per què utilitzar grafs per a relacions entre personatges?** Per explorar connexions i camins directament.
6. **Què és la persistència poliglota?** L'ús de diversos motors segons les necessitats de cada subsistema.
7. **Què obliga a triar CAP durant una partició?** Entre consistència linealitzable i disponibilitat per a totes les operacions.
8. **La replicació substitueix un backup?** No; també pot replicar errors i eliminacions.
9. **Què aporta NewSQL?** Un enfocament de SQL relacional i ACID amb escalabilitat distribuïda.
10. **Què diferencia CockroachDB i VoltDB segons el PDF?** El primer posa èmfasi en distribució i consistència; el segon, en processament transaccional ràpid.

### Exercici pràctic: dissenyar una arquitectura

Una plataforma acadèmica ha de gestionar notes oficials, sessions temporals i una wiki d'assignatures.

**Solució proposada:** SQL per a les notes, Redis per a les sessions i MongoDB per al contingut flexible de la wiki. Aquesta arquitectura exemplifica la persistència poliglota. Si el volum és petit, una sola base relacional podria ser suficient i més fàcil d'administrar.

### Errors habituals

- Pensar que NoSQL significa que SQL està prohibit.
- Confondre particions de dades amb particions de xarxa del teorema CAP.
- Considerar que tots els sistemes NoSQL renuncien a ACID.
- Pensar que tenir rèpliques garanteix disponibilitat sota qualsevol fallada.
- Classificar un motor CAP sense considerar la configuració.
- Utilitzar diversos motors sense una necessitat concreta.
- Confondre escalabilitat amb una millora automàtica de la latència.

---

## 5. Conclusions

La pràctica permet entendre que l'emmagatzematge de dades en Big Data requereix escollir tecnologies segons els patrons d'accés, les necessitats d'integritat i la càrrega prevista. NoSQL complementa SQL amb models de dades especialitzats; la replicació i el particionament són tècniques diferents però compatibles; i la persistència poliglota permet combinar motors quan els beneficis compensen la complexitat.

NewSQL ofereix una altra perspectiva: conservar el model relacional i les transaccions ACID dins d'arquitectures dissenyades per distribuir la càrrega. CockroachDB i VoltDB representen dos enfocaments dins d'aquest moviment.

**Font:** PDF original «Emmagatzematge de dades NOSQL», M5074, curs 2026/2027, pàgines 1–8. Els exemples de codi i els diagrames són complementaris i no s'han executat. No s'ha fet una verificació externa de versions o classificacions comercials actuals.
