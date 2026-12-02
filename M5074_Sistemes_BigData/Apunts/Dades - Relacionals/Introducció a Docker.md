# Introducció a Docker

## 1. Virtualització i contenidors (p. 3–12)

Una màquina virtual (VM) simula una plataforma de maquinari sobre la qual s'executa un sistema operatiu convidat (guest). L'hipervisor o VMM administra els recursos físics del host i presenta maquinari virtual al guest.

| Hipervisor | Funcionament | Exemple |
|---|---|---|
| Tipus 1 | Directament sobre el maquinari | ESXi |
| Tipus 2 | Sobre un sistema operatiu host | VirtualBox |

La figura de la pàgina 4 compara aquestes dues arquitectures. La de la pàgina 12 contraposa les VM, cadascuna amb un sistema operatiu convidat, i els contenidors, que comparteixen el nucli del sistema.

Docker empaqueta aplicacions i dependències en imatges que es poden distribuir i executar en contenidors. El lema del material és *Build, Ship and Run*. Un contenidor és un conjunt de processos aïllats, no una VM completa. Els namespaces separen recursos com processos, xarxa i punts de muntatge; els cgroups permeten controlar el consum de CPU i memòria.

| Característica | VM | Contenidor |
|---|---|---|
| Nucli | Propi | Compartit amb l'entorn d'execució |
| Arrencada | Sistema operatiu complet | Procés principal |
| Recursos | Generalment més elevats | Generalment menors |
| Aïllament | Maquinari virtualitzat | Aïllament de processos |
| Distribució | Imatge de disc | Imatge de capes |

### Portabilitat, immutabilitat i lleugeresa

- **Portabilitat:** executar el mateix artefacte en desenvolupament i producció. Cal compatibilitat de plataforma, arquitectura i nucli; Docker Desktop pot utilitzar una VM Linux.
- **Immutabilitat:** les capes d'una imatge són de només lectura; els canvis de l'aplicació s'han de construir en una nova imatge. Una etiqueta pot apuntar a una altra imatge amb el temps.
- **Lleugeresa:** no cal arrencar un sistema operatiu complet per cada contenidor. La capacitat real depèn de la càrrega i del maquinari.

## 2. Arquitectura Docker (p. 13–18)

```mermaid
flowchart LR
    A[Docker CLI] -->|API| B[Docker daemon]
    B --> C[Imatges locals]
    C --> D[Contenidors]
    B <-->|pull / push| E[Registry]
```

La figura de la pàgina 16 mostra el client enviant ordres al daemon, que administra les imatges i contenidors i es comunica amb el registre remot.

- Docker Engine: entorn que proporciona l'API i el servei de gestió.
- Docker Client: comanda `docker`, que pot contactar amb un motor local o remot.
- Imatge: sistema de fitxers i metadades necessaris per executar una aplicació.
- Contenidor: instància creada a partir d'una imatge, amb una capa d'escriptura pròpia.
- Registry: servei de distribució d'imatges; Docker Hub n'és un exemple.

El PDF descriu la divisió històrica de 2017 entre CE (Edge mensual i Stable trimestral) i EE (suport empresarial), així com Docker Datacenter i Docker Cloud. Són referències històriques, no una descripció verificada de l'oferta actual.

## 3. Instal·lació a Debian (p. 19–27)

El material utilitza Debian 12 en VirtualBox, Ubuntu Desktop o Windows amb Docker Desktop. Les ordres següents reconstrueixen el procediment APT del PDF corregint guions i cometes tipogràfiques. No s'han executat en un servidor.

```bash
sudo apt-get update
sudo apt-get install -y ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/debian/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
```

La clau descarregada és **pública**, no privada: APT la fa servir per verificar la signatura dels paquets.

```bash
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/debian $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io
sudo docker run hello-world
```

`apt-get update` actualitza l'índex, no tots els paquets instal·lats. `docker-ce-cli` proporciona el client i `containerd.io` el runtime de gestió de contenidors. Comprovacions complementàries:

```bash
sudo systemctl status docker
sudo docker version
sudo docker info
```

Per gestionar Docker sense sudo, un administrador pot afegir un usuari de confiança al grup `docker` amb `sudo gpasswd -a "$USER" docker` i tornar a iniciar sessió. Aquest grup concedeix privilegis equivalents a root. **No aplicar `chmod 666 /var/run/docker.sock`**, malgrat que apareix a la pàgina 26: permetria a qualsevol usuari local controlar el motor.

