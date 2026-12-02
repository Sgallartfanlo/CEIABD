# MongoDB i Python

> M5074 · Sistemes de Big Data · NoSQL  

## Com utilitzar aquests apunts

La primera part és una guia complementària amb explicacions i exemples didàctics. La segona conserva el desenvolupament del PDF, ordenat per pàgines i blocs de contingut, incloent-hi les consultes i els resultats textuals disponibles. Els resultats del material són exemples, no mesures noves. Les credencials de connexió s’han substituït per marcadors quan s’han detectat.

## Guia d'estudi ampliada

PyMongo és el driver de Python. `MongoClient` gestiona connexions reutilitzables i descobriment de topologia; el màxim del pool no implica obrir totes les connexions immediatament. Cal distingir el timeout de selecció de servidor, el de connexió i el d'escriptura.

```python
import os
from pymongo import MongoClient
from pymongo.errors import PyMongoError

with MongoClient(os.getenv("MONGODB_URI", "mongodb://localhost:27017"),
                 serverSelectionTimeoutMS=5000) as client:
    try:
        client.admin.command("ping")
        people = client.iabd.people
        result = people.insert_one({"nom": "Anna", "edat": 22})
        print(people.find_one({"_id": result.inserted_id}))
        people.update_one({"_id": result.inserted_id}, {"$inc": {"edat": 1}})
        for doc in people.find({"edat": {"$gte": 18}}).sort("edat", 1).limit(10):
            print(doc)
    except PyMongoError as exc:
        print(type(exc).__name__)
```

Els operadors MongoDB es representen amb diccionaris Python; les fases d'agregació, amb una llista. Els ObjectId no són strings normals. Les transaccions multi-document requereixen una topologia compatible i sessions; una callback pot repetir-se en cas de reintents, de manera que cal evitar efectes externs no idempotents.

### Repàs resolt

- `find_one()` retorna un document o `None`; `find()` retorna un cursor.
- `insert_one()` retorna un resultat amb `inserted_id`.
- `matched_count` i `modified_count` poden diferir si el valor ja era el mateix.
- No incloure contrasenyes o URIs reals al repositori: usar variables d'entorn.

---

## Desenvolupament del material original

### Pàgina 2

**Índex**

MongoDB i Python....................................................................................................................1 Introducció a MongoDB i Python.............................................................................................. 3

Hola PyMongo.....................................................................................................................3 MongoClient........................................................................................................................4

Paràmetres addicionals.................................................................................................4 Pool de connexions.......................................................................................................5 Connexió a una rèplica................................................................................................. 5 Bases de dades i col·leccions Lazy.............................................................................. 6 Tolerància a fallades!.................................................................................................... 6 Primeres consultes..............................................................................................................7

BSON............................................................................................................................8 Agregacions.................................................................................................................. 8 Treballant amb cursors..................................................................................................... 12

Limitar......................................................................................................................... 12 Ordenant..................................................................................................................... 12 Saltant.........................................................................................................................14 CRUD................................................................................................................................15

Inserció........................................................................................................................15 Esborrat.......................................................................................................................17 Modificació.................................................................................................................. 17 Operacions consistents.....................................................................................................18

Preferències de lectura............................................................................................... 18 Escriptures consistents............................................................................................... 19 Transaccions.....................................................................................................................20

Tipus d' API................................................................................................................. 20 Hola Mundo Callback API........................................................................................... 20 Cas d'us – SaPA Login........................................................................................................... 23

Estructura..........................................................................................................................23 Configuració......................................................................................................................24 Plànols.............................................................................................................................. 27 Connexió...........................................................................................................................29 Plantilles............................................................................................................................31 Referències.............................................................................................................................36

### Pàgina 3

**Introducció a MongoDB i Python**

