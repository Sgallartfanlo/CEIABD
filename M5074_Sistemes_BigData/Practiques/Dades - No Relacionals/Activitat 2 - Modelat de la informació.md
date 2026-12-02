# Activitat 2: Modelat de la informació

**Mòdul:** M5074 – Sistemes de BigData · **Curs:** 2026/2027  

> Guia ampliada i transcripció del contingut textual de la pràctica. Les captures originals no s’incrusten; els resultats llegibles es recullen a la guia. Les ampliacions són explicatives i no representen una nova execució.


## Guia de la pràctica

Es resolen els exercicis 1 i 3. L'exercici 2 és una alternativa proposada per l'enunciat i no està resolta en el PDF. El criteri principal és dissenyar a partir de les consultes, no traslladar automàticament les taules SQL a col·leccions.

### 1. Model escolar

El diagrama de la pàgina 3 relaciona alumnat, cursos, docents i adreces. Les captures de les pàgines 4–7 mostren tres variants: cursos incrustats en alumnes, cursos incrustats en docents i model híbrid. Els JSON següents són reconstruccions didàctiques de l'estructura, no transcripcions literals dels valors personals de les captures.

```json
{"_id":1,"nombre":"Marc","apellidos":"Garcia","direccion":{"calle":"Carrer Major","numero":15},"cursos":[{"id_curso":101,"nombre":"Big Data","duracion":120,"aula":"Aula 3","fecha_matricula":"2026-09-15"}]}
```

```json
{"_id":201,"nombre":"Laura","direccion":{"calle":"Carrer Balmes","numero":42}}
```

```json
{"_id":101,"nombre":"Big Data","duracion":120,"aula":"Aula 3","id_docente":201}
```

En el model híbrid, l'alumne conserva la relació de matrícula però les dades del curs es mantenen centralitzades:

```json
{"_id":1,"nombre":"Marc","matriculas":[{"id_curso":101,"fecha":"2026-09-15"},{"id_curso":102,"fecha":"2026-09-20"}]}
```

```mermaid
flowchart LR
 A[Alumnes] -->|Matricules| C[Cursos]
 C -->|id_docente| D[Docents]
```

Una consulta complementària per obtenir els cursos complets podria fer servir `$lookup`:

```javascript
db.alumnes.aggregate([
  {$match:{_id:1}},
  {$lookup:{from:"cursos",localField:"matriculas.id_curso",foreignField:"_id",as:"detall_cursos"}}
])
```

### 3. Model energètic

El patró Extended Reference copia el barri a cada registre diari; Bucket agrupa les mesures horàries d'un habitatge; Computed conserva els totals diaris i els totals per barri. Exemples reconstruïts segons les captures de les pàgines 11–13:

```json
{"_id":"cliente_001","direccion":{"ciudad":"Elche","barrio":"Carrús"}}
```

```json
{"_id":"cliente_001_2022-10-26","propietario_id":"cliente_001","barrio":"Carrús","fecha":"2022-10-26","medidas":[{"hora":13,"consumo":11,"generado":6,"necesidad_red":5}],"totales":{"consumo":11,"generado":6,"necesidad_red":5}}
```

```json
{"_id":"Carrus_2022-10-26","barrio":"Carrús","fecha":"2022-10-26","totales":{"consumo":1500,"generado":1800,"necesidad_red":250,"excedente_neto":300}}
```

L'excedent net de l'exemple és 1.800 − 1.500 = 300 kWh. L'energia consumida de la xarxa no és necessàriament igual al dèficit net diari, ja que depèn del moment de consum i generació. Cal actualitzar els totals quan es corregeixen mesures i evitar comptar dues vegades el mateix registre. Com a millora complementària, un índex sobre `{barrio:1,fecha:1}` permet recuperar els totals diaris.


## Desenvolupament original per pàgines

Es conserva l’ordre dels exercicis i les explicacions de la font. Les comandes llargues poden aparèixer repartides entre pàgines; no s’han inventat sortides de les captures.


### Pàgina 3 del PDF


Activitat 2: Modelat de la informació
1.(5p) Transforma el següent model entitat-relació a un model documental, tenint en
compte que l’aplicació s’encarregarà de mostrar la informació de l’alumnat  i els cursos en
els que està matriculat. Entrega un document JSON per cada col·lecció amb un document
a mode d’exemple:
Model entitat relació escolar
Col·lecció alumnes


### Pàgina 4 del PDF


S'incrusten els cursos dins de cada alumne perquè l'aplicació està orientada a consultar
quins cursos està realitzant. D'aquesta manera, podem obtenir tota la informació amb
una sola consulta, sense necessitat de fer unions entre col·leccions.
La data de matrícula s'inclou dins de cada curs perquè és un atribut de la relació
MATRICULAR, no de l'alumne ni del curs per separat.