`hello-world` descarrega la imatge si no està disponible, crea un contenidor, executa una prova i finalitza. No és un servei persistent.

## 4. Imatges i cicle de vida (p. 28–42)

```bash
docker search debian
docker pull ubuntu:22.04
docker image ls
docker run alpine ls -l
docker run --name prova -it ubuntu:22.04 /bin/bash
```

`pull` descarrega la plantilla; `run` crea i inicia una instància. Les imatges base com Debian o Alpine proporcionen un entorn d'usuari; les derivades incorporen programari addicional, com NGINX o MySQL. Si no es dona etiqueta, Docker utilitza `latest`, que no garanteix la versió cronològicament més recent.

```mermaid
flowchart LR
    A[Imatge] -->|run| B[En execució]
    B -->|stop| C[Aturat]
    C -->|start| B
    C -->|rm| D[Eliminat]
```

| Ordre | Funció |
|---|---|
| `docker ps` | Contenidors en execució |
| `docker ps -a` | Tots els contenidors |
| `docker start prova` | Reiniciar un contenidor existent |
| `docker stop prova` | Aturada ordenada |
| `docker rm prova` | Eliminar contenidor aturat |
| `docker image rm ubuntu:22.04` | Eliminar referència a una imatge |
| `docker logs prova` | Sortida estàndard i errors |
| `docker inspect prova` | Metadades i configuració |
| `docker stats` | Consum de recursos |
| `docker exec -it prova bash` | Nou procés dins d'un contenidor actiu |

### Paràmetres de run

| Opció | Significat |
|---|---|
| `-i` | Manté stdin obert |
| `-t` | Assigna pseudoterminal |
| `-d` | Segon pla |
| `--name` | Nom identificable |
| `--rm` | Elimina automàticament quan finalitza |
| `-e` | Variable d'entorn |
| `-p` | Publicació host:contenidor |
| `-P` | Publicació automàtica dels ports exposats |
| `-v` | Muntatge d'emmagatzematge |

Exemple de la pàgina 41, amb sintaxi normalitzada:

```bash
docker run --name static-site -e AUTHOR="Francesc" -d -p 9000:80 seqvence/static-site
```

El port 9000 del host redirigeix al 80 del contenidor. Les opcions de Docker van abans del nom de la imatge. `docker run -d` rep una **imatge**, no l'ID d'un contenidor existent (aclariment de la pàgina 37). Exemple alternatiu de laboratori:

```bash
docker run -d --name web -p 127.0.0.1:8080:80 nginx
curl http://localhost:8080
docker exec -it web sh
docker stop web
docker rm web
```

### Neteja de recursos

`docker system df` permet inspeccionar l'espai ocupat. `docker system prune` elimina recursos no utilitzats (contenidors aturats, xarxes sense ús, imatges penjants i cau segons les opcions); `--all` amplia la neteja a imatges sense contenidors associats. No equival a eliminar tots els recursos. Les ordres massives `docker container kill $(docker container ls -q)` i `docker container rm -f $(docker container ls -aq)` del PDF són destructives: només per a laboratoris prescindibles i després de revisar la llista.

## 5. Xarxes (p. 43–50)

| Driver | Descripció |
|---|---|
| bridge | Xarxa privada local; habitualment usa NAT per a la sortida |
| host | Comparteix l'espai de xarxa del host en entorns compatibles |
| none | Només loopback |

La interfície `docker0` del material té l'adreça 172.17.0.1/16 com a exemple, no com a valor universal. Les xarxes pròpies permeten separar desenvolupament, proves i producció i resoldre noms entre contenidors de la mateixa xarxa.

```bash
docker network ls
docker network create desenvolupament
docker network inspect desenvolupament
docker run -d --name web-xarxa --network desenvolupament nginx
docker run --rm --network desenvolupament alpine wget -qO- http://web-xarxa
```

Exemple de rang específic adaptat de la pàgina 48 (adreça de xarxa normalitzada i gateway separat del rang dinàmic):

```bash
docker network create --subnet 192.168.100.0/24 --ip-range 192.168.100.100/30 --gateway 192.168.100.1 produccion
```

Cal evitar solapaments amb LAN, VPN i altres xarxes Docker. Si no s'indica subnet, el motor tria un rang lliure segons la configuració. A Linux `ip a` permet inspeccionar les interfícies `br-...`.

