# Modelat documental amb MongoDB

> M5074 · Sistemes de Big Data · NoSQL  

## Com utilitzar aquests apunts

La primera part és una guia complementària amb explicacions i exemples didàctics. La segona conserva el desenvolupament del PDF, ordenat per pàgines i blocs de contingut, incloent-hi les consultes i els resultats textuals disponibles. Els resultats del material són exemples, no mesures noves. Les credencials de connexió s’han substituït per marcadors quan s’han detectat.

## Guia d'estudi ampliada

El model documental parteix de les consultes, no d'una traducció mecànica de taules SQL. Cal mesurar la càrrega, decidir les relacions i aplicar patrons només quan aporten un benefici. Embeure dades llegides conjuntament redueix viatges al servidor; referenciar permet compartir entitats i evitar arrays sense límit.

| Patró | Problema que resol | Cost |
|---|---|---|
| Atribut | Molts camps similars | Consultes sobre arrays |
| Versionat de documents | Historial de canvis | Espai addicional |
| Versionat d'esquema | Migració gradual | Compatibilitat al codi |
| Polimòrfic | Entitats de formes diferents | Validació més complexa |
| Subconjunt | Poques dades consultades sovint | Duplicació |
| Aproximació | No cal exactitud immediata | Error acceptable |
| Referència estesa | Evitar lectures repetides | Sincronitzar còpies |
| Calculat | Repetició d'agregacions | Actualitzar derivats |
| Bucket | Molts esdeveniments petits | Dimensionar grups |
| Atípic | Documents excepcionalment grans | Tractament especial |

### Exemple complementari: comandes

```javascript
db.comandes.insertOne({clientId:"C1", estat:"pendent", linies:[{producteId:"P1", nom:"Teclat", preu:30, quantitat:2}]})
db.comandes.find({clientId:"C1"})
db.createCollection("clients_validats", {validator:{$jsonSchema:{bsonType:"object",required:["nom"],properties:{nom:{bsonType:"string"}}}}})
```

El preu a la línia és una fotografia històrica: modificar el catàleg no ha de canviar el preu d'una compra anterior. En canvi, una relació amb milions d'elements es modela habitualment amb referències al pare des del fill.

### Repàs resolt

- Relació 1:1 consultada conjuntament? Subdocument embegut.
- Relació 1:N sense límit? Referència des del costat N.
- Què determina la decisió? Cardinalitat, freqüència de lectura i escriptura, mida i atomicitat necessària.
- Per què validar? Per evitar tipus o camps incompatibles amb les expectatives de l'aplicació.

---

## Desenvolupament del material original

### Pàgina 2 — Objectius

- Aplicar la metodologia de modelatge de MongoDB: càrrega, relacions i

patrons

- Decidir quan embeure i quan referenciar documents

- Modelar relacions 1:1, 1:N, N:M i jeràrquiques segons la cardinalitat

- Reconèixer els patrons de disseny de representació, freqüència

d'accés i agrupació

- Validar documents amb $jsonSchema

### Pàgina 3 — Abans de començar

Tot junt en un document

La informació que s'utilitza junta es desa junta, sense repartir-la en col·leccions.

ACID per document

```text
L'atomicitat és a nivell de document.
Entre documents cal el model
transaccional, des del codi.
```

Sense claus alienes

```text
No hi ha joins com en SQL. Un ús
extensiu de $lookup és senyal d'alarma.
```

Si l'esquema queda en 3FN o encadenem consultes (primer una col·lecció, amb el _id una altra…), l'enfocament no és l'adequat.

Un bon model documental dona un codi més llegible i mantenible i més rendiment, encara que comporti redundància.

### Pàgina 4 — Metodologia en tres fases

Metodologia de modelatge de dades (MongoDB)

Definir la càrrega Quines operacions modelem? Quantificar i qualificar lectures i escriptures. Llistar les més importants.

Modelar les relacions 1:1 normalment embegut; 1:N i N:M amb arrays de documents o referències.

Aplicar patrons Transformacions de l'esquema per rendiment, manteniment o simplicitat.

### Pàgina 5 — Simplicitat o rendiment?

