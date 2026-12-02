# Activitat 7: MongoDB i Python II

**Mòdul:** M5074 – Sistemes de BigData · **Curs:** 2026/2027  

> Guia ampliada i transcripció del contingut textual de la pràctica. Les captures originals no s’incrusten; els resultats llegibles es recullen a la guia. Les ampliacions són explicatives i no representen una nova execució.


## Guia de la pràctica

L'activitat integra una API HTTP, Python, PyMongo i MongoDB Atlas. La base de dades `SUPERMERCATS` té dues col·leccions: `categories` i `productes`. La categoria de prova és la 112, Aceite, vinagre y sal. El PDF documenta 36 productes importats i cap producte marcat com a novetat en aquell moment.

### Preparació complementària

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install requests pymongo python-dotenv
```

Fitxer `.env` (substitueix els marcadors per la teva pròpia configuració):

```dotenv
MONGO_URI=mongodb+srv://USUARI:CONTRASENYA@HOST/
```

Fitxer `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
```

```mermaid
flowchart LR
 A[API Mercadona] -->|HTTP GET| B[requests]
 B -->|JSON| C[Python]
 C -->|upsert PyMongo| D[MongoDB Atlas]
 D --> E[Menu de consultes]
```

`raise_for_status()` detecta errors HTTP; `timeout=30` limita l'espera de la petició; `response.json()` deserialitza el JSON. `update_one(...,upsert=True)` actualitza un document existent o n'insereix un de nou. En un escenari amb diversos supermercats, és preferible una clau composta per supermercat i identificador amb índex únic. La consulta de preus converteix text a `double` abans d'ordenar: ordenar text donaria un ordre lexicogràfic incorrecte. `onError` i `onNull` eviten que valors no convertibles interrompin el pipeline. Els endpoints són els del PDF i no s'han comprovat en directe.


## Programa final complet (transcripció del PDF, pàgines 9–18)

```python
guardar_categoria()
guardar_productes()
import os
import requests
from pymongo import MongoClient
from dotenv import load_dotenv
# Connexió a MongoDB Atlas
load_dotenv()
client = MongoClient(os.environ["MONGO_URI"])
db = client["SUPERMERCATS"]
# Col·leccions
categories = db["categories"]
productes = db["productes"]
# Recuperar dades de l'API
def get_data_from_api(categoria_id):
    url = f"https://tienda.mercadona.es/api/categories/{categoria_id}/"
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error recuperant dades: {e}")
        return None
# Importar categories i productes
def importar_dades():
    categoria_id = input("ID de la categoria: ")
    categoria = get_data_from_api(categoria_id)
    if categoria is not None:
        categories.update_one(
            {"id": categoria["id"]},
            {"$set": categoria},
            upsert=True
        )
        print(f"Categoria guardada: {categoria['name']}")
        total = 0
        for subcategoria in categoria["categories"]:
            for producte in subcategoria.get("products", []):
                producte["supermercat"] = "Mercadona"
                producte["categoria_id"] = categoria["id"]
                producte["categoria_nom"] = categoria["name"]
                producte["subcategoria"] = subcategoria["name"]
                productes.update_one(
                    {"id": producte["id"]},
                    {"$set": producte},
                    upsert=True
                )
                total += 1
        print(f"Productes processats: {total}")
# Llistar categories
def llistar_categories():
    print("\n--- CATEGORIES ---")
    for categoria in categories.find():
        print(f"{categoria['id']} - {categoria['name']}")
    print(f"\nTotal: {categories.count_documents({})}")
# Llistar productes
def llistar_productes():
    print("\n--- PRODUCTES ---")
    for producte in productes.find():
        nom = producte["display_name"]
        preu = producte["price_instructions"]["unit_price"]
        print(f"{nom} - {preu} €")
    print(f"\nTotal: {productes.count_documents({})}")
# Llistar productes nous
def llistar_productes_nous():
    print("\n--- PRODUCTES NOUS ---")
    filtre = {"is_new_arrival": True}
    total = productes.count_documents(filtre)
    if total == 0:
        print("No hi ha productes nous.")
    else:
        for producte in productes.find(filtre):
            nom = producte["display_name"]
            preu = producte["price_instructions"]["unit_price"]
            print(f"{nom} - {preu} €")
    print(f"\nTotal: {total}")
