# Activitat 6b: Hive I

**Mòdul:** M5075 – Big Data Aplicat  
**Autor:** Sergi Gallart Fanlo  
**Curs:** 2026/2027

## Objectiu

Recull dels scripts i les comandes utilitzades per treballar amb Apache Hive i HDFS: taules externes, taules transaccionals ORC, Parquet, JOIN i persistència de dades.

## Índex

1. [Càrrega de fitxers a HDFS](#exercici-1)
2. [Creació de la base de dades](#exercici-2)
3. [Creació de taules externes](#exercici-3)
4. [Taula transaccional ORC](#exercici-4)
5. [Taula interna Parquet i JOIN](#exercici-5)
6. [Taula externa productext](#exercici-6)

> **Nota:** les comandes estan pensades per reproduir la pràctica des de zero amb Hadoop i Hive operatius. No cal tornar-les a executar sobre les taules ja creades: els INSERT poden duplicar registres i l'exportació sobreescriu el directori de destinació.

## Exercici 1

**Carregar els fitxers a HDFS**

**Terminal de Linux:**

```bash
mkdir -p ~/hive_pdi
cd ~/hive_pdi
wget https://aitor-medrano.github.io/iabd/de/resources/pdi_manufacturer.csv
wget https://aitor-medrano.github.io/iabd/de/resources/pdi_sales.csv
wget https://aitor-medrano.github.io/iabd/de/resources/pdi_product.csv
ls -lh
hdfs dfs -mkdir -p /user/iabd/pdi/sales
hdfs dfs -mkdir -p /user/iabd/pdi/product
hdfs dfs -mkdir -p /user/iabd/pdi/manufacturer
hdfs dfs -put pdi_sales.csv /user/iabd/pdi/sales/
hdfs dfs -put pdi_product.csv /user/iabd/pdi/product/
hdfs dfs -put pdi_manufacturer.csv /user/iabd/pdi/manufacturer/
hdfs dfs -ls -R /user/iabd/pdi
```

## Exercici 2

**Crear la base de dades hiveiabd**

**Terminal de Linux:**

```bash
hive
```

**Consola de Hive:**

```sql
CREATE DATABASE IF NOT EXISTS hiveiabd;
SHOW DATABASES;
USE hiveiabd;
SELECT CURRENT_DATABASE();
```

## Exercici 3

**Crear les taules externes en format TEXTFILE**

### 3.1. Comprovar l’estructura dels CSV

**Terminal de Linux:**

```bash
cd ~/hive_pdi
head -n 3 pdi_sales.csv
head -n 3 pdi_product.csv
head -n 3 pdi_manufacturer.csv
```

### 3.2. Crear la taula sales

**Consola de Hive:**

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

### 3.3. Crear la taula product

**Consola de Hive:**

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

### 3.4. Crear la taula manufacturer

**Consola de Hive:**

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

### 3.5. Comprovar les taules creades

**Consola de Hive:**

```sql
SHOW TABLES LIKE 'sales|product|manufacturer';
```

## Exercici 4

**Crear una taula transaccional ORC**

### 4.1. Crear la taula productx

**Consola de Hive:**

```sql
USE hiveiabd;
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

### 4.a. Inserir i comptar els registres

**Consola de Hive:**

```sql
INSERT INTO TABLE productx SELECT * FROM product;
SELECT COUNT(*) FROM productx;
```

### 4.b. Eliminar els productes Mix

**Consola de Hive:**

```sql
DELETE FROM productx WHERE Category = 'Mix';
SELECT COUNT(*) FROM productx;
SELECT COUNT(*) FROM productx WHERE Category = 'Mix';
```

### 4.c. Exportar els productes Urban a HDFS

**Consola de Hive:**

```sql
SELECT * FROM productx WHERE Category = 'Urban' LIMIT 10;
INSERT OVERWRITE DIRECTORY '/user/iabd/pdi/productx'
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
SELECT * FROM productx WHERE Category = 'Urban';
```

**Terminal de Linux:**

```bash
hdfs dfs -ls /user/iabd/pdi/productx
hdfs dfs -cat '/user/iabd/pdi/productx/*' | head -n 10
```

### 4.d. Consultar la ubicació de les taules internes

**Consola de Hive:**

```sql
DESCRIBE FORMATTED productx;
SET hive.metastore.warehouse.dir;
```

**Terminal de Linux:**

```bash
hdfs dfs -ls /user/hive/warehouse
hdfs dfs -ls /user/hive/warehouse/hiveiabd.db
```

## Exercici 5

**Crear la taula interna productes en format Parquet**

### 5.1. Crear la taula productes

**Consola de Hive:**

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

### 5.a. Inserir les dades mitjançant un INNER JOIN

**Consola de Hive:**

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

Resultat obtingut a la pràctica: **2.412 registres**.

## Exercici 6

**Crear la taula externa productext**

### 6.1. Crear el directori a HDFS

**Terminal de Linux:**

```bash
hdfs dfs -mkdir -p /user/iabd/pdi/productext
```

### 6.2. Crear la taula externa

**Consola de Hive:**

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

No s’omet cap capçalera perquè el fitxer exportat a l’exercici 4.c no en conté.

### 6.a. Comprovar que la taula és buida

**Consola de Hive:**

```sql
SELECT * FROM productext;
SELECT COUNT(*) FROM productext;
```

### 6.b. Copiar les dades i consultar-les

**Terminal de Linux:**

```bash
hdfs dfs -cp '/user/iabd/pdi/productx/*' /user/iabd/pdi/productext/
hdfs dfs -ls /user/iabd/pdi/productext
```

**Consola de Hive:**

```sql
USE hiveiabd;
-- 6.b. Consulta posterior a la copia.
SELECT * FROM productext LIMIT 10;
SELECT COUNT(*) FROM productext;
```

### 6.c. Eliminar la taula i comprovar la persistència

**Consola de Hive:**

```sql
DROP TABLE productext;
SHOW TABLES;
```

**Terminal de Linux:**

```bash
hdfs dfs -ls /user/iabd/pdi/productext
hdfs dfs -cat '/user/iabd/pdi/productext/*' | head -n 10
```

La taula externa desapareix de Hive, però els fitxers es mantenen a HDFS, tal com s’ha comprovat durant la pràctica.
