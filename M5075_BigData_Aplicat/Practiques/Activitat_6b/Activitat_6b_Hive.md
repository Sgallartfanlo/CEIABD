# M5075 – Big Data aplicat | Activitat 6b: Hive I

**Autor:** Sergi Gallart Fanlo · **Professor:** Joan Pou · **Curs:** 2026/2027

## Objectiu

Treballar amb els fitxers de Pentaho a HDFS i Hive, crear taules externes i internes, utilitzar TEXTFILE, ORC i Parquet, executar operacions transaccionals i comprovar la persistència de les dades.

## 1. Carregar els fitxers CSV a HDFS

### 1.2. Descarregar els fitxers

```bash
mkdir -p ~/hive_pdi
cd ~/hive_pdi
wget https://aitor-medrano.github.io/iabd/de/resources/pdi_sales.csv
wget https://aitor-medrano.github.io/iabd/de/resources/pdi_product.csv
wget https://aitor-medrano.github.io/iabd/de/resources/pdi_manufacturer.csv
ls -lh
```

### 1.3. Crear els directoris a HDFS

```bash
hdfs dfs -mkdir -p /user/iabd/pdi/sales
hdfs dfs -mkdir -p /user/iabd/pdi/product
hdfs dfs -mkdir -p /user/iabd/pdi/manufacturer
```

### 1.4. Carregar els fitxers

```bash
hdfs dfs -put pdi_sales.csv /user/iabd/pdi/sales/
hdfs dfs -put pdi_product.csv /user/iabd/pdi/product/
hdfs dfs -put pdi_manufacturer.csv /user/iabd/pdi/manufacturer/
```

### 1.5. Comprovar els resultats

```bash
hdfs dfs -ls -R /user/iabd/pdi
```

`-mkdir -p` crea els directoris necessaris, `-put` copia fitxers locals a HDFS i `-ls -R` mostra recursivament el contingut.

## 2. Crear la base de dades hiveiabd

### 2.1. Accedir a Hive

```bash
hive
```

### 2.2–2.4. Crear, comprovar i seleccionar la base de dades

```sql
CREATE DATABASE IF NOT EXISTS hiveiabd;
SHOW DATABASES;
USE hiveiabd;
SELECT CURRENT_DATABASE();
```

El resultat de l'última consulta és `hiveiabd`. Les instruccions següents s'executen sobre aquesta base de dades.

## 3. Crear les taules externes en format TEXTFILE

### 3.1. Comprovar l'estructura dels CSV

```bash
head -n 3 pdi_sales.csv
head -n 3 pdi_product.csv
head -n 3 pdi_manufacturer.csv
```

| Fitxer | Capçalera | Separador |
|---|---|---|
| pdi_sales.csv | ProductID;Date;Zip;Units;Revenue;Country | `;` |
| pdi_product.csv | ProductID,Product,Category,Segment,ManufacturerID | `,` |
| pdi_manufacturer.csv | ManufacturerID;Manufacturer | `;` |

### 3.2. Taula externa sales

```sql
USE hiveiabd;
CREATE EXTERNAL TABLE sales (
    ProductID INT,
    `Date` STRING,
    Zip STRING,
    Units INT,
    Revenue DOUBLE,
    Country STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ';'
STORED AS TEXTFILE
LOCATION '/user/iabd/pdi/sales'
TBLPROPERTIES ('skip.header.line.count'='1');

SELECT * FROM sales LIMIT 5;
```

La data es tracta com STRING i el codi postal també, mentre que Units és enter i Revenue és decimal de doble precisió. La propietat `skip.header.line.count` evita llegir la capçalera com un registre.

### 3.3. Taula externa product

```sql
CREATE EXTERNAL TABLE product (
    ProductID INT,
    Product STRING,
    Category STRING,
    Segment STRING,
    ManufacturerID INT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
LOCATION '/user/iabd/pdi/product'
TBLPROPERTIES ('skip.header.line.count'='1');

SELECT * FROM product LIMIT 5;
```

Els primers registres corresponen als productes Abbas MA-01 a MA-05, de categoria Mix, segment All Season i fabricant 1.

### 3.4. Taula externa manufacturer

```sql
CREATE EXTERNAL TABLE manufacturer (
    ManufacturerID INT,
    Manufacturer STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ';'
STORED AS TEXTFILE
LOCATION '/user/iabd/pdi/manufacturer'
TBLPROPERTIES ('skip.header.line.count'='1');

SELECT * FROM manufacturer LIMIT 5;
```

### 3.5. Comprovar les taules

```sql
SHOW TABLES LIKE 'sales|product|manufacturer';
```

Resultat: `manufacturer`, `product` i `sales`. Les taules externes referencien els fitxers ja existents a HDFS.

## 4. Crear la taula transaccional productx en ORC

### 4.1. Creació

```sql
SET hive.support.concurrency=true;
SET hive.txn.manager=org.apache.hadoop.hive.ql.lockmgr.DbTxnManager;

CREATE TABLE productx (
    ProductID INT,
    Product STRING,
    Category STRING,
    Segment STRING,
    ManufacturerID INT
)
CLUSTERED BY (ProductID) INTO 4 BUCKETS
STORED AS ORC
TBLPROPERTIES ('transactional'='true');
```

La taula és interna i transaccional. ORC és un format columnar; la configuració transaccional permet executar operacions de modificació i eliminació. El bucketing distribueix els registres segons ProductID en quatre buckets.

### 4.a. Carregar les dades i comptar els registres

