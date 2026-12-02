# Ciència de dades i metodologies

**Mòdul:** M5074 — Sistemes de BigData  
> Apunts d’estudi amb síntesi, exemples complementaris i contingut textual del PDF reorganitzat per pàgines. Les dades numèriques i les previsions històriques del material no s’han actualitzat.

## Conceptes fonamentals

La ciència de dades combina coneixement del domini, mètode científic, estadística, programació i comunicació. L'objectiu no és simplement entrenar un model, sinó obtenir informació útil i contrastable. Una metodologia proporciona un marc repetible independent de l'eina escollida.

### Els cinc per què

El cas del cotxe mostra la diferència entre símptoma i causa: no arrenca → bateria descarregada → alternador inoperatiu → corretja trencada → vida útil superada → manteniment no realitzat. El nombre cinc és orientatiu. En un projecte real cal validar cada relació causal i considerar causes alternatives.

### Metodologies clàssiques

| Metodologia | Fases | Enfocament |
|---|---|---|
| CRISP-DM | Negoci, dades, preparació, modelatge, avaluació, implementació | Projecte complet i negoci |
| KDD | Selecció, preprocessament, transformació, mineria, interpretació i avaluació | Descoberta de coneixement |
| SEMMA | Sample, Explore, Modify, Model, Assess | Preparació i modelatge |

Totes permeten iteracions. Si el model no compleix l'objectiu, es pot tornar a preparar les dades o reformular el problema.

### Els sis passos del curs

| Pas | Tasca | Resultat esperat |
|---|---|---|
| 1. Comprensió del negoci | Definir problema, hipòtesis i objectiu | Requisits i criteris d'èxit |
| 2. Homologació i preparació | Obtenir, combinar i netejar dades | Conjunt coherent |
| 3. Representació i transformació | Estadística, exploració, codificació | Variables aptes per analitzar |
| 4. Visualització i presentació | Explicar patrons i hipòtesis | Comunicació útil |
| 5. Entrenament de models | Aprendre relacions i avaluar | Model validat |
| 6. Implementació | Integrar, mantenir i supervisar | Servei en producció |

```mermaid
flowchart TD
 A[Negoci] --> B[Preparació]
 B --> C[Transformació]
 C --> D[Visualització]
 D --> E[Models]
 E --> F[Implementació]
 E --> B
 F --> A
```

### Exemple resolt: predicció de demanda

1. Definir la necessitat: reduir ruptures d'estoc.
2. Recollir vendes, inventari i dates; detectar valors absents i duplicats.
3. Crear variables com el dia de la setmana i estudiar la distribució de vendes.
4. Mostrar tendències i estacionalitat.
5. Entrenar un model supervisat que prediu unitats futures i avaluar-lo amb dades no utilitzades en l'entrenament.
6. Integrar la predicció en la planificació de compres i comprovar si el rendiment es manté.

### Estadística i aprenentatge automàtic

Per a les observacions 2, 4, 4, 10: N=4, mitjana=5, mediana=4, moda=4, mínim=2, màxim=10. La mitjana és més sensible a valors extrems. Els gràfics complementen els resums numèrics perquè dues distribucions diferents poden tenir estadístiques similars.

L'aprenentatge supervisat utilitza exemples amb objectiu conegut (classificació o regressió). El no supervisat busca estructures en dades sense etiqueta (agrupament). No es pot afirmar que un sigui sempre més precís que l'altre, perquè resolen tasques diferents. La tokenització representa el text mitjançant unitats que es poden codificar numèricament; no implica que totes les variables hagin de limitar-se a 0 i 1.

### Rols

L'analista comunica patrons; el científic formula hipòtesis i entrena models; l'enginyer construeix canalitzacions i infraestructura. Les responsabilitats se solapen segons l'equip.

## Repàs actiu

- Quina metodologia comença explícitament pel negoci? CRISP-DM.
- Què significa SEMMA? Sample, Explore, Modify, Model, Assess.
- Per què netejar abans de modelar? Els errors i inconsistències poden distorsionar els resultats.
- Què diferencia supervisat i no supervisat? La disponibilitat d'una variable objectiu etiquetada.
- Acaba el projecte quan s'entrena el model? No, cal implementar-lo, monitorar-lo i mantenir-lo.


