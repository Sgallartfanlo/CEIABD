# Docker Swarm


## 1. Serveis i contenidors (p. 3–5)

Una aplicació pot empaquetar el servidor web, la base de dades i la cau en un únic contenidor, o separar-los en contenidors comunicats per xarxa.

| Aspecte | Un contenidor amb tots els serveis | Un contenidor per servei |
|---|---|---|
| Construcció | Un Dockerfile, desplegament inicial senzill | Diverses imatges i configuracions |
| Comunicació | Local | Xarxa entre serveis |
| Escalat | Normalment es replica o amplia el conjunt | Escalat independent per servei |
| Fallades | Més acoblament | Es pot reiniciar un component separat |
| Gestió | Menys elements | Necessita coordinació |

El PDF associa el primer model a escalabilitat vertical i el segon a horitzontal. Matís: també és possible replicar un contenidor monolític si l'arquitectura ho permet, però no escalar-ne cada component independentment. Separar serveis no implica tolerància a fallades automàtica ni converteix necessàriament l'aplicació en microserveis.

## 2. Orquestració (p. 6–8)

Un orquestrador gestiona contenidors en un clúster de màquines com una unitat lògica. Pot oferir xarxes aïllades, reinici de tasques, replicació i distribució de càrrega. Compose facilita desplegar aplicacions multis servei en un motor; Swarm permet orquestrar serveis en diversos motors Docker. El material esmenta també Kubernetes, Mesos i Docker Machine (referència històrica).

Swarm mode està integrat a Docker Engine i es gestiona amb la mateixa CLI. El model és declaratiu: s'indica l'estat desitjat, i els managers intenten fer que l'estat real hi coincideixi. Per exemple, si un servei ha de tenir quatre rèpliques i en perd dues, el scheduler intenta crear-ne dues més en nodes aptes i disponibles.

## 3. Terminologia (p. 9–10)

| Terme | Funció |
|---|---|
| Swarm | Clúster de motors Docker |
| Node | Instància de Docker Engine participant |
| Manager | Manté estat, planifica i administra tasques |
| Worker | Executa tasques assignades |
| Servei | Especificació de la càrrega de treball |
| Tasca | Unitat planificada que executa un contenidor |
| Rèplica | Instància desitjada d'un servei replicat |
| Overlay | Xarxa virtual entre hosts |
| Load balancing | Distribució de connexions entre tasques |
| Stack | Conjunt de serveis i recursos declarats en YAML |

Un manager també pot executar tasques si està disponible per fer-ho. El DNS intern facilita descobrir serveis pel seu nom; el routing mesh permet arribar a ports publicats en nodes del clúster, segons la configuració.

## 4. Arquitectura i requisits (p. 11)

El laboratori del PDF proposa un manager i dos workers. El diagrama de la mateixa pàgina mostra un grup de managers amb consens Raft i un magatzem distribuït d'estat, connectats als workers.

```mermaid
flowchart TD
 C[Client Docker] --> M[Manager]
 M --> W1[Worker 1]
 M --> W2[Worker 2]
 W1 --> T1[Tasca web]
 W2 --> T2[Tasca web]
 W1 <-->|overlay| W2
```

| Port | Protocol | Ús |
|---|---|---|
| 2377 | TCP | Gestió del clúster |
| 7946 | TCP i UDP | Comunicació i descobriment entre nodes |
| 4789 | UDP | Trànsit VXLAN de la xarxa overlay |

Aclariment: el PDF indica TCP i UDP per al 4789; el trànsit VXLAN habitual utilitza UDP. Aquests ports han d'estar accessibles entre nodes autoritzats, no exposats indiscriminadament a Internet. El requisit Docker 1.12 és històric; s'han d'utilitzar versions compatibles i mantingudes.

## 5. Laboratori: crear el clúster (p. 12–13)

Exemple amb adreces fictícies d'una xarxa privada: manager 192.168.56.10, workers .11 i .12. Substitueix-les per les adreces reals. Docker ha d'estar instal·lat als tres equips.

Al manager:

```bash
docker swarm init --advertise-addr 192.168.56.10
docker swarm join-token worker
```

Copia l'ordre generada i executa-la als dos workers:

```bash
docker swarm join --token TOKEN_WORKER 192.168.56.10:2377
```

El token és sensible; no el publiquis. La variant del PDF `docker swarm init --advertise-addr enp0s3` selecciona una interfície si hi ha més d'una. El primer node ja es converteix en manager amb init. Per incorporar managers addicionals es genera la comanda amb `docker swarm join-token manager`.

Comprovacions al manager:

```bash
docker info
docker node ls
```

