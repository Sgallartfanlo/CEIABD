# Pràctica: Creació d'un contenidor Docker amb SQL Server


## 1.1. Què és SQL Server?

Microsoft SQL Server és un sistema gestor de bases de dades relacionals (SGBDR). Organitza les dades en taules, relaciona registres mitjançant claus i permet consultar-los amb Transact-SQL (T-SQL). Proporciona transaccions, restriccions d'integritat, permisos i mecanismes de còpia de seguretat.

| Edició | Finalitat |
|---|---|
| Enterprise | Funcionalitats empresarials avançades |
| Standard | Entorns empresarials amb menys requisits |
| Developer | Desenvolupament i proves, no producció |
| Express | Edició gratuïta amb limitacions de recursos i capacitat |
| Solucions Azure | Serveis o instàncies SQL allotjats al núvol, segons el producte |

## 1.2. Requisits

- Docker Engine o Docker Desktop operatiu amb contenidors Linux.
- Arquitectura compatible amb la imatge SQL Server.
- Com a mínim 2 GB de RAM disponibles per al motor SQL Server, amb marge per al host. El PDF diu «menys de 2 GB»; és una errada del material.
- Espai de disc suficient, connexió per descarregar la imatge i port local lliure.
- Acceptació de la llicència i contrasenya robusta per al compte administrador `sa`.

```bash
docker version
docker info
```

Els exemples utilitzen Bash. En PowerShell la continuació de línia és diferent: es pot escriure tota la comanda en una única línia.

## 1.3. Crear un contenidor sense persistència externa

El PDF deixa la comanda `docker run <emplenar>` pendent. Aquesta és una proposta de resolució amb SQL Server 2022 Express, usant el registre MCR. El nom `abc-sqlserver` és un exemple: substitueix `abc` per les teves inicials.

```bash
# Bash: introdueix una contrasenya complexa sense mostrar-la.
read -rsp 'Contrasenya SA: ' MSSQL_SA_PASSWORD; echo
export MSSQL_SA_PASSWORD

docker pull mcr.microsoft.com/mssql/server:2022-latest
docker run -d --name abc-sqlserver \
  -e ACCEPT_EULA=Y \
  -e MSSQL_PID=Express \
  -e MSSQL_SA_PASSWORD \
  -p 127.0.0.1:1433:1433 \
  mcr.microsoft.com/mssql/server:2022-latest
```

Per practicar amb 2019, es pot emprar l'etiqueta `2019-latest` si la imatge i l'arquitectura són compatibles. Les etiquetes `latest` són mutables; per a reproducció estricta cal una versió o digest concret.

| Paràmetre | Explicació |
|---|---|
| `-d` | Execució en segon pla |
| `--name` | Nom del contenidor |
| `-e ACCEPT_EULA=Y` | Accepta la llicència |
| `-e MSSQL_PID=Express` | Selecciona l'edició Express |
| `-e MSSQL_SA_PASSWORD` | Passa la variable d'entorn amb la contrasenya |
| `-p 127.0.0.1:1433:1433` | Publica el port SQL al loopback del host |
| `mcr.microsoft.com/mssql/server:2022-latest` | Imatge que s'executarà |

La contrasenya ha de satisfer la política de complexitat de SQL Server. La variable d'entorn pot ser visible per administradors de Docker; no s'ha de publicar a GitHub ni en captures. El compte `sa` és administrador i no s'ha d'emprar com a usuari ordinari de l'aplicació.

**Aclariment:** sense volum extern les dades no desapareixen simplement amb `docker stop`; es perden quan s'elimina i reemplaça el contenidor, si només resideixen a la seva capa d'escriptura. Això matisa l'afirmació de la pàgina 2.

## 1.4. Comprovar l'execució

```bash
docker ps
docker ps -a
docker logs abc-sqlserver
```

El PDF mostra una taula amb CONTAINER ID, IMAGE, COMMAND, CREATED, STATUS, PORTS i NAMES. L'ID és diferent en cada execució. L'estat Up indica que el procés està actiu, però no garanteix que el motor ja accepti connexions. Revisa els logs fins que indiquin que SQL Server està preparat per acceptar clients.

```bash
docker port abc-sqlserver
docker stats --no-stream abc-sqlserver
```

## 1.5. Connexió amb sqlcmd

El PDF deixa pendent `docker exec -it <emplenar>`. Proposta amb el nom del contenidor:

```bash
docker exec -it abc-sqlserver /opt/mssql-tools18/bin/sqlcmd -S localhost -U sa -C
```