### Pàgina 5 del PDF


Col·lecció docents:
Col·lecció cursos:
La col·lecció cursos permet conservar la informació de cada curs de forma independent i
relacionar-la amb el docent que l'imparteix mitjançant el camp id_docente.


### Pàgina 6 del PDF


Així, mantenim les entitats principals i prioritzem l'accés als cursos matriculats des de la
col·lecció alumnes.
Cal tenir en compte que, en aquesta proposta, algunes dades dels cursos queden
duplicades, de manera que s'haurien d'actualitzar en tots els documents afectats si es
modifiquen.
Què canviaria si ens interessés el punt de vista del docent i els cursos que imparteix?
En aquest cas, canviaríem l'estructura del model documental per prioritzar les consultes
dels docents.
La col·lecció principal seria docents i cada docent tindria incrustat un array amb els cursos
que imparteix.


### Pàgina 7 del PDF


Si l'aplicació estigués orientada a mostrar la informació dels docents i els cursos que
imparteixen, incrustaríem els cursos dins de cada document de la col·lecció docents. Això
permetria consultar directament tots els cursos d'un docent sense haver de consultar
diferents col·leccions.
I si la nostra aplicació hagués de donar-li cabuda a tots dos casos, quina solució
proposes?
Si l'aplicació hagués de contemplar tant el punt de vista dels alumnes com el dels docents,
proposaria un model documental híbrid basat en tres col·leccions: alumnes, docents i
cursos. Les relacions es representarien mitjançant referències als identificadors dels
documents corresponents.
Aquesta estructura permetria consultar els cursos matriculats per un alumne i els cursos
impartits per un docent, mantenint la informació dels cursos centralitzada i reduint la
duplicació de dades. Com a inconvenient, algunes consultes necessitarien relacionar
informació de diverses col·leccions.


### Pàgina 8 del PDF


En aquest model, la col·lecció alumnes només emmagatzema els identificadors dels
cursos i les dates de matrícula. La informació completa dels cursos es manté a la col·lecció
cursos, evitant així la duplicació de dades.
Del dos següents exercicis escull un:
2.(5p) Defineix el model de dades necessari per modelar una aplicació de captura de dades
que ha de permetre que les persones amb problemes de parla es puguin comunicar
(ictus, disfasia,…): Aquesta APP mitjançant la intel·ligència artificial permetrà als que
tinguin dificultats fer-se entendre amb el seu interlocutor de manera simultània i narrant
la traducció en veu alta per facilitar l’enteniment. Les dades que recollirem dels usuaris
ens permetran entrenar un model d’IA que permetrà fer aquesta narració.
a.Has de tenir en compte la gestió dels usuaris, els quals poden ser els usuaris finals
(clients), els tècnics d'assistència (tècnics), així com els usuaris administradors de
l'aplicació.
b.Dels clients, a més del nom complet, sexe i la data de naixement, registrarem la seva
malaltia (pot tenir subcategories), així com la seva patologia/disfonia (amb una
descripció?), i altres dades que consideris oportunes.
c.Un client pot gravar moltes mostres d'àudios, i a més de l'àudio (el qual
emmagatzemarem en un sistema extern i del qual a la nostra base de dades NoSQL
emmagatzemarem la seva ruta/id), guardarem la data de la gravació, usuari, text,
categoria/tag, ¿estat d'ànim del client?, ¿velocitat de gravació? ... (aquí haureu de
pensar en totes les dades que necessitem per a un millor etiquetatge de les dades). A
més, en tot moment, necessitem saber quants àudios ha gravat un client, així com la
categoria de l'últim àudio gravat i l'última vegada que va entrar al sistema.
d. Els textos de gravació (sylabus) poden estar predefinits, de manera que des de
l'administrador o el tècnic es doni d'alta, o que cada client/tècnic els insereixi en el
moment de gravar l'àudio. Tots els textos s'agruparan per categoria/tag, i cada
text/frase, pot tenir un número d'ordre, així com un estat d'ànim. Pot ser útil
emmagatzemar la quantitat d'àudios ja emmagatzemats, així com quants usuaris
diferents han gravat aquests textos.
e. Els llistats que després necessitarem per recuperar les dades són:
- Clients d'una determinada malaltia/patologia, poden segmentar per rangs
d'edat i sexe.
- Clients amb dades d'identificació, així com quantitat d' àudios gravats, última
categoria, data d'accés, etc...
- Àudios i dades de les mostres d'un determinat client.
- Àudios i dades de les mostres d'una determinada malaltia.


### Pàgina 9 del PDF