Revisa STATUS (Ready), AVAILABILITY (Active) i MANAGER STATUS (Leader o Reachable per a managers). Amb un únic manager, la seva caiguda impedeix noves decisions de control; les tasques existents poden continuar. Amb tres managers i consens Raft, es pot tolerar la pèrdua d'un manager. Cal majoria de managers per mantenir el quòrum.

## 6. Serveis i escalat (ampliació)

```bash
docker network create --driver overlay xarxa-web
docker service create --name web --replicas 3 --network xarxa-web --publish published=8080,target=80 nginx
docker service ls
docker service ps web
docker service scale web=5
docker service inspect --pretty web
```

Un servei replicat manté el nombre declarat de tasques; un servei global intenta executar una tasca a cada node elegible. Escalar no garanteix repartir les tasques exactament per igual: depèn dels recursos i restriccions.

Prova de recuperació en un laboratori, des del manager:

```bash
docker node update --availability drain worker1
docker service ps web
docker node update --availability active worker1
```

Drain impedeix assignar noves tasques al node i provoca la reubicació de les tasques de servei quan és possible. Utilitza el nom real del worker.

## 7. Docker Stacks (p. 14–16)

Un stack declara diversos serveis, xarxes, volums i secrets en YAML. El format s'assembla al de Compose. La comanda `docker stack deploy` s'executa en un manager i distribueix la configuració al clúster.

### Exemple del professor normalitzat

La pàgina 15 mostra NGINX i BusyBox, amb tres rèpliques de BusyBox que escriuen un missatge cada deu segons. S'ha corregit la indentació del text extret i s'ha unificat el nom del stack a `demo` (la pàgina 16 utilitza `simple`).

```yaml
version: '3'
services:
  web:
    image: nginx
    ports:
      - '8081:80' # ampliació per provar el servei
  busybox:
    image: radial/busyboxplus:curl
    command: /bin/sh -c "while true; do echo Hello!; sleep 10; done"
    deploy:
      replicas: 3
```

Desa'l com `sample.yaml`:

```bash
docker stack deploy -c sample.yaml demo
docker stack ls
docker stack services demo
docker stack ps demo
docker service logs demo_busybox
docker service scale demo_busybox=1
```

La reducció de tres a una rèplica modifica el nombre de tasques, no el nombre de màquines físiques. El nom del servei és habitualment `stack_servei`. Si tornes a desplegar el YAML original, el valor declarat pot tornar a tres rèpliques; actualitza també el fitxer si vols conservar el canvi.

## 8. Persistència, actualitzacions i seguretat (ampliació)

- Un volum local d'un node no replica dades automàticament a altres nodes. Per a bases de dades cal dissenyar persistència compartida o replicació pròpia i còpies de seguretat.
- Les imatges dels serveis han d'estar accessibles des dels nodes que les executaran. Si es construeixen localment, publicar-les al registre adequat abans de desplegar.
- Swarm secrets permet distribuir secrets als serveis autoritzats; evita incloure credencials en YAML o imatges.
- Les actualitzacions graduals substitueixen tasques segons la política configurada. Comprovar salut abans de continuar un desplegament.

## 9. Neteja del laboratori

```bash
docker stack rm demo
docker service rm web
docker network rm xarxa-web
```

Espera que desapareguin les tasques abans d'eliminar la xarxa. Per desmuntar el clúster, executa `docker swarm leave` als workers i, només quan ja no calgui el clúster, `docker swarm leave --force` al darrer manager. No fer-ho en producció sense un pla de migració.

## 10. Preguntes resoltes

1. Què diferencia servei i tasca? El servei és la declaració; la tasca n'és una unitat d'execució.
2. Què fa el manager? Manté l'estat desitjat i planifica tasques.
3. Quina xarxa permet comunicar contenidors de diferents hosts? Overlay.
4. Què fa `docker service scale web=4`? Declara quatre rèpliques del servei web.
5. Què passa si cau un worker? El manager intenta reubicar tasques si té quòrum i capacitat disponible.
6. Quina diferència hi ha entre Compose i stack? Compose gestiona una aplicació en un motor; stack desplega serveis Swarm.
7. Tres nodes amb un manager garanteixen alta disponibilitat del pla de control? No, calen managers suficients per tolerar fallades mantenint majoria.
8. Les rèpliques d'un servei repliquen automàticament el volum local? No.

## Referències

PDF `W_DOCKER_DOC04_DockerSwarm.pdf`; https://docs.docker.com/engine/swarm/ i https://docs.docker.com/engine/swarm/swarm-tutorial/ (enllaços del material). Exemples de laboratori no executats; les imatges antigues poden requerir substitució.