```text
Fase
Simplicitat
Simplicitat i rendiment
Rendiment
```

1. Definir la càrrega
Operacions més freqüents
Majoria d'operacions · mida de les
dades · quantitat d'operacions

Totes les operacions · mida · quantitat · qualificació

2. Entitats i relacions
Embeure sempre que sigui
possible
Embeure i relacionar
Embeure i relacionar

3. Patrons
Pocs patrons, els imprescindibles
Alguns patrons més
Tots els necessaris (calculat, galleda,
subconjunt…)

Simplicitat

Equip petit, una sola aplicació, consultes sempre iguals.

Rendiment

Equip gran, moltes aplicacions, moltes lectures i escriptures.

Al principi, aposta sempre per la simplicitat.

### Pàgina 6 — Definir la càrrega

Mesurar

Mida de les dades a emmagatzemar.

Quantificar i qualificar

Operacions per segon, latència requerida, atributs usats a les consultes.

Prioritzar

Llistar les operacions més importants.

Fonts d'informació:

```text
Escenaris d'ús
Logs i estadístiques
Analistes de negoci
```

### Pàgina 7 — Exemple de càrrega: sensors meteorològics

**100 M**

sensors desplegats

**10 anys**

de dades i d'anàlisi

**1,67 M/s**

escriptures (1 lectura/minut per sensor)

Objectiu

Capturar les dades de tots els dispositius per fer prediccions i analitzar tendències.

Supòsits

- Per a prediccions, n'hi ha prou amb dades per hora.

- Per a anàlisis profundes, cal conservar les dades per minut.

### Pàgina 8 — Operacions de la càrrega

```text
Actor
Operació
Dades
Tipus
Ràtio
Informació extra
```

```text
Sensor
Enviar dades cada minut
sensor_id, mètriques
Escriptura
1.666.667/s
1 còpia, 1.000 bytes, vida 10 anys
```

```text
Sistema
Identificar sensors inoperatius
sensor_id, temps
Lectura
1/hora
Latència 1 h, full scan
```

```text
Sistema
Afegir dades cada hora
sensor_id, mètriques
Escriptura
1/hora
Redundància, vida 10 anys
```

```text
Analista
10 consultes analítiques/hora
Temperatura
Lectura
100/hora
Latència 10 min, full scan
```

Conclusió

Càrrega d'escriptures (~99 %): cal reduir-les o agrupar-les.

Lectures

Full scans: millor en nodes dedicats a l'analítica i amb dades precalculades.

### Pàgina 9 — Modelar les relacions

**Referenciar o embeure?**

### Pàgina 10 — Dues tècniques per relacionar documents

Referències

- Es desa el _id d'un document en un altre, com una clau

aliena.

- Cal una segona consulta o un $lookup.

- Evita la duplicació de dades.

Dades embegudes

- Subdocuments dins d'un camp o d'un array.

- Una sola consulta i una sola escriptura atòmica.

- Límit de 16 MB per document (més: GridFS).

Embeure ofereix més rendiment: amb una única operació llegim o escrivim totes les dades relacionades.

### Pàgina 11 — Referències manuals

Referències manuals (mongodb.com)

El contacte guarda l'_id de l'usuari

var idUsuari = ObjectId();

```text
db.usuari.insertOne({
_id: idUsuari,
nom: "123xyz"
});
```

```text
db.contacte.insertOne({
usuari_id: idUsuari,
telefon: "123 456 7890",
email: "xyz@exemple.com"
});
```

L'aplicació fa una segona consulta (o un $lookup) per obtenir les dades relacionades.

### Pàgina 12 — Join amb $lookup

Unir usuari i contacte

```text
db.usuari.aggregate([{
$lookup: {
from: "contacte",
localField: "_id",
foreignField: "usuari_id",
as: "dades_contacte"
}
}])
```

Resultat: un array embegut

{ _id: ObjectId("634589696e96…ca2"), nom: '123xyz', dades_contacte: [ { _id: ObjectId("634589696e96…ca3"), usuari_id: ObjectId("634589696e96…ca2"), telefon: '123 456 7890', email: 'xyz@exemple.com' } ] }

