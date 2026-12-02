# BigData

**Mòdul:** M5074 — Sistemes de BigData  
> Apunts d’estudi amb síntesi, exemples complementaris i contingut textual del PDF reorganitzat per pàgines. Les dades numèriques i les previsions històriques del material no s’han actualitzat.

## Fonaments del BigData

Big Data es refereix a dades i processos que superen les capacitats pràctiques de les eines convencionals en un context determinat. No existeix una mida universal a partir de la qual un fitxer es converteixi en Big Data. Importen també la freqüència, la complexitat i els objectius.

| V | Pregunta | Exemple |
|---|---|---|
| Volum | Quanta informació? | Historial de logs |
| Velocitat | A quin ritme arriba i cal processar-la? | Sensors IoT |
| Varietat | Quins formats? | CSV, JSON, vídeo |
| Veracitat | És fiable? | Mesures incorrectes |
| Valor | Quina decisió millora? | Detectar incidències |
| Variabilitat | Canvien patrons o significats? | Demanda estacional |
| Visualització | Com es comunica? | Quadre de comandament |

### Arquitectura i cicle de vida

```mermaid
flowchart LR
 A[Fonts] --> B[Ingesta]
 B --> C[Persistència]
 C --> D[Processament]
 D --> E[Visualització]
 E --> F[Decisió]
```

La ingesta incorpora les dades, la persistència les conserva, el processament les transforma i la visualització en facilita la interpretació. El processament batch treballa per lots; el streaming tracta fluxos a mesura que arriben. El processament distribuït divideix la feina entre nodes, l'escalabilitat horitzontal afegeix màquines, la tolerància a fallades permet recuperar feina i la localitat intenta reduir transferències de dades.

### Exemple complementari: logs de servidors

Suposem 100 servidors que generen 1 MB de logs per minut cadascun: 100 MB/min, 6 GB/h i 144 GB/dia en unitats decimals. Un sistema pot capturar els logs, desar-los, calcular errors per servei i mostrar alertes. Amb rèpliques o còpies, l'espai necessari augmenta. El valor no és el nombre de logs sinó poder detectar i resoldre incidències.

## Repàs actiu

- Quines són les cinc V principals? Volum, velocitat, varietat, veracitat i valor.
- Què és la localitat? Processar les dades a prop d'on estan emmagatzemades.
- Què diferencia batch i streaming? Processament per lots o de fluxos continuats.
- Què és tolerància a fallades? Continuar o recuperar el servei davant de fallades parcials.


---

## Desenvolupament extens del material original

Aquesta part conserva el contingut textual de la font per facilitar el repàs detallat; els exemples de la síntesi anterior són ampliacions didàctiques.


## Pàgina 2 del PDF

### Objectius

- Introducció al Bigdata

- Definicions

- V’s del Bigdata

- Fases del cicle de vida de les dades

- Evolució


## Pàgina 3 del PDF

### Evolució de les BD. El BigData

### EL BIGDATA

### S’anomena Big Data, dades massives o

### macrodades, als conjunts d' informació el

### volum de les quals sobrepassa les

### capacitats de les eines convencionals de

### processament de dades.

### També es refereix a la recopilació de totes

### aquestes dades i la nostra capacitat d'utilitzar-

### les al nostre favor en una àmplia gamma

### d'àrees, des dels negocis fins a la política.


## Pàgina 4 del PDF

### Bigdata (Definició)

Bernard Marr, autor, influencer y líder de opinión en

negocios y tecnología dice:

"La idea básica detrás de la frase 'Big Data' es que todo lo que hacemos deja cada vez más un rastro digital (o datos) que nosotros (y otros) podemos usar y analizar para volvernos más inteligentes. Las fuerzas impulsoras de este nuevo y valiente mundo son el acceso a volúmenes cada vez mayores de datos y nuestra capacidad tecnológica cada vez mayor para extraer de esos datos información comercial”.

Fuente: Big Data: Using SMART Big Data, Analytics and

Metrics To Make Better Decisions and Improve

Performance(se abre en una nueva pestaña), de

Bernard Marr, 2015

La empresa de tecnología informática y software Oracle, afirma: "En pocas palabras, big data son conjuntos de datos más grandes y complejos, especialmente provenientes de nuevas fuentes de datos. Estos conjuntos de datos son tan voluminosos que el software de procesamiento de datos tradicional simplemente no puede gestionarlos. Pero estos volúmenes masivos de datos pueden utilizarse para resolver problemas empresariales que antes no se habrían podido resolver".

Fuente: Oracle

"Big Data son activos de información de gran volumen,

alta velocidad y/o gran variedad que exigen formas de

procesamiento de información innovadoras y rentables

que permitan una mejor comprensión, toma de decisiones

y automatización de procesos".

Fuente: Gartner


## Pàgina 5 del PDF

### Bigdata


## Pàgina 6 del PDF

### 5 V’s del Bigdata

- Volum: Grans quantitats de dades a tractar. Ordres de magnitud de Petabyte – Zettabyte,...

- Varietat: Dades estructurades, no  estructurades, textos, imatges, etc...

- Velocitat: Quantitat de temps que invertim en el processat de les dades. Terme important i a tenir en compte

- Veracitat: Fiabilitat de la informació que obtenim.

