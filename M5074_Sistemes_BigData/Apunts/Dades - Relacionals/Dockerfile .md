# Dockerfile

## 1. Concepte i procés de construcció (p. 2–3)

Un Dockerfile és un fitxer de text que descriu com construir una **imatge**. No crea directament un contenidor: `docker build` genera la imatge i `docker run` crea i inicia la instància. Així es pot repetir el desplegament a partir de les mateixes instruccions.

```mermaid
flowchart LR
 A[Dockerfile i context] -->|docker build| B[Imatge]
 B -->|docker run| C[Contenidor]
```

El diagrama de la pàgina 2 representa precisament aquestes dues etapes. El context de build és el directori que el motor pot utilitzar per copiar fitxers. El Dockerfile habitualment es diu `Dockerfile` sense extensió.

## 2. Instruccions (p. 4–5)

| Instrucció | Funció | Exemple |
|---|---|---|
| FROM | Imatge base | `FROM debian:12-slim` |
| LABEL | Metadades | `LABEL maintainer="equip"` |
| RUN | Executa durant build | `RUN apt-get update` |
| CMD | Ordre o arguments predeterminats | `CMD ["bash"]` |
| EXPOSE | Documenta el port intern | `EXPOSE 80` |
| ENV | Variable persistent a la configuració | `ENV APP_ENV=prod` |
| ADD | Copia, admet fonts remotes i certs arxius tar | `ADD fitxer.tar /app/` |
| COPY | Copia del context o una etapa | `COPY . /app/` |
| ENTRYPOINT | Executable principal | `ENTRYPOINT ["figlet"]` |
| VOLUME | Declara punt de muntatge | `VOLUME ["/data"]` |
| USER | Usuari per instruccions posteriors | `USER 1000` |
| WORKDIR | Directori de treball | `WORKDIR /app` |
| ARG | Variable disponible durant build | `ARG VERSION=1` |
| ONBUILD | Instrucció per a una imatge derivada | `ONBUILD COPY . /app` |
| STOPSIGNAL | Senyal d'aturada | `STOPSIGNAL SIGTERM` |

### Diferències importants

- RUN treballa en construir la imatge; CMD i ENTRYPOINT defineixen el comportament en executar-la. CMD es pot substituir amb arguments de `docker run`; combinat amb ENTRYPOINT en proporciona els arguments predeterminats.
- EXPOSE no publica cap port al host. Cal `-p` o una configuració equivalent.
- COPY és preferible per copiar fitxers locals. ADD té comportaments addicionals que només convé usar quan són necessaris.
- ARG no es converteix automàticament en una variable d'entorn d'execució. ENV sí. Cap dels dos és un mecanisme segur per guardar secrets.
- COPY i ADD creen fitxers habitualment amb propietari root si no s'indica `--chown`. USER no canvia automàticament els propietaris.

## 3. Laboratori Figlet (p. 6–7)

La captura de la pàgina 6 mostra una imatge Debian que instal·la figlet amb apt-get i utilitza MAINTAINER. La pàgina 7 mostra `docker image ls`, l'execució de Figlet i `docker image history` amb les capes.

Adaptació didàctica amb LABEL en lloc de MAINTAINER i una sola instrucció RUN per evitar reutilitzar un índex APT antic:

```dockerfile
FROM debian:12-slim
LABEL maintainer="equip"
RUN apt-get update && apt-get install -y --no-install-recommends figlet \
    && rm -rf /var/lib/apt/lists/*
CMD ["figlet", "Hello World!"]
```

```bash
mkdir figlet
cd figlet
# Desa el Dockerfile anterior aquí.
docker build -t debianfiglet:1.0 .
docker image ls
docker run --rm debianfiglet:1.0
docker run --rm debianfiglet:1.0 figlet Hola
docker image history debianfiglet:1.0
```

`-t` defineix el nom i l'etiqueta; `.` és el context. L'opció `-f` permet indicar un Dockerfile alternatiu: `docker build -f Dockerfile.dev -t prova .`.

### Capes i cau (ampliació)

Les instruccions que modifiquen el sistema de fitxers creen capes reutilitzables. Si canvia una instrucció o els seus fitxers d'entrada, pot ser necessari reconstruir les instruccions següents. Separar dependències del codi facilita reutilitzar la cau. `docker build --no-cache -t debianfiglet:1.0 .` evita reutilitzar la cau de build, però no força per si sol la descàrrega d'una base nova; per això existeix `--pull`.

## 4. NGINX (p. 8–19)