- Àudios i dades de les mostres d'una determinada patologia.
- Textos predefinits d'una categoria assignats a un client.
Recorda: Per després realitzar bons model d'IA, les dades en la seva majoria haurien de ser
numèriques. Les dades categòriques serveixen per matisar i/o filtrar les dades, i si són un
conjunt tancat, després es poden codificar com a números, per exemple mitjançant el
patró One Hot Encoding. Per això:
- (0.5p) Defineix la càrrega del model.
- (1.5p) Crea diferents col·leccions/documents JSON amb dades de mostra.
- (1p) Defineix validadors per a cadascuna de les col·leccions que necessitis.
3. (5p) El nostre ajuntament està dissenyant un pla energètic per fomentar la instal·lació
de plaques solars. Aquells habitatges que se situïn en barris que generin més energia
de la que consumeixen rebran un bonus econòmic per l’excés d’energia
La nostra base de dades emmagatzema, per cada habitatge, quanta energia produeix
per hora (en kW), quanta consumeix i quanta necessita consumir de la xarxa elèctrica.
Una dada d'una mostra d’energia seria:
energia.json
{
"_id": ObjectId("6316fc1597eb703de2add36e"),
"propietario_id": ObjectId("6317048697eb703de2add36f"),
"date": ISODate("2022-10-26T13:01:00.000Z"),
"kW hora": {
"consumo": 11,
"generado": 6,
"necesidad-red": 5


```text
  }
}
```


i les dades d’un propietari seria:
cliente.json
{
"_id": ObjectId("6317048697eb703de2add36f"),
"nombre": "Francesc Barragan",
"direccion": {


### Pàgina 10 del PDF


"calle": "Secreta",
"numero": "123",
"ciudad": "Elche",
"barrio": "Carrús",
"provincia": "Alicante",
"cp": "03206"


```text
  }
}
```


Refactoriza el document/col·lecció aplicant els patrons que consideris necessaris,
explicant cadascun dels patrons que hagis utilitzat, amb l’objectiu de recuperar per cada
dia, les mesures acumulades per un determinat barri.
Anàlisi i patrons utilitzats
Per optimitzar el model de dades energètiques i facilitar la recuperació de les mesures
acumulades per dia i barri, s'han aplicat tres patrons de disseny documental de
MongoDB.
Extended Reference Pattern: consisteix a incorporar el camp barrio als documents
energètics. D'aquesta manera, podem identificar directament el barri al qual pertany
cada habitatge sense haver de consultar la col·lecció de propietaris.
Bucket Pattern: consisteix a agrupar les mesures horàries d'un mateix habitatge en un
únic document diari, utilitzant un array de mesures. Així reduïm el nombre de
documents i organitzem les dades per períodes de temps.
Computed Pattern: consisteix a calcular i emmagatzemar els totals energètics diaris per
evitar haver de realitzar les mateixes operacions de suma en cada consulta.
Amb aquests patrons, el model permet consultar de manera més eficient el consum, la
generació i la necessitat d'energia de la xarxa elèctrica d'un barri determinat.
Col·lecció cliente


### Pàgina 11 del PDF


Col·lecció energia_diaria


### Pàgina 12 del PDF


La col·lecció energia_diaria agrupa les mesures horàries d'un habitatge en un únic
document diari. També incorpora el barri del propietari i els totals acumulats de
consum, generació i necessitat de la xarxa elèctrica.
Aquesta estructura aplica els patrons Extended Reference, Bucket i Computed, facilitant
l'organització de les mesures energètiques i reduint el nombre de documents.
Col·lecció energia_barri_diaria


### Pàgina 13 del PDF


La col·lecció energia_barri_diaria emmagatzema els totals acumulats de tots els habitatges d'un
barri durant un dia determinat.
Aquesta col·lecció aplica el Computed Pattern i permet recuperar directament el consum,
l'energia generada i la necessitat de la xarxa elèctrica.
En aquest exemple, el barri de Carrús genera 1.800 kWh i consumeix 1.500 kWh, obtenint un
excedent net de 300 kWh.
Conclusió
En aquesta activitat hem treballat el modelat de dades en bases de dades NoSQL, concretament
amb MongoDB, i hem vist com adaptar l'estructura dels documents segons les necessitats de
cada aplicació.
En el primer exercici hem transformat un model entitat-relació en un model documental,
utilitzant documents incrustats i referències per representar les relacions entre alumnes, cursos i
docents.
En el tercer exercici hem aplicat els patrons Extended Reference, Bucket i Computed per
optimitzar l'emmagatzematge i la recuperació de dades energètiques. Això ens ha permès
plantejar una estructura que facilita el càlcul dels totals diaris de consum i generació per barri.
En conclusió, aquesta activitat ens ha ajudat a entendre que el disseny d'una base de dades
NoSQL depèn de les consultes que volem realitzar i que una bona estructura documental pot
millorar el rendiment, reduir operacions innecessàries i facilitar el manteniment de les dades.

