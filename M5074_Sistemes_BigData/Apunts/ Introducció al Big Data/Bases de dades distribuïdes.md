# Bases de dades distribuïdes

**Mòdul:** M5074 — Sistemes de BigData  
> Apunts d’estudi amb síntesi, exemples complementaris i contingut textual del PDF reorganitzat per pàgines. Les dades numèriques i les previsions històriques del material no s’han actualitzat.

## Distribució i escalabilitat

Escalar verticalment consisteix a augmentar recursos d'un servidor; escalar horitzontalment significa afegir nodes. La distribució permet repartir càrrega però introdueix coordinació, latència de xarxa i possibles fallades parcials.

### Rèplica i fragmentació

| Tècnica | Què es distribueix | Benefici | Cost |
|---|---|---|---|
| Rèplica | Còpies de les mateixes dades | Disponibilitat i lectures | Espai i sincronització |
| Horitzontal | Files diferents | Repartir càrrega i volum | Consultes entre fragments |
| Vertical | Columnes diferents | Accés selectiu | Reconstrucció amb claus |

Exemple: una taula CLIENT(id, nom, ciutat, saldo) es pot fragmentar horitzontalment per ciutat. Per reconstruir-la s'uneixen els conjunts de files. En una fragmentació vertical es poden separar CLIENT_CONTACTE(id, nom, ciutat) i CLIENT_SALDO(id, saldo), mantenint l'identificador comú per fer un JOIN sense pèrdua.

```sql
-- Exemple conceptual de reconstrucció horitzontal
SELECT * FROM clients_girona
UNION ALL
SELECT * FROM clients_barcelona;
-- Reconstrucció vertical
SELECT c.id, c.nom, c.ciutat, s.saldo
FROM client_contacte c JOIN client_saldo s ON c.id = s.id;
```

### Arquitectures

| Arquitectura | Lectura | Escriptura | Fallada |
|---|---|---|---|
| Centralitzada | Un node | Un node | Punt únic de fallada |
| Replicada | Diversos nodes | Cal propagar canvis | Es pot continuar segons configuració |
| Particionada | Node propietari o diversos | Fragment corresponent | Pot faltar part de les dades |
| Principal i rèpliques | Rèpliques i/o principal | Principal | Cal mecanisme de promoció |

Les rèpliques poden ser síncrones o asíncrones; en aquest últim cas pot existir retard. Una rèplica no substitueix una còpia de seguretat independent. Amb quatre còpies completes d'una base de 100 GB, l'espai de dades és aproximadament 400 GB, sense comptar índexs ni altres despeses.

## Repàs actiu

- Quina diferència hi ha entre rèplica i partició? Copiar dades versus dividir-les.
- Com es reconstrueix una fragmentació vertical? Amb una unió per una clau compartida.
- Per què s'utilitzen CDN? Per apropar contingut als usuaris i repartir la càrrega de distribució.
- Què passa si falla un node principal? Cal recuperar-lo o promoure una rèplica segons l'arquitectura.


---

## Desenvolupament extens del material original

Aquesta part conserva el contingut textual de la font per facilitar el repàs detallat; els exemples de la síntesi anterior són ampliacions didàctiques.


## Pàgina 2 del PDF

### Objectius

- Identifica les bases de dades distribuïdes: utilitat, diferències, avantatges i

### inconvenients, distribució de les dades, arquitectura, seguretat i recuperació.

- Identifica les bases de dades centralitzades i les bases de dades distribuïdes:

utilitat, diferències, avantatges i inconvenients.


## Pàgina 3 del PDF

### Bases de dades distribuïdes

- Un dels sectors informàtics on s’està evolucionant més darrerament, tot integrant el desenvolupament tecnològic amb la innovació metodològica, és el relatiu als sistemes distribuïts d’informació.

- Per molt dimensionat que tinguem un servidor (memòria, CPUs, disc durs) si anem afegint usuaris arribarà un moment que per limitacions físiques no podrà donar servei.

- En entorns d’internet, on no podem controlar

### el nombre d’usuaris que es connectaran al

### nostre sistema, és molt important poder

### distribuir la càrrega.