```sql
INSERT INTO TABLE productx SELECT * FROM product;
SELECT COUNT(*) FROM productx;
```

### 4.b. Eliminar els productes de categoria Mix

```sql
DELETE FROM productx WHERE Category = 'Mix';
SELECT COUNT(*) FROM productx;
SELECT COUNT(*) FROM productx WHERE Category = 'Mix';
```

La darrera consulta ha de retornar 0. No s'ha de repetir l'INSERT inicial sense controlar els duplicats.

### 4.c. Exportar els productes Urban a HDFS

```sql
SELECT * FROM productx WHERE Category = 'Urban' LIMIT 10;

INSERT OVERWRITE DIRECTORY '/user/iabd/pdi/productx'
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
SELECT * FROM productx WHERE Category = 'Urban';
```

```bash
hdfs dfs -ls /user/iabd/pdi/productx
hdfs dfs -cat /user/iabd/pdi/productx/* | head -n 10
```

L'exportació genera fitxers delimitats per comes sense capçalera. `INSERT OVERWRITE DIRECTORY` substitueix el contingut de la destinació.

### 4.d. Localitzar les dades de les taules internes

```sql
DESCRIBE FORMATTED productx;
SET hive.metastore.warehouse.dir;
```

```bash
hdfs dfs -ls /user/hive/warehouse
hdfs dfs -ls /user/hive/warehouse/hiveiabd.db
hdfs dfs -ls /user/hive/warehouse/hiveiabd.db/productx
```

En l'entorn de la pràctica, el warehouse és `/user/hive/warehouse` i la ruta de productx és `/user/hive/warehouse/hiveiabd.db/productx`. El camp Location de DESCRIBE FORMATTED permet comprovar la ubicació efectiva.

## 5. Crear la taula interna productes en Parquet

### 5.1. Crear la taula

```sql
USE hiveiabd;
CREATE TABLE productes (
    ProductID INT,
    Product STRING,
    Category STRING,
    Segment STRING,
    ManufacturerID INT,
    Manufacturer STRING
)
STORED AS PARQUET;

DESCRIBE productes;
```

S'inclouen totes les columnes de product i manufacturer, sense duplicar ManufacturerID.

### 5.a. Omplir la taula amb un INNER JOIN

```sql
INSERT INTO TABLE productes
SELECT p.ProductID, p.Product, p.Category, p.Segment,
       p.ManufacturerID, m.Manufacturer
FROM product p
INNER JOIN manufacturer m
ON p.ManufacturerID = m.ManufacturerID;

SELECT * FROM productes LIMIT 10;
SELECT COUNT(*) FROM productes;
DESCRIBE FORMATTED productes;
```

Resultat documentat: **2.412 registres**. INNER JOIN combina les files amb identificadors de fabricant coincidents. DESCRIBE FORMATTED confirma el format Parquet.

## 6. Crear la taula externa productext

### 6.1. Crear el directori HDFS

```bash
hdfs dfs -mkdir -p /user/iabd/pdi/productext
```

### 6.2. Crear la taula externa

```sql
USE hiveiabd;
CREATE EXTERNAL TABLE productext (
    ProductID INT,
    Product STRING,
    Category STRING,
    Segment STRING,
    ManufacturerID INT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
LOCATION '/user/iabd/pdi/productext';
```

No s'aplica skip.header.line.count perquè els fitxers exportats no tenen capçalera.

### 6.a. Comprovar que és buida

```sql
SELECT * FROM productext;
SELECT COUNT(*) FROM productext;
```

El directori és inicialment buit i la consulta retorna zero registres.

### 6.b. Copiar les dades exportades i tornar a consultar

```bash
hdfs dfs -cp /user/iabd/pdi/productx/* /user/iabd/pdi/productext/
hdfs dfs -ls /user/iabd/pdi/productext
```

```sql
SELECT * FROM productext LIMIT 10;
SELECT COUNT(*) FROM productext;
```

Hive pot consultar les dades noves sense executar INSERT, ja que la taula externa referencia el directori.

### 6.c. Eliminar la taula i comprovar la persistència

```sql
DROP TABLE productext;
SHOW TABLES;
```

```bash
hdfs dfs -ls /user/iabd/pdi/productext
hdfs dfs -cat /user/iabd/pdi/productext/* | head -n 10
```

La taula desapareix del catàleg, però els fitxers continuen a HDFS. Aquest és el comportament per defecte observat a la pràctica per a les taules externes.

## Resum de les taules

| Taula | Tipus | Format | Ubicació HDFS |
|---|---|---|---|
| sales | Externa | TEXTFILE | /user/iabd/pdi/sales |
| product | Externa | TEXTFILE | /user/iabd/pdi/product |
| manufacturer | Externa | TEXTFILE | /user/iabd/pdi/manufacturer |
| productx | Interna transaccional | ORC | /user/hive/warehouse/hiveiabd.db/productx |
| productes | Interna | Parquet | Warehouse de hiveiabd |
| productext | Externa (eliminada al final) | TEXTFILE | /user/iabd/pdi/productext |

## Annex: scripts i comandes

[Repositori GitHub de la pràctica](https://github.com/Sgallartfanlo/CEIABD/blob/main/M5075_BigData_Aplicat/Practiques/Activitat_6b/Activitat_6b_Hive.md)

> Conversió del PDF a Markdown: les comandes de les captures s'han transcrit o reconstruït a partir de l'enunciat i les explicacions. Les captures no s'incrusten i els recomptes que no es poden llegir amb seguretat s'han deixat com a consultes de verificació. No s'han executat les comandes en un clúster nou.