---

## Desenvolupament extens del material original

Aquesta part conserva el contingut textual de la font per facilitar el repàs detallat; els exemples de la síntesi anterior són ampliacions didàctiques.


## Pàgina 2 del PDF

### Objectius

- Definir la ciència de dades i entendre com es connecten ciència, tecnologia i dades

- Diferenciar l'anàlisi de dades i la ciència de dades

- Conèixer les metodologies clàssiques: CRISP-DM, KDD i SEMMA

- Aplicar els 6 passos de la metodologia de ciència de dades del curs

- Identificar aplicacions reals i els rols de l'equip de projectes


## Pàgina 3 del PDF

### Definició de la ciència de dades

Definició

La comprensió del món a través de l'anàlisi científica de les dades digitals. Combina el mètode científic, les matemàtiques i l'estadística, la programació especialitzada, l'anàlisi avançada, la intel·ligència artificial i la narració per descobrir informació empresarial oculta en les dades.

- Objectiu: extreure valor de les dades en totes les seves formes

- Procés científic repetible: des de la recollida i neteja fins a l'aprenentatge automàtic i la visualització

- Curiositat: els científics de dades comencen sempre plantejant preguntes que comencen amb "per què?"


## Pàgina 4 del PDF

### Els 5 Per què

Tècnica de resolució de problemes: es pregunta "per què?" cinc vegades seguides per arribar a la causa arrel. Cada resposta guia la següent pregunta.

1r Per què?

Per què no arranca el cotxe?

S'ha quedat sense bateria

2n Per què?

Per què m'he quedat sense

bateria?

L'alternador no funciona

3r Per què?

Per què no funciona

l'alternador?

La corretja està trencada

4t Per què?

Per què està trencada la

corretja?

Ha superat la seva vida útil

5è Per què?

Per què no s'ha canviat la

corretja?

No s'ha fet el manteniment

recomanat

Causa arrel: cal seguir el pla de manteniment recomanat per evitar avaries futures.


## Pàgina 5 del PDF

### Ciència, tecnologia i dades connectades

Ciència

Coneixements matemàtics: àlgebra lineal,

estadística, teoria de la probabilitat, per

resoldre problemes científics.

Tecnologia

Intel·ligència empresarial, mineria de dades,

big data, anàlisi predictiva, aprenentatge

automàtic.

Dades

L'estat actual del món: dades estructurades

(conjunts de dades, bases de dades) i no

estructurades (vídeos, blogs, imatges,

música).

Aquestes tres àrees estan vinculades des dels primers dies de la ciència, als segles XIV i XV, i continuen evolucionant conjuntament.


## Pàgina 6 del PDF

### Anàlisi de dades vs. ciència de dades

Objectiu comú: traduir l'anàlisi de dades en intel·ligència empresarial. La diferència és la tècnica utilitzada.

Analista de dades

Recopila i examina grans conjunts de dades per identificar tendències, previsions i visualitzacions que narrin una història convincent mitjançant informació processable, ajudant les empreses a prendre decisions.

Científic de dades

Dissenya i crea nous processos per al modelatge de dades. Empra algoritmes, anàlisi predictiva i estadística, i té habilitats tècniques per organitzar dades no estructurades i crear metodologies pròpies de predicció.


## Pàgina 7 del PDF

### Què és una metodologia?

Definició

Estratègia general que guia les activitats dins d'un procés. No depèn de tecnologies ni eines concretes: brinda un marc sobre com procedir per obtenir respostes o resultats.

Les tres metodologies clàssiques de ciència de dades àmpliament adoptades:

CRISP-DM

Procés estàndard intersectorial per a la mineria

de dades

KDD

Extracció de coneixements en bases de dades

SEMMA

Sample, Explore, Modify, Model, Assess


## Pàgina 8 del PDF

### CRISP-DM

Cross-Industry Standard Process for Data Mining

Enfocament flexible i integral, fundat per l'ESPRIT europeu. És iteratiu: les fases es poden repetir per millorar gradualment el resultat.

El que el fa únic és que comença amb la comprensió del negoci: se centra a comprendre els objectius i requisits abans de tocar les dades.

- Comprensió del negoci

- Comprensió de les dades