```bash
docker network connect produccion web-xarxa
docker network disconnect produccion web-xarxa
docker rm -f web-xarxa
docker network rm desenvolupament produccion
```

## 6. Emmagatzematge (p. 51–59)

Les imatges tenen capes compartides; el contenidor incorpora una capa modificable. Els drivers gestionen aquesta estructura (el PDF il·lustra overlay2, AUFS, devicemapper, Btrfs i ZFS a les pàgines 51–53; alguns són històrics). Consultar `docker info` per conèixer el backend real.

**Aclariment important de les pàgines 34 i 59:** aturar un contenidor no elimina la seva capa d'escriptura. Les dades s'hi mantenen fins que s'elimina el contenidor; un contenidor nou no hereta aquests canvis. Els volums permeten conservar dades independentment de la instància.

| Tipus | Gestió | Cas d'ús |
|---|---|---|
| Capa d'escriptura | Contenidor | Fitxers temporals |
| Volum anomenat | Docker | Bases de dades |
| Volum anònim | Docker, nom generat | Dades sense nom explícit |
| Bind mount | Ruta del host | Codi o configuració |
| tmpfs (ampliació) | Memòria | Dades efímeres |

```bash
docker volume create dades
docker run --rm -v dades:/data alpine sh -c 'echo hola > /data/prova.txt'
docker run --rm -v dades:/data alpine cat /data/prova.txt
docker volume inspect dades
```

El segon contenidor pot recuperar el fitxer, tot i que el primer s'ha eliminat. A Linux els volums locals acostumen a estar sota `/var/lib/docker/volumes`; no és recomanable manipular-los directament. Fer còpies de seguretat per mecanismes adequats a l'aplicació.

Exemple de la pàgina 58: servir contingut estàtic del directori actual amb NGINX (adaptació de només lectura):

```bash
mkdir -p web
printf '<h1>Hola Docker</h1>' > web/index.html
docker run -d --name web-volum -p 127.0.0.1:9000:80 -v "$PWD/web:/usr/share/nginx/html:ro" nginx
curl http://localhost:9000
```

El PDF també presenta una imatge LAMP antiga compartint `/web:/var/www/html` entre dos contenidors. El principi és el mateix, però no cal utilitzar una imatge CentOS 6 obsoleta. Les limitacions de Docker Toolbox a Windows i Mac es refereixen a aquell entorn històric.

## 7. Diagnòstic d'errors

| Símptoma | Comprovació | Possible causa |
|---|---|---|
| Contenidor desapareix de `ps` | `docker ps -a`, `docker logs` | Procés principal finalitzat |
| No hi ha accés web | `docker port web`, `docker logs web` | Port incorrecte o servei no preparat |
| Permís denegat | `id`, estat del daemon | Permisos del socket |
| Dades perdudes | `docker inspect` i `docker volume ls` | Contenidor reemplaçat sense volum |
| Nom en ús | `docker ps -a` | Ja existeix un contenidor amb aquest nom |

## 8. Preguntes d'examen resoltes

1. Què diferencia imatge i contenidor? La primera és la plantilla immutable; el segon és una instància amb estat propi.
2. Què fa `-p 9000:80`? Publica el port 80 intern al port 9000 del host.
3. Per què `docker ps` no mostra hello-world després d'executar-lo? Perquè el procés ha finalitzat; es pot veure amb `-a`.
4. Quina diferència hi ha entre exec i run? Exec inicia un procés en una instància activa; run crea una instància nova.
5. Què passa amb un volum anomenat quan s'elimina el contenidor? Normalment es conserva fins que s'elimina explícitament.
6. Per què crear xarxes pròpies? Aïllar grups de serveis i facilitar la resolució de noms.
7. Què és un namespace? Un mecanisme del nucli que aïlla la vista d'un recurs.
8. Què és un cgroup? Un mecanisme de comptabilitat i control de recursos.
9. Per què evitar latest en producció? Perquè el tag pot canviar i dificultar la reproducció.
10. És equivalent un volum a una còpia de seguretat? No: la persistència no protegeix de corrupció, esborrat o pèrdua del disc.

## Referències

- PDF original: `W_DOCKER_DOC00_Docker.pdf` (Francesc Barragán).
- Documentació indicada al material: https://docs.docker.com/
- Les comandes complementàries són exemples didàctics no executats; les versions i disponibilitat d'imatges no s'han verificat en línia.
