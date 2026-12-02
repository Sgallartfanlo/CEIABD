# M5075 – Big Data aplicat | Activitat 1c: Primers passos Apache Spark

**Autor:** Sergi Gallart Fanlo · **Professor:** Joan Pou · **Curs:** 2026/2027

## 1. Processament de Tirant lo Blanc amb DataFrames

Reproduir les mateixes operacions sobre el fitxer de text Tirant lo Blanc en un entorn Docker i a Databricks, amb comprovació dels resultats i monitoratge de l'execució.

## Entorn Docker

### Pas 1. Creació de l'entorn Docker

Des de PowerShell:

```powershell
mkdir practica-spark
cd practica-spark
docker run -d --name pyspark -p 8888:8888 -p 4040:4040 -p 4041:4041 -v "${PWD}:/home/jovyan/work" jupyter/pyspark-notebook
docker ps
```

La imatge incorpora Apache Spark, PySpark i Jupyter Notebook. El volum permet compartir els fitxers entre l'equip i el contenidor.

| Port | Funció |
|---|---|
| 8888 | Jupyter Notebook |
| 4040 | Spark UI |
| 4041 | Port alternatiu de Spark UI |

### Pas 2. Accés a Jupyter Notebook

```powershell
docker logs pyspark
```

Obtenim l'URL i el token dels logs. Accedim a `http://localhost:8888` amb el token i creem un notebook Python dins del directori compartit `work`. No es reprodueix el token original.

### Pas 3. Inicialització de SparkSession

```python
from pyspark.sql import SparkSession

spark = (SparkSession.builder
         .appName("TirantLoBlanc")
         .master("local[*]")
         .getOrCreate())
spark
```

SparkSession és el punt d'entrada per crear DataFrames i executar operacions. `local[*]` utilitza els nuclis disponibles a l'entorn local.

### Pas 4. Descàrrega i càrrega del fitxer Tirant lo Blanc