Introdueix la contrasenya quan la demani. En imatges antigues la ruta pot ser `/opt/mssql-tools/bin/sqlcmd`; verifica-la amb `docker exec abc-sqlserver ls /opt`. Si l'eina no està inclosa, utilitza sqlcmd instal·lat al host.

| Opció | Funció |
|---|---|
| `exec` | Executa un procés dins el contenidor actiu |
| `-it` | Terminal interactiu |
| `-S localhost` | Servidor de destinació, des de dins del contenidor |
| `-U sa` | Usuari SQL |
| `-C` | Confia en el certificat del servidor (només adequat per a aquest laboratori local) |

Primera comprovació:

```sql
SELECT @@VERSION;
GO
SELECT name FROM sys.databases;
GO
```

`GO` separa lots en eines com sqlcmd i SSMS; no és una instrucció T-SQL pròpiament dita. `EXIT` surt de sqlcmd.

## 1.6. Aturar i reprendre

```bash
docker stop abc-sqlserver
docker ps -a
docker start abc-sqlserver
docker logs abc-sqlserver
```

`stop` atura; `start` recupera la mateixa instància. `docker rm abc-sqlserver` elimina el contenidor aturat i la seva capa d'escriptura. No executar rm si encara necessites les dades sense còpia.

## 1.7–1.10. Eines i connexió gràfica

El material enumera SSMS 21, SSDT, VS Code amb l'extensió mssql, sqlcmd, PowerShell i eines de migració. També descriu Azure Data Studio com a client multiplataforma. Aquesta referència correspon al curs del PDF; no s'ha comprovat la disponibilitat actual de l'eina. Es pot seguir la pràctica amb SSMS o VS Code amb mssql, evitant dependre d'Azure Data Studio.

| Camp | Valor de laboratori |
|---|---|
| Server | `localhost,1433` (o host i port en camps separats) |
| Authentication | SQL Server Authentication |
| User | `sa` |
| Password | La contrasenya definida en crear el contenidor |
| Database | `master` inicialment |
| Encryption | Activada segons el client |
| Trust server certificate | Només per a la prova local amb certificat no verificat |

```mermaid
flowchart LR
 A[SSMS o VS Code] -->|TCP 1433| B[Docker host]
 B --> C[Contenidor SQL Server]
 C --> D[Northwind]
```

Si Docker s'executa en una VM, el loopback publicat només és accessible des d'aquella VM; es pot usar un túnel o configurar una adreça privada i regles de tallafoc adequades. No exposar SQL Server públicament per resoldre un problema de connexió.

## 1.11. Crear la base de dades Northwind

Enllaç original recuperat del PDF:
https://github.com/microsoft/sql-server-samples/tree/master/samples/databases/northwind-pubs

Descarrega el script de creació de Northwind (habitualment `instnwnd.sql`). Revisa'l abans d'executar-lo, especialment si conté instruccions d'eliminació o creació de bases de dades. En SSMS o VS Code, obre el fitxer SQL i executa'l contra la instància del laboratori. També es pot copiar i executar amb sqlcmd:

```bash
docker cp instnwnd.sql abc-sqlserver:/tmp/instnwnd.sql
docker exec -it abc-sqlserver /opt/mssql-tools18/bin/sqlcmd \
  -S localhost -U sa -C -i /tmp/instnwnd.sql -b
```

Verifica que la base de dades i les taules existeixin:

```sql
SELECT name FROM sys.databases;
GO
USE Northwind;
GO
SELECT TABLE_SCHEMA, TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_TYPE = 'BASE TABLE';
GO
```

Northwind representa una empresa comercial amb clients, comandes, empleats, proveïdors, categories i productes. La relació entre Categories i Products és habitualment un a molts.

## 1.12. Consultes sol·licitades

### Exercici 1. Mostrar les categories

```sql
USE Northwind;
GO
SELECT * FROM dbo.Categories;
GO
```

Consulta alternativa per evitar mostrar el camp binari Picture:

```sql
SELECT CategoryID, CategoryName, Description
FROM dbo.Categories
ORDER BY CategoryID;
GO
```

### Exercici 2. Mostrar els clients

```sql
SELECT * FROM dbo.Customers;
GO
```

Consulta alternativa amb els camps principals:

```sql
SELECT CustomerID, CompanyName, ContactName, City, Country
FROM dbo.Customers
ORDER BY CompanyName;
GO
```

El PDF demana una captura de pantalla de cadascuna de les dues consultes. Cal generar-les després d'executar-les a la teva instància. No s'han inventat captures, identificadors ni resultats.

### Consultes complementàries per estudiar

