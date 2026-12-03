from fastapi import FastAPI, Query, HTTPException, status
from typing import Optional, List
import pandas as pd
from pathlib import Path
from models import Penguin, PenguinCreate

# Inicialització de l'aplicació FastAPI
app = FastAPI(
    title="Penguins API",
    description="API RESTful per gestionar dades de pingüins",
    version="1.0.0"
)

# Ruta del dataset
BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "data" / "penguins.csv"

# Carregar el dataset
df = pd.read_csv(DATASET_PATH)

# Normalitzar els valors de la columna sex
df["sex"] = df["sex"].str.strip().str.title()

# Afegir un identificador únic
df.insert(0, "id", range(1, len(df) + 1))

# Substituir els valors NaN per None
df = df.astype(object).where(pd.notna(df), None)

# Convertir el DataFrame en una llista de diccionaris
penguins = df.to_dict(orient="records")

# Mostrar informació al terminal
print(f"Dataset carregat: {len(penguins)} registres")


# Endpoint GET / - Informació general de l'API
@app.get("/", tags=["Informació general"])
def home():
    return {
        "message": "Benvingut a Penguins API",
        "total_records": len(penguins),
        "documentation": "/docs"
    }
# Endpoint GET /elements - Cerca, filtres i paginació
@app.get("/elements", response_model=List[Penguin], tags=["Pingüins"])
def get_elements(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    search: Optional[str] = None,
    species: Optional[str] = None,
    island: Optional[str] = None,
    sex: Optional[str] = None,
    min_mass: Optional[float] = Query(default=None, ge=0),
    max_mass: Optional[float] = Query(default=None, ge=0)
):

    # Copiar els registres originals
    results = penguins.copy()

    # Cerca general
    if search:
        results = [
            p for p in results
            if search.lower() in str(p).lower()
        ]

    # Filtrar per espècie
    if species:
        results = [
            p for p in results
            if p["species"].lower() == species.lower()
        ]

    # Filtrar per illa
    if island:
        results = [
            p for p in results
            if p["island"].lower() == island.lower()
        ]

    # Filtrar per sexe
    if sex:
        results = [
            p for p in results
            if p["sex"] is not None
            and p["sex"].lower() == sex.lower()
        ]

    # Filtrar per pes mínim
    if min_mass is not None:
        results = [
            p for p in results
            if p["body_mass_g"] is not None
            and p["body_mass_g"] >= min_mass
        ]

    # Filtrar per pes màxim
    if max_mass is not None:
        results = [
            p for p in results
            if p["body_mass_g"] is not None
            and p["body_mass_g"] <= max_mass
        ]

    # Aplicar paginació
    return results[skip:skip + limit]
# Endpoint GET /elements/{id} - Consultar un pingüí per ID
@app.get("/elements/{id}", response_model=Penguin, tags=["Pingüins"])
def get_element(id: int):

    # Buscar el pingüí pel seu identificador
    for penguin in penguins:
        if penguin["id"] == id:
            return penguin

    # Si el pingüí no existeix, retornar un error 404
    raise HTTPException(
        status_code=404,
        detail=f"No s'ha trobat cap pingüí amb ID {id}"
    )
# Endpoint POST /elements - Crear un nou pingüí
@app.post(
    "/elements",
    response_model=Penguin,
    status_code=status.HTTP_201_CREATED,
    tags=["Pingüins"]
)
def create_element(penguin: PenguinCreate):

    # Generar un identificador únic
    new_id = max(
        (p["id"] for p in penguins),
        default=0
    ) + 1

    # Convertir el model Pydantic en un diccionari
    new_penguin = penguin.model_dump()

    # Assignar el nou identificador
    new_penguin["id"] = new_id

    # Afegir el registre a la llista
    penguins.append(new_penguin)

    # Retornar el registre creat
    return new_penguin
# Endpoint PUT /elements/{id} - Modificar un pingüí
@app.put(
    "/elements/{id}",
    response_model=Penguin,
    status_code=status.HTTP_200_OK,
    tags=["Pingüins"]
)
def update_element(id: int, penguin: PenguinCreate):

    # Buscar el pingüí pel seu identificador
    for index, p in enumerate(penguins):

        if p["id"] == id:

            # Convertir les noves dades en un diccionari
            updated_penguin = penguin.model_dump()

            # Mantenir l'identificador original
            updated_penguin["id"] = id

            # Substituir el registre existent
            penguins[index] = updated_penguin

            # Retornar el registre modificat
            return updated_penguin

    # Si el pingüí no existeix, retornar un error 404
    raise HTTPException(
        status_code=404,
        detail=f"No s'ha trobat cap pingüí amb ID {id}"
    )
# Endpoint DELETE /elements/{id} - Eliminar un pingüí
@app.delete(
    "/elements/{id}",
    status_code=status.HTTP_200_OK,
    tags=["Pingüins"]
)
def delete_element(id: int):

    # Buscar el pingüí pel seu identificador
    for index, penguin in enumerate(penguins):

        if penguin["id"] == id:

            # Eliminar el registre
            deleted_penguin = penguins.pop(index)

            # Retornar la confirmació
            return {
                "message": "Pingüí eliminat correctament",
                "deleted_element": deleted_penguin
            }

    # Si el pingüí no existeix, retornar un error 404
    raise HTTPException(
        status_code=404,
        detail=f"No s'ha trobat cap pingüí amb ID {id}"
    )