NGINX pot funcionar com servidor web, reverse proxy, balancejador de càrrega, proxy de correu o cau HTTP. El PDF recomana comprovar primer si hi ha una imatge preparada, consultar-ne les instruccions a Docker Hub i fixar l'etiqueta. L'exemple utilitza `nginx:1.20.2`, una versió històrica del taller, no una recomanació de seguretat actual.

```bash
docker image pull nginx:1.20.2
docker container run --name servidorweb -d -p 8080:80 nginx:1.20.2
docker container ls
docker container exec -it servidorweb /bin/bash
# Dins del contenidor:
cat /usr/share/nginx/html/index.html
exit
curl http://localhost:8080
docker container stop servidorweb
```

El port 80 intern correspon al servidor HTTP; 8080 és el port publicat a la màquina que executa Docker. El document arrel és `/usr/share/nginx/html/`. A la pàgina 16 curl retorna el codi HTML; a les pàgines 17–18 es mostra el navegador del host accedint al servidor dins la VM, a través de la seva IP i el port publicat.

```mermaid
flowchart LR
 A[Navegador host] -->|IP VM:8080| B[Màquina virtual]
 B -->|port 80| C[NGINX]
 C --> D[index.html]
```

Amb VirtualBox, cal una xarxa accessible des del host (adaptador pont, host-only o redirecció de ports NAT, segons la configuració). `localhost` del host i `localhost` de la VM no són necessàriament el mateix.

### Imatge web pròpia (ampliació)

Estructura:

```text
web-docker/
├── Dockerfile
├── index.html
└── .dockerignore
```

```html
<!doctype html>
<html lang="ca"><meta charset="utf-8"><title>Docker</title>
<h1>El meu servidor NGINX</h1></html>
```

```dockerfile
FROM nginx:alpine
COPY index.html /usr/share/nginx/html/index.html
EXPOSE 80
```

```text
# .dockerignore
.git
.env
*.log
```

```bash
docker build -t web-personal:1.0 .
docker run -d --name web-personal -p 127.0.0.1:8081:80 web-personal:1.0
curl http://localhost:8081
docker logs web-personal
docker rm -f web-personal
```

La imatge base ja inclou l'ordre d'arrencada de NGINX, de manera que no cal repetir-la. En un desplegament reproduïble convé fixar una etiqueta de versió o digest aprovat.

## 5. JBOSS sobre CentOS 7 (p. 20)

El PDF remet al repositori `https://github.com/fbarraga/docker/exemples/jboss` però no inclou el Dockerfile. No es pot reconstruir fidelment sense consultar aquell exemple. El principi és empaquetar el servidor d'aplicacions Java i el desplegable, documentar els ports i definir el procés principal. CentOS 7 és una base històrica; no s'ha de triar per defecte per a producció.

## 6. Bones pràctiques i errors habituals (ampliació)

| Problema | Solució |
|---|---|
| Imatge massa gran | Base adequada, dependències mínimes, netejar fitxers temporals en la mateixa capa |
| Canvis manuals amb exec | Incorporar-los al Dockerfile i reconstruir |
| COPY no troba fitxer | Revisar context i .dockerignore |
| Contenidor finalitza | Revisar CMD, ENTRYPOINT i logs |
| EXPOSE però web inaccessible | Publicar el port amb -p |
| Secrets en capes | No copiar credencials; usar mecanismes de secrets |
| Aplicació com a root | Executar amb usuari sense privilegis quan sigui compatible |

## 7. Preguntes resoltes

1. Què crea `docker build`? Una imatge, no un contenidor.
2. Quina diferència hi ha entre RUN i CMD? Temps de construcció i temps d'execució.
3. Quina instrucció defineix el directori de treball? WORKDIR.
4. Què fa `COPY --chown=1000:1000`? Assigna propietari i grup als fitxers copiats.
5. Per què és important fixar una versió? Redueix canvis inesperats de dependències.
6. Com inspeccionem les capes? `docker image history`.
7. Què és el context? El conjunt de fitxers accessibles al build.
8. Com canviar la pàgina de NGINX? Copiar un index.html al directori document root en construir la imatge.

## Referències

- PDF original: `W_DOCKER_DOC01_DockerFile.pdf`.
- Documentació indicada: https://docs.docker.com/engine/reference/builder/
- Exemples del professor: https://github.com/fbarraga/docker/exemples/figlet i https://github.com/fbarraga/docker/exemples/nginx (enllaços tal com apareixen al PDF, no verificats).
- Els exemples complementaris no s'han executat.