Per accedir a MongoDB des de Python utilitzarem la llibreria PyMongo. Per instal·lar la llibreria mitjançant pip farem servir el comandament (recorda fer-ho dins d'un entorn virtual). Es recomana consultar la documentació o l' API per a qualsevol dubte o aclariment.

```text
pip install pymongo
```

**Hola PyMongo**

Ens creem en el nostre mongoDB server, una base de dades anomenada iabd (amb una col·lecció "people", i introduïm un parell de documents d'exemple. P,e;

```text
yo = { "nom": "Pepe", "edat": 45, "profesion": "Professor" }
```

Un exemple bàsic,p er accedir a la base de dades, podria ser similar a:

```text
from pymongo import MongoClient
```

```text
cliente = MongoClient('mongodb://localhost:27017')
```

```text
iabd_db = cliente.iabd
```

```text
# Recuperem les col·leccions
```

```text
print(iabd_db.list_collection_names())
```

```text
people_coll = iabd_db.people
```

```text
# Recuperem una persona
```

```text
persona = people_coll.find_one()
```

```text
print(persona)
```

### Pàgina 4

**MongoClient**

A partir de la URI de connexió a MongoDB, hem d'instànciar la classe MongoClient, ja sigui passant-li una URI amb la cadena de connexió, o mitjançant paràmetres:

```text
uri = "mongodb+srv://<usuari>:<contrasenya>@host"
```

```text
cliente = MongoClient(uri)
```

**Paràmetres addicionals**

A l'hora de crear el client, també podem indicar-li diferents opcions de configuració:

```text
cliente200Retry = MongoClient(uri, connectTimeoutMS=200, retryWrites=True)
```

Realment, en instànciar el client, s'inicialitza un pool de connexions, de manera que es creen 100 connexions, i en comptes de crear i destruir una connexió per cada petició, es reutilitzen, de manera que cada petició assigna i allibera una connexió conforme necessitat. Per defecte, la mida del pool és de 100 connexions.

### Pàgina 5

**Pool de connexions**

Podem obtenir informació de la connexió mitjançant la propietat state. Per exemple, en el nostre cas, ens hem connectat a MongoAtlas i de la sortida de l'estat podem veure els diferents hosts que formen part del conjunt de rèpliques:

```text
cliente = MongoClient('mongodb+srv://<usuari>:<contrasenya>@cluster0.dfaz5er.mongodb.net/')
```

```text
print(cliente.state)
```

```text
# Database(MongoClient(host=['ac-opunia9-shard-00-01.dfaz5er.mongodb.net:27017',
'ac-opunia9-shard-00-02.dfaz5er.mongodb.net:27017',
'ac-opunia9-shard-00-00.dfaz5er.mongodb.net:27017'], document_class=dict, tz_aware=False,
connect=True, authsource='admin', replicaset='atlas-4wikkb-shard-0', tls=True), 'state')
```

**Connexió a una rèplica**

Si ens volem connectar a un conjunt de rèpliques i indicar els nodes als quals ens podem connectar, podem separar els hosts amb comes i indicar finalment amb un paràmetre el nom del conjunt de rèpliques:

```text
cliente =
MongoClient('mongodb://<usuari>:<contrasenya>@host1:puerto1,host2:puerto2/?replicaSet=nombreReplica')
```

A partir del client, podem obtenir informació diversa. Per exemple, podem recuperar un llistat de les bases de dades mitjançant list_database_names():

```text
print(cliente.list_database_names())
```

```text
# ['sample_airbnb', 'sample_analytics', 'sample_geospatial',
'sample_guides', 'sample_mflix', 'sample_restaurants',
'sample_supplies', 'sample_training', 'sample_weatherdata', 'admin',
'local']
```

Per connectar-nos a una base de dades en concret, únicament hi accedirem com una propietat del client:

```text
bd = cliente.sample_mflix
```

```text
bd = cliente["sample_mflix"] # tb podem accedir com si fos un
diccionari
```

### Pàgina 6

**Bases de dades i col·leccions Lazy**

És convenient tenir en compte que tants les col·leccions com les bases de dades es creen i es carreguen de forma mandrosa, això és, fins que no realitzem una operació sobre elles, no s'hi accedeix realment. Així doncs, per crear realment una col·lecció, hem d'inserir un document en ella.

Un cop tenim la base de dades, el següent pas és obtenir una col·lecció:

```text
coleccion = bd.movies
coleccion = bd["movies"]
```

Si volem obtenir el nom de totes les col·leccions farem servir el mètode list_collection_names():

```text
print(bd.list_collection_names())
```

```text
['users', 'movies', 'sessions', 'theaters', 'comments']
```

**Tolerància a fallades!**

En crear una connexió, convé especificar la mida del pool i el timeout de les connexions:

```text
db = MongoClient(URI, maxPoolSize=50, wtimeout=2500)[nombreBD]
```

Es recomana sempre especificar un wtimeout, ja que quan es realitza una escriptura amb majoria d'escriptures, si fallés algun node no es quedaria penjat esperant.

Si no trobés el servidor, llançarà un ServerSelectionTimeoutError el qual hauríem de capturar.

### Pàgina 7

**Primeres consultes**

Finalment, sobre una col·lecció ja podem realitzar consultes i altres operacions:

```text
movies = bd.movies
```

```text
movies.count_documents({})
```

```text
# 23530
```

```text
movies.find_one()
```

```text
# {'_id': ObjectId('573a1390f29313caabcd4135'), 'plot': 'Three men hammer on
an anvil and pass a bottle of beer around.', 'genres': ['Short'], 'runtime':
1, 'cast': ['Charles Kayser', 'John Ott'], 'num_mflix_comments': 1, 'title':
'Blacksmith Scene', 'fullplot': 'A stationary ...', 'countries': ['USA'],
'released': datetime.datetime(1893, 5, 9, 0, 0), 'directors': ['William K.L.
Dickson'], 'rated': 'UNRATED', 'awards': {'wins': 1, 'nominations': 0,
'text': '1 win.'}, 'lastupdated': '2015-08-26 00:03:50.133000000', 'year':
1893, 'imdb': {'rating': 6.2, 'votes': 1189, 'id': 5}, 'type': 'movie',
'tomatoes': {'viewer': {'rating': 3.0, 'numReviews': 184, 'meter': 32},
'lastUpdated': datetime.datetime(2015, 6, 28, 18, 34, 9)}}
```

Per exemple, podem filtrar les pel·lícules l'actriu de les quals sigui Salma Hayek. En realitzar la consulta, find retorna un cursor, el qual podem recórrer:

```text
cursor = movies.find( { "cast": "Salma Hayek" } )
```

```text
for movie in cursor:
```

```text
print(movie)
```

Si volem comptar els documents que compleixen un criteri, en comptes de find, farem servir count_documents passant-li el criteri de filtratge:

```text
cantidad = movies.count_documents( { "cast": "Salma Hayek" } )
```

Per seleccionar els camps que volem recuperar, necessitem passar un segon paràmetre amb la projecció:

```text
cursor = movies.find( { "cast": "Salma Hayek" }, { "title": 1, "cast": 1} )
```

```text
for movie in cursor:
```

```text
print(movie)
```

### Pàgina 8

Com ja vam veure en fer consultes en sessions anterior, si no volem el camp _id, hem d'indicar-ho:

```text
cursor = movies.find( { "cast": "Salma Hayek" }, { "title": 1, "cast": 1,
"_id": 0} )
```

```text
for zip in cursor:
```

```text
print(zip)
```

**BSON**

Quan necessitem passar els documents BSON a JSON, utilitzarem la funció dumps que transforma el document a JSON:

```text
cursor = movies.find( { "cast": "Salma Hayek" } )
```

```text
from bson.json_util import dumps
```

```text
print(dumps(cursor, indent=2))
```

```text
"""
```

```text
[
```

```text
{
```

```text
"_id": {
```

```text
"$oid": "573a1399f29313caabceea6d"
```

```text
},
```

```text
"plot": "Cynical look at a 50's rebellious Rocker who has to confront his future, thugs
with knives, and the crooked town sheriff.",
```

```text
"genres": [
```

```text
"Action","Drama"
```

```text
],
```

```text
"runtime": 95,
```

```text
"rated": "R",
```

```text
"cast": [
```

```text
"David Arquette",
```

```text
"John Hawkes",
```

```text
"Salma Hayek",
```

```text
"Jason Wiles"
```

```text
],
```

```text
...
```

```text
"""
```

```text
"""
```

### Pàgina 9

**Agregacions**

Per realitzar consultes mitjançant el framework d'agregació, farem servir el mètode aggregate, el qual rep un array amb el pipeline:

Per exemple, vam recuperar el títol i el càsting de les pel·lícules dirigides per Sam Raimi:

```text
match_stage = { "$match": { "directors": "Sam Raimi" } }
```

```text
project_stage = { "$project": { "_id": 0, "title": 1, "cast": 1 } }
```

```text
pipeline = [
```

```text
match_stage,
```

```text
project_stage
```

```text
]
```

```text
sam_raimi_aggregation = movies.aggregate(pipeline)
```

```text
for movie in sam_raimi_aggregation:
```

```text
print(movie)
```

Un altre exemple, on recuperem els directors i la valoració mitjana de les seves pel·lícules, ordenades de millor a pitjor:

```text
unwind_stage = { "$unwind": "$directors" }
```

```text
group_stage = {
```

```text
"$group": {
```

```text
"_id": {
```

```text
"director": "$directors"
```

```text
},
```

```text
"average_rating": { "$avg": "$imdb.rating" }
```

```text
}
```

```text
}
```

```text
sort_stage = {
```

### Pàgina 10

```text
"$sort": { "average_rating": -1 }
```

```text
}
```

```text
# Creamos un pipeline con las tres fases
```

```text
pipeline = [
```

```text
unwind_stage,
```

```text
group_stage,
```

```text
sort_stage
```

```text
]
```

```text
director_ratings = movies.aggregate(pipeline)
```

```text
for director in director_ratings:
```

```text
print(director)
```

O realitzem un join entre les pel·lícules i els seus comentaris per recuperar una pel·lícula pel seu identificador:

```text
from bson.objectid import ObjectId
```

```text
peliculaId = "573a13aef29313caabd2c349"
```

```text
pipeline = [
```

```text
{
```

```text
"$match": {
```

```text
"_id": ObjectId(peliculaId)
```

```text
}
```

```text
}, {
```

```text
"$lookup": {
```

### Pàgina 11

```text
"from": "comments",
```

```text
"localField": "_id",
```

```text
"foreignField": "movie_id",
```

```text
"as": 'comentarios'
```

```text
}
```

```text
}
```

```text
]
```

```text
peliculaConComentarios = movies.aggregate(pipeline).next()
```

```text
print(peliculaConComentarios)
```

### Pàgina 12

**Treballant amb cursors**

A continuació vam realitzar algunes operacions sobre els cursors amb PyMongo i a comparar a com podem realitzar la mateixa operació mitjançant el motor d'agregacions.

**Limitar**

Sobre el cursor podem restringir la quantitat de resultats retornats mitjançant el mètode .limit() equivalent a l'agregació $limit:

```text
limited_cursor = movies.find(
```

```text
{ "directors": "Sam Raimi" },
```

```text
{ "_id": 0, "title": 1, "cast": 1 }
```

```text
).limit(2)
```

```text
for movie in limited_cursor:
```

```text
print(movie)
```

```text
pipeline = [
{ "$match": { "directors": "Sam Raimi" } },
{ "$project": { "_id": 0, "title": 1, "cast": 1 } },
{ "$limit": 2 }
]
limited_aggregation = movies.aggregate( pipeline )
for movie in limited_aggregation:
print(movie)
```

**Ordenant**

Per ordenar usarem el mètode ,sort() que a més dels camps d'ordenació, indicarem si el criteri serà ascendent (ASCENDING) o descendent (DESCENDING), de forma similar a com ho fem amb l'operació d'agregació $sort:

### Pàgina 13

```text
from pymongo import DESCENDING, ASCENDING
```

```text
sorted_cursor = movies.find(
```

```text
{ "directors": "Sam Raimi" },
```

```text
{ "_id": 0, "year": 1, "title": 1, "cast": 1 }
```

```text
).sort("year", ASCENDING)
```

```text
for movie in sorted_cursor:
```

```text
print(movie)
```

En el cas de tenir una clau composta d'ordenació, li passarem com a paràmetre una llista de tuples clau/criteri:

```text
sorted_cursor = movies.find(
```

```text
{ "cast": "Tom Hanks" },
```

```text
{ "_id": 0, "year": 1, "title": 1, "cast": 1 }
```

```text
).sort([("year", ASCENDING), ("title", ASCENDING)])
```

```text
for movie in sorted_cursor:
```

```text
print(movie)
```

```text
#Agregació
```

```text
pipeline = [
```

```text
{ "$match": { "cast": "Tom Hanks" } },
```

```text
{ "$project": { "_id": 0, "year": 1, "title": 1, "cast": 1 } },
```

```text
{ "$sort": { "year": ASCENDING, "title": ASCENDING } }
```

```text
]
```

```text
sorted_aggregation = movies.aggregate( pipeline )
```

### Pàgina 14

```text
for movie in sorted_aggregation:
```

```text
print(movie)
```

**Saltant**

Quan paginem els resultats, per saltar els documents, farem ús del mètode .skip(), el qual és similar a l'operació $skip.

Per exemple, la següent consulta retorna 13 documents, de manera que en saltar-nos 12, només ens en retornarà un:

```text
skipped_sorted_cursor = movies.find(
```

```text
{ "directors": "Sam Raimi" },
```

```text
{ "_id": 0, "title": 1, "year": 1, "cast": 1 }
```

```text
).sort("year", ASCENDING).skip(12)
```

```text
for movie in skipped_sorted_cursor:
```

```text
print(movie)
```

```text
#Agregación
```

```text
pipeline = [
```

```text
{ "$match": { "directors": "Sam Raimi" } },
```

```text
{ "$project": { "_id": 0, "year": 1, "title": 1, "cast": 1 } },
```

```text
{ "$sort": { "year": ASCENDING } },
```

```text
{ "$skip": 12 }
```

```text
]
```

```text
sorted_skipped_aggregation = movies.aggregate( pipeline )
```

```text
for movie in sorted_skipped_aggregation:
```

```text
print(movie)
```

### Pàgina 15

**CRUD**

Per a aquestes operacions, anem a treballar amb la col·lecció iabd.people que utilitzem en la primera classe de mongo.

**Inserció**

```text
from pymongo import MongoClient
```

```text
cliente =
MongoClient("mongodb+srv://<usuari>:<contrasenya>@cluster0.4hm7u8y.mongodb.net/?retryW
rites=true&w=majority", server_api=ServerApi('1'))
```

```text
bd = cliente.iabd
```

```text
people = bd.people
```

```text
yo = { "nombre": "Francesc Barragan", "edad": 50, "profesion": "Profesor" }
```

```text
resultado = people.insert_one(yo)
```

```text
print(resultado.acknowledged)   # True
```

```text
print(resultado.inserted_id)    # 6366b5c85afaf1b75dc90a20
```

Després de realitzar una operació d' inserció amb insert_one, obtenim un objecte InsertOneResult del qual cal destacar dos camps:

- 
acknowledged: un camp booleà que ens indica si l'operació ha estat exitosa, o False
quan indiquem un WriteConcern(w=0), és a dir, és escriptura fire-and-forget.

- 
inserted_id: valor de l' ObjectId.

Si volem inserir més d'un document alhora, farem servir insert_many, el qual retorna un objecte InsertManyResult.

Unir Ja hem estudiat que en inserir un document que està relacionat amb un altre, necessitem que els camps continguin el mateix valor (normalment, l'ObjectId)

### Pàgina 16

Per exemple, si volem afegir un comentari a una pel·lícula, hem d'unir l'identificador de la pel·lícula en cada comentari fent ús d'objecte ObjectId:

```text
from bson.objectid import ObjectId
```

```text
comments = db.comments
```

```text
comment_doc = {"name": usuario.nombre, "email": usuario.email,
```

```text
"movie_id": ObjectId(movie_id), "text": comentario, "date": fecha}
```

```text
comments.insert_one(comment_doc))
```

Gestió d' errors A l'hora d'inserir un document es pot donar el cas de llançar un DuplicateKeyError, ja sigui per l'atribut identificador o per un índex de tipus únic. En aquest cas, podem capturar l' excepció i ajustar el comportament o informar l'usuari, depenent de la gravetat de l'error.

Per exemple, si inserim una persona amb un _id que ja existeix:

```text
doc = {
```

```text
"_id": 1,
```

```text
"nombre": "Aitor Medrano"
```

```text
}
```

```text
try:
```

```text
result = people.insert_one(doc)
```

```text
print(res.inserted_id)
```

```text
except errors.DuplicateKeyError:
```

```text
usuario_id = doc["_id"]
```

```text
print(f"El usuario #{usuario_id} ya existe en el sistema.")
```

### Pàgina 17

**Esborrat**

L'esborrat de document és similar a la creació, podent utilitzar delete_one per esborrar el primer document trobat, o delete_many per esborrar tots els documents trobats:

```text
resultado = people.delete_many({ "edad" : 45})
```

```text
print(resultado.deleted_count)
```

En ambdues operacions, obtenim un objecte DeleteResult del qual destaquem la propietat deleted_count per esbrinar quants documents han estat eliminats.

Esborrat de col·leccions Per buidar una col·lecció, podem esborrar tots els documents:

```text
people.delete_many({})
```

Tot i que és millor esborrar la col·lecció sencera:

```text
people.drop()
```

**Modificació**

De forma similar a com ho hem realitzat mitjançant mongosh, per modificar documents emprarem els mètodes update_one i update_many, els quals retorna un objecte UpdateResult:

```text
resultado = people.update_one({"nombre":"Francesc Barragan"},
{"$set":{"nombre":"Francesc Barragan", "salario": 123456}})
```

```text
print(resultado.matched_count)
```

```text
print(resultado.modified_count)
```

Tal com vam veure, en les operacions update, li podem passar un tercer paràmetre (opcional) amb upsert=False (valor per defecte) op True, quan vulguem que s'insereixi un nou document si no en troba cap. En aquest cas, modified_count i matched_count seran 0.

Un altre argument opcional que convé conèixer és bypass_document_validation=False (valor per defecte), el qual, si el posem a True ignorarà les validacions (si n'hi ha alguna) per als documents que modifiquem.

Operador

Recorda utilitzar un operador de modificació en el segon paràmetre. Si no, el document del segon paràmetre substituirà per complet el document trobat.

### Pàgina 18

**Operacions consistents**

**Preferències de lectura**

Per realitzar lectures consistents podem configurar les preferències de lectura, tal com vam veure en la sessió sobre replicació.

Per a això, PyMongo ofereix un conjunt de classes per indicar les preferències de lectura, les quals podem configurar a nivell de client:

Nivells de lectura

Els diferents nivells venen definits en l' objecte ReadPreference el qual ofereix els valors estudiats en la sessió de replicació: PRIMARY, PRIMARY_PREFERRED, SECONDARY, SECONDARY_PREFERRED i NEAREST.

```text
client = MongoClient(
```

```text
'localhost:27017',
```

```text
replicaSet='iabd',
```

```text
readPreference='secondaryPreferred')
```

Si en comptes d'indicar la preferència a nivell de client, ho volem realitzar a nivell de base de dades o de col·lecció, hem d'emprar els mètodes get_database i get_collection passant-li un segon paràmetre amb l'opció desitjada:

```text
from pymongo import ReadPreference
```

```text
print(client.read_preference)   # SecondaryPreferred(tag_sets=None)
```

```text
db = client.get_database('iabd', read_preference=ReadPreference.SECONDARY)
```

```text
print(db.read_preference)       # Secondary(tag_sets=None)
```

```text
coll = db.get_collection('people', read_preference=ReadPreference.PRIMARY)
```

```text
print(coll.read_preference)     # Primary()
```

Finalment, si en qualsevol moment volem canviar les preferències a nivell de col·lecció, podem emprar el mètode with_options:

```text
coll2 = coll.with_options(read_preference=ReadPreference.NEAREST)
```

### Pàgina 19

```text
print(coll.read_preference)     # Primary()
```

```text
print(coll.read_preference)     # Nearest(tag_sets=None)
```

**Escriptures consistents**

Tal com vam veure en la sessió de replicació, per indicar la consistència en l'escriptura, farem ús de la propietat write_concern. Per a això, de la mateixa manera que hem indicat la preferència de lectura, fem ús del mètode with_options:

```text
coll.with_options(write_concern=WriteConcern(w="majority")).insert_one({
```

```text
"nombre": nombre,
```

```text
"email": email,
```

```text
"password": hashed_pw
```

```text
})
```

Si tenim una aplicació crítica, no ens podem permetre perdre les dades. Per això, necessitem que les escriptures es propaguin a la majoria dels nodes amb l'opció w: majority per assegurar-nos que les escriptures es propaguen a la majoria de nodes del conjunt de nodes.

Si succeeix un problema en els nodes secundaris, pot ser que el primari no rebi els ACK necessaris. Si arriben més escriptures que lectures, pot arribar el moment en què es produeixi un embús.

Per evitar això, per a cada escriptura que realitzem amb la majoria dels nodes, sempre cal indicar un timeout. La longitud del timeout vindrà determinada per la xarxa i el maquinari que disposem, però sempre hem d'indicar-ho.

```text
coll.with_options(write_concern=WriteConcern(w="majority", wtimeout="2500").insert_one({
```

```text
"nombre": nombre,
```

```text
"email": email,
```

```text
"password": hashed_pw
```

```text
})
```

Escriptures massives

En ocasions necessitem executar una bateria d'operacions a granel (bulk) les quals s'executen com un procés batch. Per a això s' empra el mètode bulk_write:

resultat = db.test.bulk_write(array_operaciones)

### Pàgina 20

**Transaccions**

Ja hem comentat en nombroses ocasions tota operació en un únic document és atòmica, d'aquí embeure documents i arrelaments per modelar les relacions de dades en un sol document.

Quan necessitem atomicitat de lectures i escriptures entre diversos documents (en una o més col·leccions), MongoDB suporta transaccions multidocument. Mitjançant les transaccions distribuïdes, les transaccions pot operar entre diverses operacions, col·leccions, bases de dades, documents i particions (shards).

**Tipus d' API**

MongoDB ofereix dos API per utilitzar transaccions. La primera, coneguda com a Core API, disponible des de la versió 4.0 de MongoDB, té una sintaxi similar a les bases de dades relacionals (per exemple, amb operacions com start_transaction i commit_transaction), i la segona es coneix com a Callback API, des de la versió 4.2, el qual és l'enfocament actualment recomanat.

El Core API no ofereix lògica de reintents per a la majoria d' errors i necessita que el desenvolupador programi la lògica de les operacions, la funció transaccional que realitza commit i la lògica d' errors i reintents necessària.

En canvi, el Callback API ofereix una única funció que engloba un alt grau de funcionalitat comparades amb el Core API, incloent-hi l'inici d'una transacció associada a una sessió lògica, executar la funció definida com  a callback i realitzant el commit de la transacció (o avortant-la en cas d'error). Aquesta funció també inclou la lògica de reintents per manejar els errors en fer commit.

En ambdues APIs, el desenvolupador es responsabilitza d' iniciar la sessió lògica que s' utilitzarà en la transacció. Ambdues APIs requereixen que les operacions transaccionals s'eixisquen a aquesta sessió lògica (passant-la com a paràmetre a cada operació). Cada sessió lògica a MongoDB registra el temps i la seqüència de les operacions en el context complet del desplegament de MongoDB.

**Hola Mundo Callback API**

Vam simular que tenim una aplicació de gestió d'un magatzem, en la qual hem de realitzar les següents operacions dins d'una transacció:

```text
pedidos.insert_one({"producto": "ps5", "cantidad": 100}, session=miSesion)
```

```text
inventario.update_one({"producto": "ps5", "cantidad": {"$gte": 100}},
```

```text
{"$inc": {"cantidad": -100}}, session=miSesion)
```

Vegem mitjançant un exemple el flux del codi transaccional fent ús del Callback API.

### Pàgina 21

almacenTransaccional.py

```text
from pymongo import MongoClient, ReadPreference
from pymongo.write_concern import WriteConcern
from pymongo.read_concern import ReadConcern
uriString =
'mongodb+srv://<usuari>:<contrasenya>@cluster0.4hm7u8y.mongodb.net/?retryWrites=true&w=majority'
cliente = MongoClient(uriString)
miWCMajority = WriteConcern('majority', wtimeout=1000)
# Paso 0: Creamos dos colecciones e insertamos un documento en cada una
bd = client.get_database( "iabd", write_concern=miWCMajority)
bd.pedidos.insert_one({"producto": "ps5", "cantidad":0})
bd.inventario.insert_one({"producto": "ps5", "cantidad": 1000})
# Paso 1: Definir el callback que indica la secuencia de las operaciones a realizar dentro de
la transacción
def callback(miSesion):
pedidos = miSesion.cliente.iabd.pedidos
inventario = miSesion.cliente.iabd.inventario
# Importante: Debemos pasarle la sesión a cada operación
pedidos.insert_one({"producto": "ps5", "cantidad": 100}, session=miSesion)
inventario.update_one({"producto": "ps5", "cantidad": {"$gte": 100}},
{"$inc": {"cantidad": -100}}, session=miSesion)
# Paso 2: Iniciar una sesión de cliente.
with cliente.start_session() as session:
# Paso 3: Empleamos with_transaction para iniciar la transacción, ejecutar el callback y
realizar el commit (o abortar en caso de error).
session.with_transaction(
callback,
read_concern=ReadConcern("local"),
write_concern=miWCMajority,
read_preference=ReadPreference.PRIMARY,
)
```

### Pàgina 22

PyMODM

PyMODM és una llibreria ODM que abstreu l'accés a MongoDB mitjançant un mapatge objecte-document. De forma similar als frameworks ORM en els entorns relacionals, com són Hibernate (Java), Doctrine/Eloquent (PHP) o l'ORM de Django, abstreu i simplifica l'accés a la base de dades.

Un exemple de definició d' un objecte i la seva persistència seria:

```text
class User(MongoModel):
```

```text
# Utiliza el 'email'como campo '_id'
```

```text
email = fields.EmailField(primary_key=True)
```

```text
nombre = fields.CharField()
```

```text
apellido = fields.CharField()
```

usuario = User('fbarragan@sapalomera.cat', 'Francesc', 'Barragan').save()

Hem decidit no aprofundir en el seu coneixement ja que l'equip de MongoDB ha pausat el seu manteniment des de fa ja dos anys.

### Pàgina 23

**Referències**

- 
Tutorial oficial de PyMongo

- 
Introducció a les transaccions ACID multidocument en Python

- 
Com utilitzar les transaccions a MongoDB

- 
Aquest document està basat en el repositori d'Aitor Medrano

---

## Comprovació final

- [ ] Puc explicar els conceptes sense llegir els apunts.
- [ ] Puc reproduir els exemples en un entorn de proves.
- [ ] Sé justificar les decisions de modelatge i els compromisos de rendiment.

> Les captures i figures originals no s’han incrustat. Alguns fragments de codi i taules extrets del PDF poden necessitar ajustar el format abans d’executar-los. Les comandes no s’han executat i les versions o serveis externs no s’han verificat en línia.