- Preparació de les dades

- Modelatge

- Avaluació

- Implementació


## Pàgina 9 del PDF

### KDD — Extracció de coneixements en bases de dades

Procés general

Recopilació de dades i el seu refinament metòdic. És iteratiu: es poden integrar noves dades per obtenir resultats més apropiats.

Limitació: no aborda plenament la realitat moderna (arquitectura de big data, consideracions ètiques, diferents rols de l'equip).

- Selecció

- Preprocessament previ

- Transformació

- Mineria de dades

- Interpretació i avaluació


## Pàgina 10 del PDF

### SEMMA

Sample, Explore, Modify, Model, Assess

Desenvolupada per l'Institut SAS, se centra principalment en les tasques de modelatge de projectes de mineria de dades.

És iterativa: la resposta a un conjunt de preguntes sol portar a preguntes més interessants i específiques. Ajuda a resoldre fraus, rotació de clients, màrqueting i anàlisi de riscos.

- Sample: Mostrejar

- Explore: Explorar

- Modify: Modificar

- Model: Modelar

- Assess: Avaluar


## Pàgina 11 del PDF

### Quina metodologia fem servir?

Aquests són els 6 passos de la metodologia de ciència de dades que utilitzarem durant aquest curs:

Comprensió del negoci

Homologació i preparació de dades

Representació i transformació de

dades

Visualització i presentació de dades

Models de dades

Implementar models de dades


## Pàgina 12 del PDF

### Pas 1: Comprensió del negoci

Punt de partida de tot projecte

Abans de qualsevol exploració de dades, l'equip ha de comprendre el problema a resoldre. El patrocinador empresarial planteja el problema (el seu "punt feble") i dona suport al projecte.

- Pensament de disseny: metodologia centrada en l'usuari per sentir-hi empatia i determinar la millor experiència

- Taller de pensament de disseny: definir el problema, objectius, personatges ficticis i requisits de la solució

- Enfocament analític: el científic de dades expressa el problema en termes de tècniques estadístiques i d'aprenentatge automàtic (p. ex.

regressió logística)


## Pàgina 13 del PDF

### Pas 2: Homologació i preparació de dades

Fonts i exploració inicial

Fonts habituals: arxius estàtics (fulls de càlcul), bases de dades, Internet.

Preguntes clau durant l'exploració inicial:

- Quines característiques semblen prometedores?

- Ha revelat noves característiques?

- Ha canviat la hipòtesi inicial?

Preparació: el pas més costós en temps

Les dades reals poden estar incompletes, malmeses, ser massa aleatòries, irrellevants, tenir valors atípics o omesos.

La preparació inclou netejar-les, combinar-les de diverses fonts i assegurar que no hi hagi bretxes. S'utilitzen processos automatitzats per fer-ho ràpid i precís.


## Pàgina 14 del PDF

### Pas 3: Representació i transformació de dades

Estadística descriptiva

Resumeix quantitativament un conjunt de dades, responent "què passa?":

- Número (N) d'observacions

- Mitjana i mediana

- Mode

- Mínim i màxim

- Distribució respecte a la mitjana

Visualitzacions exploratòries

L'estadística sola pot ser enganyosa. Diagrames, gràfics i mapes ajuden a:

- Descobrir distribucions

- Trobar patrons

- Comprendre tendències

Cal validar la qualitat de les dades abans del modelatge predictiu.


## Pàgina 15 del PDF

### Transformació de dades amb aprenentatge automàtic

De dades desordenades a dades ordenades

Els models d'aprenentatge automàtic només comprenen números, no textos ni imatges. El científic de dades transforma les dades no estructurades en 0 i 1.

Exemple: la tokenització desglossa el text en paraules, frases o símbols (tokens) que després es converteixen en números per al processament.

- Eines i llenguatges: com Python, per a anàlisis detallades i visualitzacions complexes

- Normalització: convertir "dades desordenades" en "dades ordenades", aptes per als models


## Pàgina 16 del PDF

### Pas 4: Visualització i presentació de dades

La culminació dels esforços de l'equip

Les visualitzacions ajuden a posar a prova hipòtesis i comprovar suposicions. Les dades han de narrar una història i abordar el problema empresarial que el projecte intenta respondre.