```text
Paràmetre
Significat
```

```text
from
Col·lecció a unir
```

```text
localField / foreignField
Camps que s'han de correspondre
```

as Nom de l'array on es desen els documents units

### Pàgina 13 — DBRef

Convenció

{ "$ref": <col·lecció>, "$id": <valor _id>, "$db": <base de dades> }

Inserir amb DBRef

```text
db.contacte.insertOne({
usuari_id: new DBRef("usuari", idUsuari),
telefon: "123-456-7890",
email: "xyz@exemple.com"
});
```

Resultat

```text
{ _id: ObjectId("6345899d6e96…ca4"),
usuari_id: DBRef("usuari",
ObjectId("634589696e96…ca2")),
telefon: '123-456-7890', … }
```

Què aporta?

A més del _id, desa el nom de la col·lecció i, opcionalment, de la base de dades: permet referenciar documents de col·leccions diferents.

Evita DBRef

MongoDB recomana referències manuals i $lookup, excepte si una col·lecció referencia documents de diverses col·leccions.

### Pàgina 14 — Dades embegudes

Dades embegudes (mongodb.com)

Quan embeure

- Relacions «conté»: 1:1 o 1 a pocs.

- 1:N on els fills només tenen sentit dins del pare.

Avantatges

Una sola lectura i una escriptura atòmica, sense transaccions ni integritat referencial.

Màxim 16 MB per document BSON. Per a fitxers més grans: GridFS.

### Pàgina 15 — Relacions 1:1

persona.json: adreça embeguda

```text
{
nom: "Francesc",
edat: 50,
adreca: {
carrer: "Secreta",
ciutat: "Blanes"
}
}
```

Amb una única consulta obtenim la persona i la seva adreça.

Motius per no embeure:

Freqüència d'accés

Si a una part s'hi accedeix rarament, separar-la allibera memòria.

Mida dels elements

Si una part és molt més gran o canvia molt més sovint, millor en un altre document.

Però si cal modificar-los alhora, embeu (atomicitat).

### Pàgina 16 — Relacions 1:N segons la cardinalitat

**1 a pocs (1:F)**

one-to-few

```text
Exemple
Missatge i comentaris
```

Array de documents embeguts

**1 a molts (1:N)**

one-to-many

```text
Exemple
Editorial i llibres
```

Referència al costat dels «molts»

**1 a moltíssims (1:S)**

one-to-squillions

```text
Exemple
Aplicació i missatges de log
```

Cada fill referencia el pare

### Pàgina 17 — 1 a pocs: array embegut

missatge.json: el missatge conté els comentaris

```text
{
titol: "La broma assassina",
url: "http://es.wikipedia.org/wiki/Batman:_The_Killing_Joke",
text: "La dualitat de Batman i el Joker",
comentaris: [
{ autor: "Bruce Wayne",
data: ISODate("2025-10-11T09:31:32Z"),
comentari: "M'ha encantat" },
{ autor: "Bruno Díaz",
data: ISODate("2025-10-11T10:07:28Z"),
comentari: "El millor" }
]
}
```

Vigila la mida

Si embeus molts documents grans, pots arribar al límit de 16 MB.

Mida d'un document en bytes

```text
> var p = db.people.findOne()
> bsonsize(p)
```

### Pàgina 18 — 1 a molts: referència al costat dels «molts»

editorial.json

```text
{
_id: 1,
nom: "O'Reilly",
pais: "EUA"
}
```

llibres.json

```text
{ _id: 1234,
titol: "MongoDB: The Definitive Guide",
autor: ["Kristina Chodorow",
"Mike Dirolf"],
numPagines: 216,
editorial_id: 1 }
```

Variant: patró referència estesa (dades duplicades)

{ _id: 1234, titol: "MongoDB: The Definitive Guide", autor: ["Kristina Chodorow", "Mike Dirolf"], numPagines: 216, editorial: { _id: 1, nom: "O'Reilly", pais: "EUA" } }

Contrapartida

Si l'editorial canvia de nom, cal modificar molts llibres.

### Pàgina 19 — Embeure valors en un moment concret

Preu d'una comanda

