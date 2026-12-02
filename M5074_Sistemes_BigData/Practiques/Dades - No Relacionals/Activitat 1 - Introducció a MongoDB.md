# Activitat 1: Introducció a MongoDB

**Mòdul:** M5074 – Sistemes de BigData · **Curs:** 2026/2027  

> Guia ampliada i transcripció del contingut textual de la pràctica. Les captures originals no s’incrusten; els resultats llegibles es recullen a la guia. Les ampliacions són explicatives i no representen una nova execució.


## Guia de la pràctica

L'activitat combina MongoDB Atlas, Compass i una instància local amb Docker. Es treballa sobre `sample_training.zips` i `sample_training.posts`. Primer es comprova la connectivitat; després s'executen consultes de lectura i finalment operacions CRUD. Cal fer les modificacions sobre una còpia de laboratori: diverses ordres afecten tota la col·lecció.

### 1. Preparació de l'entorn (guia complementària)

A Atlas, crea el clúster, carrega el conjunt de dades de mostra i utilitza la URI que proporciona el botó Connect. No publiquis contrasenyes a GitHub. Les captures de les pàgines 3–5 del PDF mostren el clúster, Compass i el contenidor local.

```powershell
docker run -d --name iabd-mongo -p 127.0.0.1:27017:27017 -v mongo_data:/data/db mongo
docker exec -it iabd-mongo mongosh
```

La restauració del conjunt de mostra requereix disposar del fitxer d'arxiu corresponent; per exemple, si es diu `sampledata.archive`:

```powershell
docker cp sampledata.archive iabd-mongo:/tmp/sampledata.archive
docker exec iabd-mongo mongorestore --archive=/tmp/sampledata.archive
```

### 2. Consultes i operadors

| Operador | Funció |
|---|---|
| `find()` | Retorna un cursor amb els documents coincidents |
| `findOne()` | Retorna un document; sense sort no garanteix un ordre concret |
| `countDocuments()` | Recompte dels documents que compleixen el filtre |
| `$ne`, `$lt`, `$gt` | Diferent, inferior i superior |
| `$nor` | Cap de les condicions és certa |
| `$expr`, `$toInt` | Comparar camps i convertir el codi postal numèric |
| `$in`, `$regex`, `$slice` | Pertinença, cerca de text i projecció parcial d'arrays |

Resultats llegibles de les captures: 35 documents de SAN DIEGO (p. 8), 716 documents amb menys de 100 habitants (p. 9), estats CA i TX i codi postal 36419 d'ALLEN (p. 10). Són resultats de la pràctica, no d'una execució nova.

### 3. Actualitzacions

`$set` assigna o crea camps, `$inc` incrementa nombres, `$push` afegeix elements a un array, `tags.$` modifica el primer element coincident, `$rename` canvia el nom d'un camp i `$unset` l'elimina. El filtre buit `{}` afecta tots els documents. En el PDF, l'actualització de `prov` afecta 29.474 documents i l'increment de població afecta quatre documents (p. 17–18). Repetir `$inc` o `$push` no és idempotent. Les coordenades i poblacions de les insercions són les dades de l'exercici, no dades geogràfiques verificades.


## Desenvolupament original per pàgines

Es conserva l’ordre dels exercicis i les explicacions de la font. Les comandes llargues poden aparèixer repartides entre pàgines; no s’han inventat sortides de les captures.


### Pàgina 3 del PDF


Activitat 1: Introducció a MongoDB
1. (1p) Crea un clúster a MongoAtlas, carrega les dades d'exemple i adjunta captures de
pantalla de:
- Dashboard del clúster
- Bases de dades / col·leccions creades
A continuació, connecta't mitjançant MongoDB Compass i adjunta una captura
de pantalla després de connectar amb el clúster.


### Pàgina 4 del PDF


Realitza una nova instal·lació en local amb un contenidor Docker i carrega també
les dades d'exemple. Comprova que et pots connectar mitjançant MongoDB
Compass .


### Pàgina 5 del PDF


2. (2p) Fent ús de mongosh, escriu les ordres necessàries i adjunta el resultat de les
consultes per a:
a. Obtenir les bases de dades creades.


### Pàgina 6 del PDF


Comanda: show dbs
a. Sobre la base de dades sample_training i la col·lecció zips:
i.
Recupera tots els documents.
Comandes:


```text
use sample_training
db.zips.find()
```


### Pàgina 7 del PDF


ii.
Recupera el primer document.
Comanda:


```text
db.zips.findOne()
```


### Pàgina 8 del PDF


iii.
Recupera els documents de la ciutat de SAN DIEGO.
Comanda:


```text
db.zips.find({ city: "SAN DIEGO" })
```


iv.
Esbrina quants documents hi ha de la ciutat de SAN
DIEGO.
Comanda:


```text
db.zips.countDocuments({ city: "SAN DIEGO" })
```


### Pàgina 9 del PDF


v.
Recupera els documents la ciutat dels quals sigui SAN
DIEGO però no pertanyin a l'estat de CA.
Comanda:


```text
db.zips.find({ city: "SAN DIEGO",  state: { $ne: "CA" } })
```


vi.
Esbrina quants documents tenen menys de 100
persones (camp pop).
Comanda:


```text
db.zips.countDocuments({ pop: { $lt: 100 } })
```


### Pàgina 10 del PDF


vii.
Obté els estats de la ciutat de SAN DIEGO(Solució: [ 'CA',
'TX' ]).
Comanda:


```text
db.zips.distinct("state", { city: "SAN DIEGO" })
```


viii.
Quin és el codi postal de la ciutat ALLEN que no té
habitants (només recupera el zip, no ens interessa cap
altre camp, ni el _id).
Comanda:


```text
db.zips.find({ city: "ALLEN", pop: 0 }, { _id: 0, zip: 1 })
```


### Pàgina 11 del PDF


ix.
Llistat amb els 5 codis postals més poblats (mostra els
documents complets).


### Pàgina 12 del PDF


Comanda:


```text
db.zips.find().sort({ pop: -1 }).limit(5)
```


x.
Quantitat de documents que no tenen menys de 5.000
habitants ni més de 1.000.000 (has d'utilitzar
l'operador $nor).
Comanda:


```text
db.zips.countDocuments({$nor: [{ pop: { $lt: 5000 } },{ pop: {
$gt: 1000000 } }]})
```


### Pàgina 13 del PDF


xi.
Quants documents tenen més habitants que el seu propi
codi postal (camp zip).
Comanda:


```text
db.zips.countDocuments({$expr: {$gt: ["$pop", { $toInt:
"$zip" }]}})
```


b. Sobre la col·lecció posts esbrina:
i.
Quants missatges tenen les etiquetes restaurant
o moon.
Comanda:


```text
db.posts.countDocuments({tags: { $in: ["restaurant",
"moon"] } })
```


ii.
Els missatges que tenen algun comentari que ha escrit
l'usuari Salena Olmos.


### Pàgina 14 del PDF


Comanda:


```text
db.posts.find({"comments.author": "Salena Olmos" })
```


iii.
Els comentaris (amb el seu cos i email) que ha escrit
l'usuari Salena Olmos.
Comanda:


### Pàgina 15 del PDF


```text
db.posts.aggregate([{ $unwind: "$comments" },{ $match: {
"comments.author": "Salena Olmos" } },{ $project: { _id: 0,
```


body: "$comments.body", email: "$comments.email" } }])
iv.
Recupera els missatges que body continguin la
paraula earth, i retorna el títol, 3 comentaris i 5
etiquetes.
Comanda:


```text
db.posts.find({ body: { $regex: /earth/i } },{_id: 0,title: 1,
```


comments: { $slice: 3 }, tags: { $slice: 5 }})


### Pàgina 16 del PDF


3. (2p) Escriu les ordres necessàries per realitzar les operacions següents sobre la
col·lecció zips:
a. Crea una entrada amb les dades següents:
{ city: Blanes,
zip: '17300',
loc: {  x: 41.6761097, y: 2.7817574 },
pop: 38790,
state: 'Espanya' }
Comanda:


```text
db.zips.insertOne({city: "Blanes",zip: "17300",loc: { x: 41.6761097, y:
```


2.7817574 },pop: 38790,state: "Espanya"});
a. Crea una entrada amb les dades del codi postal on vius (si és el
mateix codi postal, en crea un de diferent).
Comanda:


```text
db.zips.insertOne({city: "Malgrat de Mar",zip: "08380",loc: { x: 41.6468, y:
```


2.7428 },pop: 18500,state: "Espanya"});


### Pàgina 17 del PDF


b. Modifica la població del teu codi postal a 1.000.000.
Comanda:


```text
db.zips.updateOne({ zip: "08380" },{ $set: { pop: 1000000 } });
```


c. Incrementa la població de tots els documents de Espanya 666
persones.
Comanda:


```text
db.zips.updateMany({ state: "Espanya" },{ $inc: { pop: 666 } });
```


### Pàgina 18 del PDF


d. Afegeix un camp ”prov”amb valor Girona a tots els documents.
Comanda:


```text
db.zips.updateMany({},{ $set: { prov: "Girona" } });
```


e. Modifica els documents de Espanya i afegeix un atribut tags que
contingui un matriu buit.
Comanda:


```text
db.zips.updateMany({ state: "Espanya" },{ $set: { tags: [] } });
```


### Pàgina 19 del PDF


f. Modifica tots els documents de la província de Girona i afegeix a
l'atribut tags el valor sun.
Comanda:


```text
db.zips.updateMany({ prov: "Girona" },{ $push: { tags: "sun" } });
```


g. Modifica el valor del sun teu codi postal i substitueix-lo per house.
Comanda:


```text
db.zips.updateOne({ zip: "08380", tags: "sun" },{ $set: { "tags.$": "house" }
});
```


### Pàgina 20 del PDF


h. Reanomena als documents de la província de Girona l'atribut ”prov”
per “província”
Comanda:


```text
db.zips.updateMany({ prov: "Girona" },{ $rename: { "prov": "província" } });
```


i. Elimina les coordenades del zip 17300.
Comanda:


```text
db.zips.updateOne({ zip: "17300" },{ $unset: { loc: "" } });
```


### Pàgina 21 del PDF


j. Elimina la teva entrada.
Comanda:


```text
db.zips.deleteOne({ zip: "08380" });
```