# Llistar els 10 productes més cars
def llistar_productes_cars():
    print("\n--- TOP 10 PRODUCTES MÉS CARS ---")
    categoria_id = input("ID de la categoria: ")
    if categoria_id.isdigit():
        pipeline = [
            {
                "$match": {
                    "categoria_id": int(categoria_id)
                }
            },
            {
                "$addFields": {
                    "preu_numeric": {
                        "$convert": {
                            "input": "$price_instructions.unit_price",
                            "to": "double",
                            "onError": None,
                            "onNull": None
                        }
                    }
                }
            },
            {
                "$match": {
                    "preu_numeric": {"$ne": None}
                }
            },
            {
                "$sort": {
                    "preu_numeric": -1
                }
            },
            {
                "$limit": 10
            }
        ]
        resultat = list(productes.aggregate(pipeline))
        if not resultat:
            print("No s'han trobat productes.")
        else:
            for i, producte in enumerate(resultat, 1):
                nom = producte["display_name"]
                preu = producte["preu_numeric"]
                print(f"{i}. {nom} - {preu:.2f} €")
    else:
        print("Identificador de categoria incorrecte.")
# Menú principal
def menu():
    opcio = ""
    while opcio != "0":
        print("\n================================")
        print("    SUPERMERCATS - MERCADONA")
        print("================================")
        print("1. Importar dades de Mercadona")
        print("2. Llistar categories")
        print("3. Llistar productes")
        print("4. Llistar productes nous")
        print("5. Llistar els 10 productes més cars")
        print("0. Sortir")
        print("================================")
        opcio = input("Selecciona una opció: ")
        if opcio == "1":
            importar_dades()
        elif opcio == "2":
            llistar_categories()
        elif opcio == "3":
            llistar_productes()
        elif opcio == "4":
            llistar_productes_nous()
        elif opcio == "5":
            llistar_productes_cars()
        elif opcio == "0":
            print("Programa finalitzat.")
        else:
            print("Opció incorrecta.")
# Programa principal
menu()
client.close()
```


## Desenvolupament original per pàgines

Es conserva l’ordre dels exercicis i les explicacions de la font. Les comandes llargues poden aparèixer repartides entre pàgines; no s’han inventat sortides de les captures.


### Pàgina 3 del PDF


Activitat 7: MongoDB i Python II
Nom i cognoms: Sergi Gallart Fanlo
Mercadona posa a disposició de tothom una API on es poden consultar tots els seus
productes juntament amb les categories i botigues on es pot trobar.
Per exemple es disposa dels següents endpoints :
- Recuperar un llistat de categories: https://tienda.mercadona.es/
api/categories/
- Recuperar una categoria en concret: https://tienda.mercadona.es/
api/categories/112/
- Un producte en concret: https://tienda.mercadona.es/api/
products/34180/
Per consultar un API pots fer servir el següent codi:


```python
def get_data_from_api():
    url = "https://tienda.mercadona.es/api/categories/
112/"
    headers = {"Content-Type": "application/json"}
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            return response
    except Exception as e:
        print(f"Error recuperant dades de l'api: {e}")
    return None
print(get_data_from_api().text)
Tasques:
```


### Pàgina 4 del PDF


1. Crea una BD a MongoDB Atlas que es digui SUPERMERCATS. Afegeix
una col.lecció que es digui productes i una altra que es digui
categories.
He creat una base de dades anomenada SUPERMERCATS a MongoDB Atlas, dins
del clúster Cluster0. A continuació, he creat les dues col·leccions necessàries,
categories i productes, on s'emmagatzemaran les dades obtingudes de l'API de
Mercadona.
2. Recupera una categoria i guarda-la dintre de la col·lecció Categories.
Codi:


```python
import os
import requests
from pymongo import MongoClient
from dotenv import load_dotenv
```


### Pàgina 5 del PDF


```python
# Connexió a MongoDB Atlas
load_dotenv()
client = MongoClient(os.environ["MONGO_URI"])
db = client["SUPERMERCATS"]
# Col·leccions
categories = db["categories"]
productes = db["productes"]
# Recuperar dades de l'API de Mercadona
def get_data_from_api():
    url = "https://tienda.mercadona.es/api/categories/112/"
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error recuperant dades: {e}")
        return None
# Guardar la categoria a MongoDB
def guardar_categoria():
    categoria = get_data_from_api()
    if categoria is not None:
        categories.update_one(
            {"id": categoria["id"]},
            {"$set": categoria},
            upsert=True
        )
