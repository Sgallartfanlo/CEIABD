
import requests
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# Configuració de l'API
BASE_URL = "http://127.0.0.1:8000"
LIMIT = 100


# Funció per descarregar totes les dades
def download_elements():

    elements = []
    skip = 0
    has_more = True

    while has_more:

        # Paràmetres de paginació
        params = {
            "skip": skip,
            "limit": LIMIT
        }

        # Petició GET al servidor
        response = requests.get(
            f"{BASE_URL}/elements",
            params=params,
            timeout=10
        )

        # Comprovar errors HTTP
        response.raise_for_status()

        # Convertir la resposta JSON
        data = response.json()

        # Comprovar si queden registres
        if data:

            # Afegir els registres descarregats
            elements.extend(data)

            print(
                f"Skip: {skip} | "
                f"Descarregats: {len(data)} | "
                f"Total: {len(elements)}"
            )

            # Avançar a la següent pàgina
            skip += len(data)

        else:

            # Finalitzar el bucle
            has_more = False

    return elements


# Funció per analitzar les dades
def analyze_elements(elements):

    # Convertir la llista de diccionaris en un DataFrame
    df = pd.DataFrame(elements)

    print("\n--- DATASET ORIGINAL ---")
    print(df.head())

    # Mostrar les dimensions del DataFrame
    print("\nDimensions del dataset:")
    print(df.shape)

    # Mostrar els valors nuls
    print("\nValors nuls per columna:")
    print(df.isnull().sum())

    # Eliminar els registres amb valors nuls
    df_clean = df.dropna().copy()

    print("\n--- NETEJA DE DADES ---")
    print(f"Registres originals: {len(df)}")
    print(f"Registres eliminats: {len(df) - len(df_clean)}")
    print(f"Registres finals: {len(df_clean)}")

    # Nombre de pingüins per espècie
    print("\n--- PINGÜINS PER ESPÈCIE ---")
    print(df_clean["species"].value_counts())

    # Pes mitjà per espècie
    print("\n--- PES MITJÀ PER ESPÈCIE ---")
    print(
        df_clean.groupby("species")["body_mass_g"]
        .mean()
        .round(2)
    )

    # Agrupació estadística per espècie
    statistics = df_clean.groupby("species").agg(
        total_penguins=("id", "count"),
        average_mass=("body_mass_g", "mean"),
        average_bill=("bill_length_mm", "mean"),
        average_flipper=("flipper_length_mm", "mean")
    ).round(2)

    print("\n--- ESTADÍSTIQUES PER ESPÈCIE ---")
    print(statistics)

    return df_clean


# Funció per generar el dashboard
def generate_dashboard(df):

    # Configurar l'estil dels gràfics
    plt.style.use("ggplot")

    # Colors de cada espècie
    colors = {
        "Adelie": "#3498db",
        "Chinstrap": "#e67e22",
        "Gentoo": "#2ecc71"
    }

    # Crear una figura amb quatre gràfics
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    fig.suptitle(
        "Penguins API - Anàlisi de dades",
        fontsize=20,
        fontweight="bold"
    )

    # GRÀFIC 1: Nombre de pingüins per espècie
    species_count = df.groupby("species").size()

    axes[0, 0].bar(
        species_count.index,
        species_count.values,
        color=[colors[s] for s in species_count.index]
    )

    axes[0, 0].set_title("Nombre de pingüins per espècie")
    axes[0, 0].set_xlabel("Espècie")
    axes[0, 0].set_ylabel("Nombre de pingüins")

    # GRÀFIC 2: Pes mitjà per espècie
    average_mass = df.groupby("species")["body_mass_g"].mean()

    axes[0, 1].bar(
        average_mass.index,
        average_mass.values,
        color=[colors[s] for s in average_mass.index]
    )

    axes[0, 1].set_title("Pes mitjà per espècie")
    axes[0, 1].set_xlabel("Espècie")
    axes[0, 1].set_ylabel("Pes mitjà (g)")

    # GRÀFIC 3: Histograma del pes corporal
    axes[1, 0].hist(
        df["body_mass_g"],
        bins=20,
        color="#9b59b6",
        edgecolor="black"
    )

    axes[1, 0].set_title("Distribució del pes corporal")
    axes[1, 0].set_xlabel("Pes corporal (g)")
    axes[1, 0].set_ylabel("Freqüència")

    # GRÀFIC 4: Relació entre longitud de l'aleta i pes
    for species, group in df.groupby("species"):

        axes[1, 1].scatter(
            group["flipper_length_mm"],
            group["body_mass_g"],
            label=species,
            color=colors[species],
            alpha=0.7
        )

    axes[1, 1].set_title("Relació entre longitud de l'aleta i pes")
    axes[1, 1].set_xlabel("Longitud de l'aleta (mm)")
    axes[1, 1].set_ylabel("Pes corporal (g)")
    axes[1, 1].legend(title="Espècie")

    # Ajustar la distribució dels gràfics
    plt.tight_layout(
        rect=[0, 0, 1, 0.95],
        h_pad=3.0
    )

    # Preparar la carpeta de sortida
    output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Exportar el dashboard a PNG
    output_path = output_dir / "penguins_dashboard.png"

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    print("\n--- VISUALITZACIÓ ---")
    print(f"Dashboard desat a: {output_path}")

    # Mostrar el dashboard
    plt.show()

    # Tancar la figura
    plt.close(fig)