Descarreguem el [fitxer original de la pràctica](https://drive.google.com/file/d/1oYgS8Zl-Vd5T0PlPBdOLtNRjr8b30vOZ/view?usp=sharing) i el col·loquem al directori compartit amb Docker. En els exemples següents utilitzem el nom `tirant.txt`; cal adaptar-lo al nom real del fitxer descarregat.

```python
tirantTxt = spark.read.text("/home/jovyan/work/tirant.txt")
tirantTxt.show(10, truncate=False)
```

Cada línia del text correspon a una fila de la columna `value`, de tipus string. `truncate=False` evita truncar el contingut visualitzat.

### Pas 5. Recompte del nombre total de línies

```python
totalLinies = tirantTxt.count()
print("Nombre total de línies:", totalLinies)
```

Resultat documentat: **30.314 línies**. `count()` és una acció que desencadena l'execució i retorna el nombre de files.

### Pas 6. Obtenció de la primera línia del DataFrame

```python
tirantTxt.first()
```

```text
Row(value='\x0cSINOPSI')
```

El caràcter `\x0c` representa un salt de pàgina del fitxer original.

### Pas 7. Filtratge de les línies que contenen «Tirant»

```python
liniesAmbTirant = tirantTxt.filter(
    tirantTxt.value.contains("Tirant")
)
liniesAmbTirant.show(10, truncate=False)
liniesAmbTirant.count()
```

Resultat: **2.541 línies**. `filter()` crea un DataFrame amb les files que compleixen la condició; `contains()` comprova si el text conté la cadena indicada. Es compten línies, no el nombre total d'aparicions de la paraula.

### Pas 8. Encadenament de transformacions i accions

```python
tirantTxt.filter(
    tirantTxt.value.contains("Tirant")
).count()
```

Resultat: `2541`. S'obté el mateix resultat sense definir una variable intermèdia.

### Pas 9. Monitoratge amb Spark UI

```python
spark.sparkContext.uiWebUrl
```

Des de l'equip amfitrió, accedim a `http://localhost:4040` (o al port alternatiu si correspon). La sessió ha d'estar activa.

#### 9.1. Jobs (Treballs)

Mostra els treballs generats per les accions executades sobre els DataFrames, el seu estat i les etapes associades.

#### 9.2. Stages (Etapes)

Mostra les etapes en què Spark divideix els treballs, el temps d'execució i les tasques completades.

#### 9.3. Executors (Executors)

Permet monitorar memòria, CPU i tasques executades. En mode local el processament es realitza a la mateixa màquina.

## Entorn Databricks

### Pas 10. Accés a Databricks

Accedim a Databricks Free Edition. Dins del Workspace creem un notebook Python per reproduir les operacions fetes a Docker. La infraestructura és gestionada al núvol.

### Pas 11. Inicialització de SparkSession

```python
from pyspark.sql import SparkSession
spark = SparkSession.builder.getOrCreate()
print("Versió de Spark:", spark.version)
```

Databricks proporciona una sessió gestionada; no cal configurar `local[*]` com a Docker.

### Pas 12. Creació d'un volum i pujada del fitxer

Des de Catalog (Unity Catalog), seleccionem un catàleg i un esquema, creem un volum gestionat i hi pugem el mateix fitxer Tirant lo Blanc. Comprovem que està disponible.

```python
# Substitueix els noms pels del teu Workspace.
ruta_volum = "/Volumes/<cataleg>/<esquema>/<volum>"
display(dbutils.fs.ls(ruta_volum))
```

La ruta és una plantilla adaptable, no una ruta verificada del Workspace original.

### Pas 13. Càrrega del fitxer en un DataFrame

```python
tirantTxt = spark.read.text(f"{ruta_volum}/tirant.txt")
tirantTxt.show(10, truncate=False)
tirantTxt.printSchema()
```

Esquema documentat:

```text
root
 |-- value: string (nullable = true)
```

### Pas 14. Recompte del nombre total de línies

```python
totalLinies = tirantTxt.count()
print("Nombre total de línies:", totalLinies)
```

Resultat: `30314`, igual que a Docker.

### Pas 15. Obtenció de la primera línia

```python
tirantTxt.first()
```

Resultat: `Row(value='\x0cSINOPSI')`.

### Pas 16. Filtratge de les línies que contenen «Tirant»

```python
liniesAmbTirant = tirantTxt.filter(
    tirantTxt.value.contains("Tirant")
)
liniesAmbTirant.show(10, truncate=False)
liniesAmbTirant.count()
```

Resultat: `2541`.

### Pas 17. Encadenament de transformacions i accions

```python
tirantTxt.filter(
    tirantTxt.value.contains("Tirant")
).count()
```

El resultat coincideix amb l'anterior i amb Docker: 2.541 línies.

### Pas 18. Monitoratge de l'execució a Databricks

#### 18.1. Accés al monitoratge

Des de les estadístiques d'execució de la cel·la (opció de rendiment), consultem les mètriques i el perfil de consulta.

| Mètrica | Resultat de la pràctica |
|---|---:|
| Temps d'execució | 706 ms |
| Files processades | 30.314 |
| Dades llegides | 1,85 MB |
| Fitxers llegits | 1 |

Aquestes mètriques corresponen a l'execució documentada; el temps pot variar en altres execucions.

### Comparació de resultats

| Operació | Docker | Databricks |
|---|---:|---:|
| count() | 30.314 | 30.314 |
| first() | SINOPSI amb salt de pàgina | SINOPSI amb salt de pàgina |
| filter().count() | 2.541 | 2.541 |
| Operacions encadenades | 2.541 | 2.541 |

## 2. Ecosistema Databricks, Data Lakehouse i Delta Lake

L'enunciat demana una presentació de màxim sis diapositives. Els sis apartats següents recullen el contingut de la presentació en Markdown.

### 2.1. Introducció a Databricks

Databricks és una plataforma d'anàlisi de dades al núvol basada en Apache Spark. Fundada el 2013 pels creadors de Spark, permet treballar amb Big Data, intel·ligència artificial i Machine Learning des d'un mateix entorn sense gestionar manualment la infraestructura.

### 2.2. Components de Databricks

| Component | Funció |
|---|---|
| Apache Spark | Motor de processament distribuït de dades |
| Workspace | Espai de treball col·laboratiu |
| Notebooks | Desenvolupament i execució de codi |
| Compute | Recursos computacionals |
| Unity Catalog | Organització, seguretat i permisos de les dades |
| Delta Lake | Emmagatzematge de dades fiable |
| Databricks SQL | Consulta i anàlisi de dades amb SQL |
| MLflow | Gestió de models de Machine Learning |
| Workflows | Automatització i programació de processos |

### 2.3. Arquitectura Data Lakehouse

El Data Lakehouse combina la flexibilitat i capacitat d'emmagatzematge d'un Data Lake amb la fiabilitat i capacitats analítiques d'un Data Warehouse. Permet emmagatzemar, processar i analitzar grans volums de dades dins d'una mateixa plataforma, reduint la duplicació i la complexitat de la infraestructura.

### 2.4. Tecnologia Delta Lake

Delta Lake és una tecnologia de codi obert desenvolupada originalment per Databricks que aporta fiabilitat i consistència als Data Lakes.

| Característica | Funció |
|---|---|
| Transaccions ACID | Garanteixen la integritat de les dades |
| Time Travel | Permet consultar versions anteriors de les dades |
| Schema Enforcement | Valida l'estructura de les dades |
| Schema Evolution | Permet modificar l'estructura de manera controlada |
| Transaction Log | Registra les modificacions de les taules |
| Batch i Streaming | Processament per lots i en temps real |

### 2.5. Interacció entre els components

Apache Spark llegeix, processa i transforma les dades de diferents fonts. Delta Lake permet emmagatzemar-les de manera fiable. Unity Catalog gestiona els permisos i la seguretat. Els usuaris consulten les dades amb Notebooks, Databricks SQL o eines de Machine Learning. Workflows automatitza el procés.

```mermaid
flowchart TD
    A[Fonts de dades] --> B[Apache Spark / Compute]
    B --> C[Delta Lake / Data Lakehouse]
    D[Unity Catalog] --- C
    C --> E[Notebooks]
    C --> F[Databricks SQL]
    C --> G[Machine Learning / MLflow]
    H[Workflows] -. Automatització .-> B
```

### 2.6. Conclusions

Databricks integra diferents tecnologies de Big Data i intel·ligència artificial en una única plataforma. La combinació d'Apache Spark, Delta Lake i Data Lakehouse permet gestionar grans volums de dades de manera eficient, escalable i segura. La pràctica demostra que les operacions executades a Databricks proporcionen els mateixos resultats que en un entorn Docker.

## Resum de mètodes PySpark

| Mètode | Funció |
|---|---|
| SparkSession.builder.getOrCreate() | Obtenir o crear la sessió |
| spark.read.text() | Llegir un fitxer de text com DataFrame |
| show() | Mostrar files |
| printSchema() | Mostrar l'esquema |
| count() | Comptar files |
| first() | Obtenir la primera fila |
| filter() | Filtrar files segons una condició |
| contains() | Construir una condició de coincidència de text |

> Conversió del PDF a Markdown: s'han conservat tots els passos i apartats. Les comandes de les captures s'han transcrit o reconstruït; el nom del fitxer, el nom de l'aplicació i la ruta del volum són exemples adaptables. Les captures originals no s'incrusten. El diagrama Mermaid és una síntesi del text original. No s'ha tornat a executar la pràctica.