Eficaç

Atractiva

Impactant


## Pàgina 17 del PDF

### Pas 5: Entrenament de models de dades

Model: identifica les dades, atributs i relacions amb altres dades, oferint una vista generalitzada de l'escenari empresarial. Els científics de dades l'entrenen mitjançant l'aprenentatge automàtic.

Aprenentatge supervisat

Aprenentatge no supervisat

Procés

Es proporcionen variables d'entrada i sortida

Només es proporcionen dades d'entrada

Dades d'entrada

Algoritmes entrenats amb dades etiquetades

Algoritmes amb dades no etiquetades

Complexitat

Mètode més senzill

Computacionalment complex

Precisió

Mètode altament precís i fiable

Mètode menys precís i fiable

Exemples

Detecció de frau, classificació d'imatges, previsió

Segmentació de clients, recomanadors de música


## Pàgina 18 del PDF

### Pas 6: Implementació de models de dades

El model d'aprenentatge automàtic s'integra en l'entorn de producció de l'empresa, utilitzant el conjunt d'eines i programari escollits.

Un cop desat i implementat, el model es pot fer servir per seguir generant millors prediccions per a solucions futures. Opera segons un pla, i el científic de dades l'ha de mantenir.


## Pàgina 19 del PDF

### Aplicació de la ciència de dades: salut i transport

Cures de la salut

Cada persona genera un milió de GB de dades de salut al llarg de la seva vida.

- LYNA (Google): identifica càncer metastàsic amb un 99% de precisió

- Oncora: recomanacions personalitzades per a pacients de càncer, a partir de 15 anys de dades de més de 50.000 registres

Transport i logística

- StreetLight: modela patrons de trànsit a partir de bilions de punts de dades mensuals per orientar la planificació urbana

- UPS (ORION): optimitza rutes de lliurament; estalvia ~160 milions de km i 10 milions de galons de combustible anuals


## Pàgina 20 del PDF

### Aplicació de la ciència de dades: esports i comerç

Esports

WHOOP: seguiment de freqüència cardíaca,

son i respiració per optimitzar entrenament i

descans. Trace: IA que analitza gravacions de

partits de futbol.

Comerç electrònic

Instagram: dirigeix publicacions patrocinades a

partir de dades d'edat, nivell educatiu i

comportament de navegació dels usuaris.

Xarxes socials

Tinder: algoritme que prioritza coincidències

entre usuaris actius, propers geogràficament i

amb perfils similars segons l'historial de

navegació.


## Pàgina 21 del PDF

### L'equip de projectes de ciència de dades

Josep, analista de dades

Recopila, organitza, neteja i analitza grans

volums de dades estructurades. Comunica

troballes mitjançant visualitzacions.

Habilitats: metòdic, pensador crític, bon

comunicador.

Janna, científica de dades

Desenvolupa hipòtesis, treballa amb dades

estructurades i no estructurades, i entrena models

amb aprenentatge automàtic.

Habilitats: curiositat, mentalitat científica,

matemàtiques i estadística.

Robert, enginyer de dades

Gestiona la infraestructura de dades i crea

"canalitzacions" útils. Prova i implementa els

models en producció.

Habilitats: expert en tecnologia i programació,

coneixement d'infraestructura.


## Pàgina 22 del PDF

### Punts clau per recordar

- La ciència de dades combina mètode científic, matemàtiques, programació, IA i narració per descobrir informació oculta en les dades

- Les metodologies (CRISP-DM, KDD, SEMMA) són processos científics i repetibles

- El nostre curs segueix 6 passos: comprensió del negoci, preparació, transformació, visualització, models i implementació

- L'aprenentatge automàtic ensenya la màquina a aprendre de les dades sense programar-la amb regles fixes

- La ciència de dades és una tasca en equip: analistes, científics i enginyers de dades hi col·laboren

Webgrafia: IBM (Machine Learning) · Simplilearn (tutorial d'aprenentatge automàtic) · KDnuggets (termes clau) · Built In (30 aplicacions i exemples de ciència de dades) · CompTIA (Data Analytics vs. Data Science) · Data Science Process Alliance (KDD i SEMMA).

---

*Font: material docent indicat a la capçalera. Adaptació per a estudi personal.*