S'embeu el preu del producte dintre de la comanda: si després hi ha una oferta, i canvia el preu la comanda feta no ha de canviar.

Adreça d'enviament

```text
Si l'usuari canvia les seves dades,
l'adreça d'una comanda ja enviada no
s'ha de modificar.
```

Accés independent

Si cal accedir per separat a cada objecte, potser convé separar-los encara que calgui un join.

Embeure és fer una fotografia de les dades en el moment de l'operació.

### Pàgina 20 — 1 a moltíssims: el fill referencia el pare

aplicacio.json

```text
{ _id: ObjectId("111111"),
nom: "Gestió de clients" }
```

logs.json

{ _id: ObjectId("123456"), app: ObjectId("111111"), activitat: "Alta client", missatge: "El client XXX s'ha creat correctament", data: ISODate("2025-10-12") }, { _id: ObjectId("123457"), app: ObjectId("111111"), activitat: "Modificació client", missatge: "No s'ha pogut modificar XXX per un error", data: ISODate("2025-10-12") }

La relació s'inverteix

De 1 a molts passa a ser molts a 1: cada log desa l'aplicació a què pertany.

Sense arrays

L'aplicació no ha de mantenir cap array de logs.

### Pàgina 21 — Relacions N:M: tres opcions

Enfocament relacional

```text
Una col·lecció intermèdia amb les dues
referències.
```

```text
Desaconsellat: cal accedir a tres
col·leccions.
```

Two-way embedding

```text
Cada document té un array amb els _id
de l'altre.
```

```text
Compte amb les inconsistències si no
s'actualitzen tots dos.
```

One-way embedding

```text
Un document embeu l'altre (o només un
costat té l'array).
```

Pot créixer i duplicar dades; un depèn de l'altre per crear-se.

### Pàgina 22 — N:M: exemples amb llibres i autors

1. llibre-autor.json (relacional)

```text
{ _id: 1,
autor_id: 1,
llibre_id: 1 }
```

2. Two-way embedding

```text
// llibre
{ _id: 1, titol: "La història
interminable", any: 1979,
autors: [1] }
// autor
{ _id: 1, nom: "Michael Ende",
pais: "Alemanya", llibres: [1, 2] }
```

3. One-way embedding

{ _id: 1, titol: "La història interminable", any: 1979, autors: [{ nom: "Michael Ende", pais: "Alemanya" }] }, { _id: 2, titol: "Momo", any: 1973, autors: [{ nom: "Michael Ende", pais: "Alemanya" }] }

Exemple de dependència

Si embeus els professors dins dels estudiants, no pots donar d'alta un professor sense cap alumne.

### Pàgina 23 — Decidir segons la cardinalitat

```text
Cas
Decisió
```

```text
N ≤ 3 i M ≈ 500.000
One-way: embeu N dins de M
```

```text
N ≈ 3 i M ≈ 5
Two-way: tots dos s'embeuen
```

```text
Fins a un parell de centenars
Embeure és viable
```

```text
Més d'un parell de centenars
No embeguis: array de referències
```

Més d'uns quants milers Ni array de referències: el fill referencia el pare

Rendiment i integritat

Embeure és més ràpid: una única operació llegeix o escriu diversos documents.

Compte amb els arrays

No poden créixer sense control. Alta cardinalitat = no embeguis.

### Pàgina 24 — Relacions jeràrquiques

Electrònica

```text
Ordinadors
Mòbils
```

```text
Portàtils
Sobretaula
```

Array de fills (children)

```text
{ _id: "Ordinadors",
fills: ["Portàtils", "Sobretaula"] }
```

Array d'ancestres (ancestors)

{ _id: "Portàtils", ancestres: ["Electrònica", "Ordinadors"] }

Categoria · subcategoria: embeure fills o ancestres.

### Pàgina 25 — Autoavaluació

Enunciat

- Magatzems (≤ 200): nom i adreça (carrer, ciutat, província,

país).

- Productes (≤ 10 M per magatzem): codi, nom, descripció i els

200 darrers preus de venda.

- Opinions (≤ 1.000 per producte): usuari, data i text.

- Usuaris (≤ 10 M): nom, adreça d'enviament i fins a 10 targetes