## Pàgina 4 del PDF

### Bases de dades distribuïdes

- El primer problema que hem de resoldre és com distribuirem la nostra base de dades. Imaginem que tenim una taula ‘R’, i volem distribuir-la. Tindre dues maneres de fer-ho:

- Rèplica: El sistema guarda vàries còpies de les dades en diferents ubicacions.

### (redundància intencionada).

- Fragmentació: Consisteix en dividir les dades en diferents trossos de manera que a partir dels fragments, podem recomposar-los.

- Horitzontal: Dividim les taules en conjunts de registres complets.

- Vertical: Dividim les taules en els seus camps corresponents.


## Pàgina 5 del PDF

### Bases de dades distribuïdes - Rèplica

### Avantatges

- Facilitarà molt les operacions de lectura, ja

### que disposarem de les mateixes dades en

### diferents localitzacions. Això comportarà que

### augmenti molt la disponibilitat de les base de

### dades.

- Repartiment de càrrega: Diferents nodes

### executant consultes complexes

### Inconvenients

- Operacions d’actualització complexes.

- Cada vegada que haguem de modificar una

### dades, hem de realitzar-la a totes les ubicacions

### al mateix temps, ja que sinó perdríem

### consistència de els dades.


## Pàgina 6 del PDF

### Bases de dades distribuïdes - Fragmentació

- Fragmentar una relació (taula) R, consisteix en dividir-la en diferents relacions: R1,R2, R3,...Rn. De manera que a partir d’aquests fragments, podem recomposar la relació original R. Tenim dos tipus:

- Fragmentació horitzontal: Les taules les dividim en

conjunts de tuples completes. Per poder crear una

fragmentació horitzontal utilitzarem l’operador de

selecció o delta (𝛿) sobre la relació original en el model relacional.

- Fragmentació vertical: Si dividim les taules per un

conjunt de camps. Per crear aquesta fragmentació

vertical utilitzarem l’operador de projecció pi (π).Si

volem recomposar la relació utilitzarem l’operador de

join natural (⋈).


## Pàgina 7 del PDF

### Exemples de distribució

BD Centralitzada

BD Multiplicada

BD Particionada

BD amb node principal

o seleccionat

Avantatges

Inconvenients

La base de dades està a tots i

cadascun dels nodes. Si apareix un

problema en qualsevol dels nodes els

altres

seguirien

funcionant

sense

problemes.

Necessitem 4 vegades l’espai normal

d’emmagatzematge. Les operacions

d’esborrat, inserció i modificació de

les dades l’haurem de replica en tots

els

nodes,

generant

possibles

problemes

de

concurrència

i

inconsistència.

Ocupa el mateix espai que la base

de dades de forma centralitzada.

Les operacions d’actualització són

molt

senzilles,

només

hem

d’actualitzar les dades en un sol

node

Si aparegués algun problema en

algun dels nodes, no podríem

accedir a part de les dades.

Les

consultes

de

selecció

impliquen accedir a varis nodes

Les actualitzacions només es

realitzarien en un sol node al

principal i les consultes en els

nodes replicats.

Si cau el node principal haurem

de tenir un mecanisme perquè

les dades o bé es repliquin o bé

construir un nou node principal

en base a les seves rèpliques

Simplicitat en l’administració i en

la

generació

de

consultes

o

modificació de dades

Problemes de rendiment en el cas

de molts usuaris encara que el

tinguem molt dimensionat.

Problemes de integritat de dades

en el cas de un desastre


## Pàgina 8 del PDF

### Pregunta

- Perquè creieu que van aparèixer les CDN?


## Pàgina 9 del PDF

### BIBLIOGRAFIA I WEBGRAFIA

- Batini, C.; Ceri, S.; Navathe, S.B. (1992). Conceptual Database Design: An Entity-Relationship Approach.

Reading, Massachusetts: Addison Wesley.

- Teorey, T.J. (1999). Database Modeling & Design. The Fundamental Principles (3a ed.). San Francisco: Morgan

Kaufmann Publishers, Inc.

---

*Font: material docent indicat a la capçalera. Adaptació per a estudi personal.*