```


### Pàgina 6 del PDF


```python
        print("Categoria guardada correctament!")
        print(f"ID: {categoria['id']}")
        print(f"Nom: {categoria['name']}")
guardar_categoria()
```


Mitjançant la llibreria requests de Python, he realitzat una petició
GET a l'API de Mercadona per recuperar la categoria amb
identificador 112. Posteriorment, he convertit la resposta a
format JSON i he emmagatzemat les dades a la col·lecció
categories de MongoDB Atlas, utilitzant PyMongo.
3. Recupera tots els productes d’una categoria i introdueix-los dintre de la
teva col·lecció de productes. Has de tenir un camp per indicar que son
de Mercadona.
Codi:


```python
import os
import requests
```


### Pàgina 7 del PDF


```python
from pymongo import MongoClient
from dotenv import load_dotenv
# Connexió a MongoDB Atlas
load_dotenv()
client = MongoClient(os.environ["MONGO_URI"])
db = client["SUPERMERCATS"]
# Col·leccions
categories = db["categories"]
productes = db["productes"]
# Recuperar dades de l'API de Mercadona
def get_data_from_api():
    url = "https://tienda.mercadona.es/api/categories/112/"
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error recuperant dades: {e}")
        return None
# Exercici 2: Guardar la categoria
def guardar_categoria():
    categoria = get_data_from_api()
    if categoria is not None:
        categories.update_one(
            {"id": categoria["id"]},
            {"$set": categoria},
            upsert=True
```


### Pàgina 8 del PDF


```python
        )
        print("Categoria guardada correctament!")
        print(f"ID: {categoria['id']}")
        print(f"Nom: {categoria['name']}")
# Exercici 3: Recuperar i guardar els productes
def guardar_productes():
    categoria = get_data_from_api()
    if categoria is None:
        return
    total = 0
    for subcategoria in categoria["categories"]:
        for producte in subcategoria.get("products", []):
            producte["supermercat"] = "Mercadona"
            producte["categoria_id"] = categoria["id"]
            producte["categoria_nom"] = categoria["name"]
            producte["subcategoria"] = subcategoria["name"]
            productes.update_one(
                {"id": producte["id"]},
                {"$set": producte},
                upsert=True
            )
            total += 1
    print(f"Productes processats: {total}")
```


### Pàgina 9 del PDF


```python
guardar_categoria()
guardar_productes()
```


He recuperat els 36 productes de la categoria 112 (Aceite, vinagre y
sal) mitjançant l'API de Mercadona i els he emmagatzemat a la
col·lecció productes de MongoDB Atlas. També he afegit el camp
supermercat amb el valor Mercadona per identificar-ne la procedència.
4.  Dintre del teu programa en Python hauràs de tenir:
- Opció per anar a buscar les dades
- Opció per llistar productes i categories
- Opció per llistar totes els productes que son nous
- Opció per llistar els deu productes més cars d’una
categoria.

Codi:


```python
import os
```


### Pàgina 19 del PDF


Opció 1. Importar dades de Mercadona
Aquesta opció permet introduir l'identificador d'una categoria i recuperar les
dades de l'API de Mercadona. S'emmagatzemen la categoria i els seus productes
a MongoDB Atlas mitjançant l'operació update_one amb upsert=True, evitant
duplicar els documents existents.
Opció 2. Llistar categories
Mitjançant el mètode find(), es recuperen totes les categories emmagatzemades
a la base de dades, mostrant el seu identificador, nom i nombre total de
categories.


### Pàgina 20 del PDF


Opció 3. Llistar productes
Aquesta opció mostra el nom i el preu de tots els productes emmagatzemats a la
col·lecció productes. En aquest cas, s'han recuperat un total de 36 productes.


### Pàgina 21 del PDF


Opció 4. Llistar productes nous
S'ha aplicat un filtre sobre el camp is_new_arrival amb el valor True per
recuperar únicament els productes marcats com a novetat. En el moment de
realitzar la consulta, no hi havia cap producte nou dins de les dades importades.


### Pàgina 22 del PDF


Opció 5. Llistar els deu productes més cars
Mitjançant una pipeline d'agregació de MongoDB, es filtren els productes
segons la categoria seleccionada, es converteix el preu a un valor numèric,
s'ordenen de major a menor preu i es limita el resultat als deu productes més
cars.