de crèdit (tipus, número, caducitat, codi). ?

Quantes col·leccions crearies?

### Pàgina 26 — Autoavaluació: solució

stores [200]

_id, name

```text
address (embegut)
street, city, state, country
```

items [10 M]

_id, title, description

```text
sold_at [0..200] (embegut)
array de preus
```

```text
reviews [0..1000] (embegut)
user_name, date, body
```

users [10 M]

_id, name

```text
credit_cards [1..10]
type, number, exp_date, sec_code
```

```text
shipping_address
street, city, zip
```

N:M

1:N

```text
Els productes no s'embeuen al magatzem:
en són milions.
```

### Pàgina 27 — Autoavaluació: documents d’exemple

### Pàgina 28 — Patrons de disseny

**Representació · freqüència d'accés · agrupació**

### Pàgina 29 — Patrons i casos d'ús

Patrons i casos d'ús (mongodb.com)

Representació

Atribut · versionat de documents · versionat d'esquema · polimòrfic

Freqüència d'accés

Subconjunt · aproximació · referència estesa

Agrupació

Calculat · galleda (bucket) · atípic

### Pàgina 30 — Patrons Representació: Patró atribut

Abans: un camp per país

```text
{
producte: "ps5",
preu_es: 549.99,
preu_uk: 479.99,
preu_us: 499.99
}
```

**→**

Després: array de documents

```text
{
producte: "ps5",
preus: [
{ pais: "es", preu: 549.99, moneda: "eur" },
{ pais: "uk", preu: 479.99, moneda: "gbp" },
{ pais: "us", preu: 499.99, moneda: "usd" } ]
}
```

Quan?

```text
Valors en camps diferents que
semànticament van junts.
```

Nou país

```text
Un element més a l'array, no un camp
nou.
```

Més informació

```text
Cada element pot dur dades extra, com
la moneda.
```

### Pàgina 31 — Patrons Representació: Patró versionat de documents

Imatge de MongoDB University

Quan?

Cal mantenir versions d'un document (històric).

Camp revision

Comptador que s'incrementa amb cada canvi.

Dues col·leccions

Històric (revisions) i darrera versió (on es consulta).

### Pàgina 32 — Patrons Representació: Patró Versionat d'esquema

client.json (versió 1)

```text
{
_id: ObjectId("12345"),
nom: "Francesc Barragan",
email: "fbarragan@sapalomera.cat",
telefon: "610 01 23 45"
}
```

client-esquema-v2.json

```text
{
_id: ObjectId("12345"),
schema_version: 2,
nom: "Francesc Barragan",
contacte: {
email: "fbarragan@sapalomera.cat",
telefon: "610 01 23 45",
twitter: "@francescbarragan" }
}
```

Quan?

Un mateix tipus de document conviu amb esquemes diferents: evolució del model, dades externes…

schema_version

L'aplicació sap quina estructura ha de llegir.

### Pàgina 33 — Patrons Representació: Patró polimòrfic

Una col·lecció, documents de diferent tipus

{ tipus: "actor", nom: "Penélope Cruz", naixement: ISODate("1974-04-28"), lloc: "Alcobendas", actor: { pellicules: 80, premis: ["Oscar"] } }

```text
{ tipus: "director",
nom: "Pedro Almodóvar",
naixement: ISODate("1949-09-25"),
lloc: "Calzada de Calatrava",
director: { productora: "El Deseo" } }
```

Quan?

Documents amb més similituds que diferències.

Camp tipus

Indica de quin tipus és cada document.

Avantatge

Les consultes es fan sobre una sola col·lecció.

### Pàgina 34 — Patrons freqüencia accés: Patró subconjunt

pellicula

- títol, sinopsi

- director

- 4 actors principals

pellicula_detall

- repartiment complet

- equip tècnic

- crítiques…
1:1

Quan?

```text
Documents grans dels quals
normalment només en fem servir una
part.
```

Es creen dues col·leccions: una amb els atributs més utilitzats i una altra amb la resta, relacionades 1:1.

### Pàgina 35 — Patrons freqüencia accés: Patró aproximació