```sql
SELECT COUNT(*) AS TotalClients FROM dbo.Customers;
GO
SELECT Country, COUNT(*) AS Clients
FROM dbo.Customers
GROUP BY Country
ORDER BY Clients DESC;
GO
SELECT c.CategoryName, COUNT(p.ProductID) AS Productes
FROM dbo.Categories c
LEFT JOIN dbo.Products p ON p.CategoryID = c.CategoryID
GROUP BY c.CategoryName;
GO
```

COUNT compta registres; GROUP BY agrupa per una característica; LEFT JOIN manté categories encara que no tinguin productes associats.

## 2. Punts de millora demanats al PDF

### 2.1. Persistència amb un volum anomenat

Crea un contenidor diferent, amb port 1434 al host per no interferir amb l'anterior. Utilitza la mateixa variable d'entorn de l'exemple.

```bash
docker volume create sqlserver-data
docker run -d --name abc-sqlserver-persistent \
  -e ACCEPT_EULA=Y -e MSSQL_PID=Express -e MSSQL_SA_PASSWORD \
  -p 127.0.0.1:1434:1433 \
  -v sqlserver-data:/var/opt/mssql \
  mcr.microsoft.com/mssql/server:2022-latest
```

El volum conserva els fitxers SQL Server encara que s'elimini el contenidor. No migra automàticament les bases de dades del contenidor anterior: cal importar Northwind de nou o restaurar una còpia.

Prova de persistència: crea una base de dades de prova, atura i elimina només el contenidor persistent, recrea'l amb el mateix volum i comprova que la base segueix existint. No eliminis el volum. Un volum no substitueix les còpies de seguretat.

### 2.2. Docker Compose

Estructura de projecte:

```text
sqlserver/
├── compose.yaml
├── .env
└── .gitignore
```

`compose.yaml`:

```yaml
services:
  sqlserver:
    image: mcr.microsoft.com/mssql/server:2022-latest
    container_name: abc-sqlserver-compose
    environment:
      ACCEPT_EULA: 'Y'
      MSSQL_PID: Express
      MSSQL_SA_PASSWORD: ${MSSQL_SA_PASSWORD:?Defineix una contrasenya}
    ports:
      - '127.0.0.1:1435:1433'
    volumes:
      - sqlserver-data:/var/opt/mssql
    restart: unless-stopped
volumes:
  sqlserver-data:
```

`.env` (substitueix el marcador per una contrasenya robusta real):

```dotenv
MSSQL_SA_PASSWORD=SUBSTITUEIX_PER_UN_SECRET
```

`.gitignore`:

```gitignore
.env
*.bak
```

```bash
docker compose up -d
docker compose ps
docker compose logs -f sqlserver
# Ctrl+C deixa de seguir els logs, no atura el servei.
docker compose stop
docker compose start
docker compose down
```

`down` elimina contenidors i xarxes del projecte, però conserva els volums anomenats per defecte. `down -v` elimina també els volums associats: no utilitzar-lo si cal conservar la base de dades. Compose requereix el plugin corresponent.

## 3. Troubleshooting

| Problema | Comprovació |
|---|---|
| Contenidor Exited | docker logs; revisar llicència, RAM i contrasenya |
| Port ocupat | docker ps; triar un altre port extern |
| Login failed | Revisar credencials i estat del motor |
| Error de certificat | Configurar confiança només al laboratori o instal·lar certificat vàlid |
| sqlcmd no existeix | Revisar ruta tools18/tools o instal·lar client al host |
| Northwind no existeix | Verificar execució del script i instància de destinació |
| Dades perdudes | Revisar volum muntat i còpies de seguretat |

## 4. Repàs

1. Quin port usa SQL Server per defecte en aquest laboratori? TCP 1433.
2. Què fa MSSQL_PID? Selecciona l'edició.
3. Per què s'utilitza docker exec? Per executar sqlcmd dins el contenidor existent.
4. Quina diferència hi ha entre stop i rm? Aturar no elimina la instància; rm sí.
5. Quines taules demana consultar l'activitat? Categories i Customers.
6. Quina ruta cal persistir? `/var/opt/mssql`.
7. Quin avantatge aporta Compose? Declarar i repetir la configuració de desplegament.
8. Per què no publicar .env? Pot contenir secrets.

## 5. Fonts i límits

- PDF original: `M5074_NF2_A2_Activitat_Docker Sqlserver_CA.docx.pdf`.
- Enllaços del PDF: https://www.docker.com/ i https://github.com/microsoft/sql-server-samples/tree/master/samples/databases/northwind-pubs.
- Les comandes que faltaven, els exemples de consultes addicionals i Compose són propostes didàctiques. No s'han executat ni s'ha verificat en línia la disponibilitat de les etiquetes o les versions del programari.