- Valor: Convertir les dades en brut en informació útil. De tot el que fem hem d'aconseguir-ne un valor.

### Podem afegir altres com:

- Variabilitat: Capacitat de les dades de canviar constantment. El significat d’una paraula pot variar depenent del context en el qual ens trobem.

- Visualització: Cal un mecanisme de facilitat de lectura i comprensió d'aquestes

What is big data? More than volume, velocity and variety - IBM Developer


## Pàgina 7 del PDF

### BigData: Conceptes bàsics

Processament distribuït

Les dades es processen en diferents

màquines (nodes) aconseguint millorar

la velocitat. No treballar amb un sol

fitxer, sinó dividir les dades en diferents

màquines i que aquestes processin la

seva parcel·la de dades.

Escalabilitat horitzontal

Els sistemes creixen molt ràpid. Per

tant necessitem sistemes que ens

permetin afegir nous nodes i no afegir

nou HW a les màquines existents.

Amb això aconseguirem que mitjançant

hardware economic puguem realitzar la

feina sense necessitat de fer grans

inversions.

Tolerància a fallades

Cal que la infraestructura sigui

tolerant a fallades. Si un node cau, el

sistema ha de seguir funcionant i

redistribuir la feina de les màquines

que han caigut.

Si una màquina cau no cau tot el

sistema i poder seguir processant les

dades encara que en més temps.

Localitat de les dades

Cada node/màquina treballarà amb les

dades que tingui més a prop. Així

aconseguim evitar colls d'ampolla i

minimitzar latències.


## Pàgina 8 del PDF

### BigData: 4 fases del Cicle de vida

1) Ingesta:

Les dades procedents d'una font externa (web,

BBDD,..) entren en el nostre sistema per

començar a treballar amb elles.

Per exemple un procés nocturn que reculli les

dades de la BBDD i les tracti

o un procés en streaming que vagi agafant

tweets o dades IoT.

2) Persistència:

Cal guardar les dades i emmagatzemar-

les en el nostre sistema. Normalment en

una BD relacional o no relacional.

D’alguna manera les estructurem com

volem.

3) Processament:

Fase en la que processem i analitzem

les dades realitzant operacions per tal

d'aconseguir valor.

4) Visualització:

Mostrar gràficament o d'una forma

amigable els resultats

obtinguts per aquelles persones

que n'extrauran conclusions.


## Pàgina 9 del PDF

### BigData: Casos d’ús

Processament de logs: Anàlisi de grans quantitats de

dades desestructurades que es converteixen en

valor. Per exemple, dades dels consums energètics

d'una vivenda, processament de logs de servidors

per trobar colls d'ampolla, a on hi ha més

errors, etc...

Sistemes de recomanació: Recomanació de

productes gracies a l'anàlisi de les preferències i

perfils d'altres usuaris

Cercadors web: Cerca i ordenació de milions

de pàgines d’acord amb unes paraules clau.

Salut: Processament d'anàlisi clínics,

ADN, hàbits alimentaris I ajuda a

comprendre malalties. Si controlem

que certs pacients amb els següents

hàbits i han tingut certes malalties

podem treuen conclusions.

Esport: Estudiar i analitzar

estadísticament i vídeos per treure

patrons típics de joc, analitzar rivals,

etc...

Món Financer: Quan comprar,

vendre, anàlisi de mercat,

Etc ...


## Pàgina 10 del PDF

### Evolució de les dades

- En el 2013 hi havia 4,4 zettabytes en el mon i es

### preveu que en el 2023 hi hagi més de 50 zettabytes.

- El creixement de les dades són exponencials. En el

### 2023 cada ser humà crearà 2 MB d'informació

### cada segon.

- Facebook:

- Agost 2015 1 bilió d'usuaris actius

- Juny 2017 1'32 bilions d'usuaris actius cada dia.

- Cada minut s'envien 31,25 milions de missatges i es

### visualitzen 2.77 milions de vídeos.

- A Youtube es pugen 300 hores de vídeos diaris.

Actualment menys del 0,5% de les dades s'estan analitzant.


## Pàgina 11 del PDF

### BigData: Cas real


## Pàgina 12 del PDF

### BigData: Cas real


## Pàgina 13 del PDF

### BIBLIOGRAFIA I WEBGRAFIA

- Batini, C.; Ceri, S.; Navathe, S.B. (1992). Conceptual Database Design: An Entity-Relationship Approach.

Reading, Massachusetts: Addison Wesley.

- Teorey, T.J. (1999). Database Modeling & Design. The Fundamental Principles (3a ed.). San Francisco: Morgan

Kaufmann Publishers, Inc.

- Nuestro mundo digital y Big Data, un curso gratuito en línea ofrecido por Future of Tech de CompTIA

- ¿Qué tamaño tiene un petabyte, un exabyte o un yottabyte? ¿Cuál es el byte más grande?, un blog de ZME

Science y escrito por Tibi Puiu para aprender todas las unidades de datos, desde el diminuto byte hasta el

gigantesco yottabyte

- Big Data in Practice, un blog de Bernard Marr para aprender sobre las 10 áreas principales en las que se utiliza

big data

---

*Font: material docent indicat a la capçalera. Adaptació per a estudi personal.*