Quan?

Moltíssimes escriptures i l'exactitud no és prioritària: visites d'una web, població d'una ciutat.

Escriure ~1 de cada 100 vegades

// en lloc de comptar cada visita… if (Math.floor(Math.random() * 100) === 0) { db.pagines.updateOne({_id: idPagina}, {$inc: {visites: 100}}) }

visites

escriptura

escriptures estalviades

### Pàgina 36 — Patrons freqüencia accés: Patró referència estesa

comandes.json

```text
{ _id: ObjectId("12345"),
data: ISODate("2025-10-13…"),
client_id: ObjectId("112233"),
comanda: { producte: "ps5",
quantitat: 1, preu: 499 } }
```

clients.json

```text
{ _id: ObjectId("112233"),
nom: "Francesc Barragan",
carrer: "Secreta", ciutat: "Blanes",
categoria: "Platí", contacte: [ … ] }
```

comandes-estes.json: només els camps que necessitem

{ _id: ObjectId("12345"), data: ISODate("2025-10-13T17:41:33Z"), client: { _id: ObjectId("112233"), nom: "Francesc Barragan", carrer: "Secreta", ciutat: "Blanes" }, comanda: { producte: "ps5", quantitat: 1, preu: 499 } }

Quan?

Fem molts joins per obtenir la informació habitual.

### Pàgina 37 — Patrons agrupació: Patró calculat

Patró calculat (mongodb.com)

Quan?

