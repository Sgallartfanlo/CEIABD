# 🐧 Penguins API — FastAPI CRUD

## 📖 Descripció

Projecte desenvolupat en Python que implementa una API RESTful mitjançant FastAPI per gestionar un conjunt de dades de pingüins.

L'aplicació permet realitzar operacions CRUD, cercar registres, aplicar filtres i paginar els resultats. També incorpora un client Python independent que consumeix l'API, analitza les dades amb Pandas i genera visualitzacions amb Matplotlib.

## 🎯 Objectius

- Desenvolupar una API RESTful amb FastAPI.
- Implementar les operacions CRUD.
- Validar dades mitjançant Pydantic.
- Gestionar errors HTTP.
- Implementar cerca, filtres i paginació.
- Consumir una API mitjançant Requests.
- Netejar i analitzar dades amb Pandas.
- Generar visualitzacions amb Matplotlib.
- Automatitzar les proves del sistema CRUD.

## 🛠️ Tecnologies utilitzades

| Tecnologia | Funcionalitat |
|---|---|
| Python | Llenguatge de programació |
| FastAPI | Desenvolupament de l'API REST |
| Uvicorn | Servidor ASGI |
| Pydantic | Validació de dades |
| Requests | Peticions HTTP |
| Pandas | Tractament i anàlisi de dades |
| Matplotlib | Visualització de dades |
| Swagger UI | Documentació interactiva de l'API |
| Git i GitHub | Control de versions |

## 📊 Dataset

El projecte utilitza el dataset Palmer Penguins.

El dataset original conté 344 observacions reals de pingüins. Per experimentar amb un volum superior de dades, s'ha ampliat fins a 10.000 registres.

- Registres originals: 344.
- Registres sintètics: 9.656.
- Registres totals: 10.000.
- Columnes originals: 7.
- Identificador únic generat pel servidor.

Les dades sintètiques s'han generat a partir de les característiques dels registres originals. No representen observacions biològiques reals i s'utilitzen amb finalitats educatives.

Font original: https://github.com/mwaskom/seaborn-data/blob/master/penguins.csv

### Atributs

| Atribut | Descripció |
|---|---|
| id | Identificador únic |
| species | Espècie |
| island | Illa |
| bill_length_mm | Longitud del bec |
| bill_depth_mm | Profunditat del bec |
| flipper_length_mm | Longitud de l'aleta |
| body_mass_g | Pes corporal |
| sex | Sexe |

## 📁 Estructura del projecte

    fastapi-crud/
    ├── data/
    │   └── penguins.csv
    ├── output/
    │   └── penguins_dashboard.png
    ├── main.py
    ├── models.py
    ├── client.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## ⚙️ Instal·lació

Crear un entorn virtual:

    python -m venv .venv

Activar l'entorn virtual a Windows:

    .\.venv\Scripts\Activate.ps1

Instal·lar les dependències:

    pip install -r requirements.txt

## 🚀 Executar el servidor

    python -m uvicorn main:app --reload

Servidor:

http://127.0.0.1:8000/

Documentació Swagger:

http://127.0.0.1:8000/docs

Documentació ReDoc:

http://127.0.0.1:8000/redoc

## 🔗 Endpoints de l'API

| Mètode | Endpoint | Funcionalitat |
|---|---|---|
| GET | / | Informació general |
| GET | /elements | Consulta amb filtres i paginació |
| GET | /elements/{id} | Consulta per identificador |
| POST | /elements | Creació d'un registre |
| PUT | /elements/{id} | Modificació d'un registre |
| DELETE | /elements/{id} | Eliminació d'un registre |

### Filtres disponibles

| Paràmetre | Funcionalitat |
|---|---|
| skip | Registres que se salten |
| limit | Nombre màxim de registres retornats |
| search | Cerca general |
| species | Filtre per espècie |
| island | Filtre per illa |
| sex | Filtre per sexe |
| min_mass | Pes corporal mínim |
| max_mass | Pes corporal màxim |

### Exemples de consultes

    GET /elements?skip=100&limit=100

    GET /elements?species=Gentoo

    GET /elements?min_mass=5000

    GET /elements?species=Adelie&sex=Female

    GET /elements/1

### Codis HTTP

| Codi | Significat |
|---|---|
| 200 | OK |
| 201 | Created |
| 404 | Not Found |
| 422 | Unprocessable Entity |

## 🖥️ Client Python

Amb el servidor en execució, obrir un segon terminal i executar:

    python client.py

El client realitza automàticament les accions següents:

1. Connexió amb l'API.
2. Descàrrega paginada dels registres.
3. Conversió de les dades JSON a un DataFrame.
4. Detecció i eliminació de valors nuls.
5. Agrupació estadística per espècie.
6. Càlcul de mitjanes.
7. Execució de proves CRUD.
8. Generació del dashboard.
9. Exportació dels gràfics a PNG.

## 📈 Dashboard

El dashboard està format per quatre gràfics:

- Nombre de pingüins per espècie.
- Pes mitjà per espècie.
- Histograma del pes corporal.
- Relació entre la longitud de l'aleta i el pes corporal.

El dashboard es desa automàticament a:

    output/penguins_dashboard.png

![Dashboard Penguins API](output/penguins_dashboard.png)

## 🧪 Proves automatitzades

El client comprova les operacions CRUD mitjançant la seqüència següent:

| Operació | Resultat esperat |
|---|---|
| POST | HTTP 201 |
| GET | HTTP 200 |
| PUT | HTTP 200 |
| DELETE | HTTP 200 |
| GET del registre eliminat | HTTP 404 |

El registre de prova s'elimina al final del procés.

## ⚠️ Consideracions

Les dades es carreguen en memòria a partir del fitxer CSV.

Les operacions POST, PUT i DELETE modifiquen les dades en memòria, però no el fitxer original. En reiniciar el servidor es recupera el dataset inicial.

El dataset ampliat conté dades sintètiques amb finalitats educatives i no s'ha d'utilitzar per extreure conclusions científiques sobre poblacions reals de pingüins.

## 📝 Conclusions

Aquest projecte integra el desenvolupament d'API RESTful, la validació de dades, la comunicació client-servidor, la paginació automàtica i l'anàlisi visual de dades.

L'ampliació del dataset fins a 10.000 registres permet experimentar amb un volum superior de dades i demostrar la utilitat de la paginació en serveis web.

## 👨‍💻 Autor

Sergi Gallart Fanlo

Curs d'Especialització en Intel·ligència Artificial i Big Data

Institut Sa Palomera — Blanes