# Funció per comprovar les operacions CRUD
def test_crud():

    print("\n--- PROVES CRUD ---")

    # Dades del pingüí de prova
    test_penguin = {
        "species": "Gentoo",
        "island": "Biscoe",
        "bill_length_mm": 48.5,
        "bill_depth_mm": 15.2,
        "flipper_length_mm": 215,
        "body_mass_g": 5200,
        "sex": "Male"
    }

    # PROVA 1: Crear un registre
    response = requests.post(
        f"{BASE_URL}/elements",
        json=test_penguin,
        timeout=10
    )

    response.raise_for_status()

    created_penguin = response.json()
    penguin_id = created_penguin["id"]

    print(f"POST: HTTP {response.status_code}")
    print(f"Pingüí creat amb ID: {penguin_id}")

    try:

        # PROVA 2: Consultar el registre creat
        response = requests.get(
            f"{BASE_URL}/elements/{penguin_id}",
            timeout=10
        )

        response.raise_for_status()

        print(f"GET: HTTP {response.status_code}")
        print("Registre trobat correctament")

        # PROVA 3: Modificar el registre
        test_penguin["body_mass_g"] = 5500

        response = requests.put(
            f"{BASE_URL}/elements/{penguin_id}",
            json=test_penguin,
            timeout=10
        )

        response.raise_for_status()

        print(f"PUT: HTTP {response.status_code}")
        print("Nou pes corporal:", response.json()["body_mass_g"])

    finally:

        # PROVA 4: Eliminar el registre de prova
        response = requests.delete(
            f"{BASE_URL}/elements/{penguin_id}",
            timeout=10
        )

        response.raise_for_status()

        print(f"DELETE: HTTP {response.status_code}")
        print("Registre eliminat correctament")

    # PROVA 5: Comprovar que ja no existeix
    response = requests.get(
        f"{BASE_URL}/elements/{penguin_id}",
        timeout=10
    )

    if response.status_code == 404:

        print("GET: HTTP 404 - Registre inexistent")
        print("\nProves CRUD finalitzades correctament.")

    else:

        raise RuntimeError(
            "El registre no s'ha eliminat correctament"
        )


# Funció principal
def main():

    print("Connectant amb Penguins API...")

    try:

        # Descarregar les dades
        elements = download_elements()

        print("\nDescàrrega finalitzada")
        print(f"Total de registres: {len(elements)}")

        # Comprovar que hi ha dades
        if not elements:

            print("No s'han rebut registres.")
            return

        # Analitzar les dades amb Pandas
        df_clean = analyze_elements(elements)

        # Executar les proves CRUD
        test_crud()

        # Comprovar que hi ha dades vàlides
        if df_clean.empty:

            print("No hi ha dades vàlides per generar gràfics.")
            return

        # Generar el dashboard
        generate_dashboard(df_clean)

    except requests.exceptions.RequestException as error:

        print(f"Error en la petició HTTP: {error}")

    except RuntimeError as error:

        print(f"Error en les proves CRUD: {error}")


# Executar el programa
if __name__ == "__main__":
    main()