Volem evitar recalcular dades a cada lectura (espectadors i recaptació d'una pel·lícula).

Com?

- Una col·lecció a part guarda els valors calculats.

- Cada nou registre actualitza el document calculat.

### Pàgina 38 — Patrons agrupació: Patró galleda (bucket)

sensor.json: un document per mesura

{ sensor_id: 12345, timestamp: ISODate("2025-01-31T10:00:00Z"), temp: 40 }, { sensor_id: 12345, timestamp: ISODate("2025-01-31T10:01:00Z"), temp: 40 }

sensor-galleda.json: una hora per document

{ sensor_id: 12345, data_inici: ISODate("2025-01-31T10:00:00Z"), data_fi:    ISODate("2025-01-31T10:59:59Z"), mesures: [ { timestamp: ISODate("2025-01-31T10:00:00Z"), temp: 40 }, { timestamp: ISODate("2025-01-31T10:01:00Z"), temp: 40 } ], quantitat: 2, suma: 80 }

Quan?

IoT, sèries temporals: evitar índexs enormes en RAM.

### Pàgina 39 — Patró atípic i altres patrons

Atípic (outlier)

- Wishlist pensada per a ≤ 100 pel·lícules; un usuari en vol 1.000.

- No canviem el model: marquem outlier: true i desem la resta en una

altra col·lecció.

- L'aplicació fa el join només en aquests casos.

Document atípic

```text
{ usuari: "cinefil", outlier: true,
wishlist: [ /* 100 primeres */ ] }
```

Arbre (tree)

Dades jeràrquiques sense joins: referències a fills, pare o array d'ancestres.

Preassignació (pre-allocation)

Definir d'entrada l'estructura de dades per simplificar-ne l'ús.

### Pàgina 40 — Validació d'esquemes

**$jsonSchema, validationLevel i validationAction**

### Pàgina 41 — Per què validar?

```text
Existència
Assegurar que un camp hi és
```

```text
No nul
Assegurar que un camp està
```

emplenat

```text
Tipus
Assegurar el tipus de dades
```

```text
Domini
Restringir a un conjunt de valors
```

```text
Opció
Valors
Per a què
```

```text
validator
{ $jsonSchema: {…} }
Esquema a complir (des de MongoDB 3.6)
```

```text
validationLevel
strict · moderate · off
A quins documents s'aplica la validació
```

validationAction error · warn Rebutjar el document o només avisar al log

Propietats mínimes: required (camps obligatoris) i properties (camps i bsonType).

### Pàgina 42 — Un validador amb $jsonSchema

validador = { validator: { $jsonSchema: { bsonType: "object", required: ["nom", "dataNaix", "contacte"], title: "Validador de persones", properties: { nom:      { bsonType: "string", description: "cadena obligatòria" }, cognoms:  { bsonType: "string" }, dataNaix: { bsonType: "date" }, aficions: { bsonType: "array", uniqueItems: true, items: { bsonType: "string" } }, casat:    { bsonType: "bool" }, fills:    { bsonType: "int", minimum: 0, maximum: 49 }, contacte: { bsonType: "object", required: ["email"], properties: { twitter: { bsonType: "string" }, email:   { bsonType: "string" } } }, dataCreacio: { bsonType: "timestamp" } } } } }

Crear la col·lecció

```text
db.createCollection("persones", validador)
```

Claus

- required: camps obligatoris

- properties: camps i tipus

- bsonType: string, int, date, bool, array, object…

- Es pot niuar per a subdocuments

### Pàgina 43 — Quan un document no passa la validació

Document que no compleix l'esquema

```text
dolent = {
nom: 'Usuari dolent',
fills: 333,
contacte: { twitter: '@usuari_dolent' }
}
db.persones.insertOne(dolent)
```

fills  333 > maximum 49

contacte.email  camp obligatori absent

dataNaix  camp obligatori absent

Resposta del servidor (resumida)

MongoServerError: Document failed validation { details: { operatorName: '$jsonSchema', title: 'Validador de persones', schemaRulesNotSatisfied: [ { operatorName: 'properties', propertiesNotSatisfied: [ { propertyName: 'fills', details: [{ operatorName: 'maximum', consideredValue: 333 }] }, { propertyName: 'contacte', details: [{ operatorName: 'required', missingProperties: ['email'] }] } ] }, { operatorName: 'required', missingProperties: ['dataNaix'] } ] } }

### Pàgina 44 — Expressions de validació i enum

Validació entre camps

```text
db.createCollection("vendes", {
validator: {
$and: [
{ // expressió de consulta
$expr: { $lt: ["$liniaComanda.preuAmbDescompte",
"$liniaComanda.preu"] } },
{ // esquema JSON
$jsonSchema: {
properties: {
productes: { bsonType: "array" } } } }
]
}
})
```

enum: conjunt de valors

```text
validadorConsoles = {
$jsonSchema: {
bsonType: "object",
title: "Validador de consoles",
properties: {
videoconsola: {
enum: ["No", "Playstation",
"Xbox", "Nintendo",
"Altra"],
description: "Valor de la llista"
} } } }
```

### Pàgina 45 — Validar una col·lecció existent

collMod: canviar el validador

```text
db.runCommand({ collMod: "persones",
validator: validadorConsoles })
```

Consultar el validador

```text
db.getCollectionInfos({ name: "persones" })[0]
.options.validator
```

o amb listCollections

```text
db.runCommand({ listCollections: 1, filter: { name: "persones" } })
```

collMod requereix permisos d'administrador.

Pestanya Validation de MongoDB Compass

### Pàgina 46 — Punts clau per recordar

Càrrega Primer, quines operacions fa l'aplicació i amb quina freqüència

Embeure Per defecte: una lectura, una escriptura atòmica (≤ 16 MB)

Referenciar Quan la cardinalitat és gran o cal accés independent

Cardinalitat 1:pocs embegut · 1:N referència · 1:S el fill apunta al pare

Patrons Representació, freqüència d'accés i agrupació Validació $jsonSchema amb required, properties i bsonType

Consell final: el model depèn de com l'aplicació accedeix a les dades.

### Pàgina 47 — Referències

- Curs M320: Data Modeling (MongoDB University)
https://learn.mongodb.com/

- Data Modeling a la documentació de MongoDB
https://www.mongodb.com/docs/manual/data-modeling/

- Building with Patterns: A Summary
https://www.mongodb.com/blog/post/building-with-patterns-a-summary

- 6 Rules of Thumb for MongoDB Schema Design
https://www.mongodb.com/blog/post/6-rules-of-thumb-for-mongodb-schema-design

- Schema Validation
https://www.mongodb.com/docs/manual/core/schema-validation/

- Model Tree Structures
https://www.mongodb.com/docs/manual/applications/data-models-tree-structures/

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
