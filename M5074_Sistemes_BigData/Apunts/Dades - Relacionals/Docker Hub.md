# Docker Hub

## 1. Objectius

Aprendre a guardar imatges Docker en repositoris, publicar-ne noves versions i reutilitzar imatges públiques. Docker Hub permet separar la construcció d'una aplicació del seu desplegament: un equip genera una imatge i altres equips la descarreguen sense repetir la instal·lació de dependències.

## 2. Imatges i capes (p. 3–4)

Una imatge és l'artefacte que resulta de construir un Dockerfile (el document utilitza l'analogia d'un Dockerfile compilat). Conté el sistema de fitxers i metadades d'execució. Les capes permeten compartir parts comunes entre imatges i descarregar només les capes que falten.

La figura de la pàgina 4 recull exemples de repositoris de bases de dades (MySQL, MongoDB, PostgreSQL, Redis), servidors web (NGINX), aplicacions (WordPress), llenguatges i entorns (Ruby, Java, Node.js) i distribucions (Ubuntu, Debian, CentOS). És un catàleg il·lustratiu del material, no una garantia de manteniment actual de totes les imatges.

## 3. Registry, repository, tag i digest

| Concepte | Definició | Exemple |
|---|---|---|
| Registry | Servei que allotja i distribueix imatges | Docker Hub |
| Repository | Col·lecció d'imatges relacionades | `usuari/intranet` |
| Namespace | Usuari o organització propietària | `usuari` |
| Tag | Etiqueta mutable que identifica una versió | `1.0` |
| Digest | Identificador de contingut | `sha256:...` |
| Imatge local | Artefacte disponible al motor Docker | `intranet:1.0` |

Format general: `[registry/]namespace/repository:tag`. Quan s'omet el registry s'utilitza habitualment Docker Hub. Quan s'omet el tag s'utilitza `latest`, que és una convenció i no una garantia d'actualitat.

## 4. Docker Hub i registre privat (p. 5–6)

Docker Hub és un servei de distribució d'imatges a https://hub.docker.com/. Permet consultar documentació, etiquetes i imatges oficials o comunitàries. Un registre autogestionat pot formar part de la infraestructura pròpia. El PDF l'anomena Docker Registry privat; com a aclariment, un registry no és necessàriament privat o segur per defecte: cal configurar autenticació, TLS, autoritzacions i manteniment.

| Aspecte | Docker Hub | Registre autogestionat |
|---|---|---|
| Administració | Servei allotjat | Equip propi |
| Visibilitat | Pública o privada segons configuració | Segons configuració |
| Accés | Internet o infraestructura amb accés al servei | Xarxa definida per l'organització |
| Cost | Depèn del servei i ús | Infraestructura, operació i manteniment |
| Seguretat | Responsabilitat compartida | Més control, més responsabilitat |

La portada mostra com desenvolupament, QA i operacions comparteixen imatges mitjançant el registre. Una imatge pública no ha de contenir secrets, dades personals ni fitxers de configuració sensibles.

## 5. Publicar una imatge (p. 7–9)

### Pas 1. Construir i provar

Exemple complementari d'una intranet estàtica. Desa aquest Dockerfile i un `index.html` al mateix directori.

```dockerfile
FROM nginx:alpine
COPY index.html /usr/share/nginx/html/index.html
```

```bash
docker build -t intranet:1.0 .
docker run -d --name prova-intranet -p 127.0.0.1:8080:80 intranet:1.0
curl http://localhost:8080
docker rm -f prova-intranet
```

### Pas 2. Etiquetar

El PDF utilitza `docker tag intranet francescbarragan/intranet`. Per reproduir-lo amb el teu compte, substitueix `EL_TEU_USUARI` pel namespace propi.

```bash
docker tag intranet:1.0 EL_TEU_USUARI/intranet:1.0
```

Tag no crea una còpia completa de la imatge; afegeix una referència al mateix contingut. Crea el repositori al teu compte i comprova'n la visibilitat abans de publicar.

### Pas 3. Autenticar

```bash
docker login
```

Utilitza el mecanisme d'autenticació que presenti el client. En automatitzacions, utilitza un token limitat i un gestor de secrets. No escriguis contrasenyes en Dockerfiles ni en repositoris Git.

### Pas 4. Publicar

```bash
docker push EL_TEU_USUARI/intranet:1.0
```

El client envia les capes que no estan disponibles al registre i publica el manifest. La publicació necessita permisos d'escriptura en aquell repositori.

### Pas 5. Descarregar des d'un altre equip

```bash
docker pull EL_TEU_USUARI/intranet:1.0
docker run -d --name intranet -p 127.0.0.1:8080:80 EL_TEU_USUARI/intranet:1.0
```

Si és privat, l'altre equip també necessita autenticar-se amb permisos de lectura. El PDF suggereix `docker search francescbarragan` per buscar imatges públiques; per accedir a una imatge coneguda, és més directe utilitzar-ne el nom complet.

```mermaid
flowchart LR
 A[Dockerfile] -->|build| B[Imatge local]
 B -->|tag| C[Nom remot]
 C -->|push| D[Registry]
 D -->|pull| E[Motor de destinació]
 E -->|run| F[Contenidor]
```

## 6. Actualitzar versions (ampliació)

Modifica el contingut del projecte, construeix una nova imatge i publica una etiqueta diferent.

```bash
docker build -t EL_TEU_USUARI/intranet:1.1 .
docker push EL_TEU_USUARI/intranet:1.1
```

L'etiqueta anterior permet tornar a la versió 1.0, si continua disponible. Descarregar una imatge nova no actualitza automàticament els contenidors en execució. Cal substituir-los conservant configuració i volums necessaris.

## 7. Diagnòstic i bones pràctiques

| Error | Interpretació / actuació |
|---|---|
| denied / unauthorized | Revisar login, namespace i permisos |
| manifest unknown | Revisar repositori i tag |
| Imatge no compatible | Comprovar arquitectura i plataforma |
| Contenidor antic després del pull | Reemplaçar-lo amb la nova imatge |
| Secret inclòs en una capa | Revocar-lo i reconstruir sense el secret; esborrar-lo després no és suficient |

Selecciona imatges de fonts fiables, revisa vulnerabilitats, fixa versions i aplica el principi de mínims privilegis. `docker logout` tanca la sessió local del registre. No confonguis un repositori Git (codi) amb un repositori d'imatges (artefactes).

## 8. Preguntes de repàs

1. Què diferencia push i pull? Push publica; pull descarrega.
2. Què fa tag? Crea una referència a una imatge amb un nom i etiqueta.
3. Docker Hub és Docker Engine? No, és un servei de registre; Engine executa contenidors.
4. Què permet un digest? Identificar contingut concret sense dependre d'una etiqueta mutable.
5. Què passa si publiquem una imatge amb secrets? Poden quedar accessibles en les capes; cal revocar-los.
6. Per què mantenir etiquetes de versió? Facilita reproducció i reversió de desplegaments.
7. Cal login per descarregar una imatge pública? No necessàriament, tot i que poden existir límits o requisits del servei.

## Referències

PDF original: `W_DOCKER_DOC02_DockerHUB.pdf`. Documentació del material: https://docs.docker.com/ i https://hub.docker.com/. Exemples complementaris no executats; no s'han verificat tarifes, límits ni interfícies actuals del servei.
