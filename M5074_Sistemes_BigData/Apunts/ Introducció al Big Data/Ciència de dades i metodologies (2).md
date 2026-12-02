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

Definició de la ciència de dades Els 5 Per què La ciència, la tecnologia i les dades estan connectades L'anàlisi de dades davant la ciència de dades Què és una metodologia?

CRISP-DM KDD SEMMA Quina metodologia fem servir?

Pas 1: Comprensió del negoci Pas 2: Homologació i preparació de dades Pas 3: Representació i transformació de dades Estadístiques descriptives Visualitzacions exploratòries Transformació de les dades mitjançant aprenentatge automàtic Pas 4: Visualització i presentació de dades Pas 5: Entrenament de models de dades Pas 6: Implementació de models de dades Aplicació de la ciència de dades en el món real Cures de la salut Transport i logística Esports Comerç electrònic Plataformes de xarxes socials L'equip de projectes de ciència de dades Josep, analista de dades Janna, científica de dades Robert, enginyer de dades Punts clau per recordar Webgrafia

Ciència de dades i metodologies


## Pàgina 3 del PDF

L'objectiu és convertir les dades en informació i la informació en coneixements.

Carly Fiorina, ex-executiva, presidenta i directora de Hewlett-Packard Company

Les dades són coses valuoses que duraran més que els propis sistemes.

Tim Berners-Lee, inventor de la world wide web

El dia que tinguem totes les dades en línia serà genial per a la humanitat. És un requisit

previ per resoldre molts dels problemes que afronta la humanitat.

Robert Cailliau, enginyer informàtic i científic informàtic belga que, juntament amb Tim Berners-Lee, va desenvolupar la world wide web

Ciència de dades i metodologies


## Pàgina 4 del PDF

### Definició de la ciència de dades

Què és la ciència?

La ciència és un sistema o mètode que concilia els fins pràctics amb les lleis científiques.

Què és la ciència de dades?

La ciència de dades és la comprensió del món a través de l'anàlisi científica de les dades digitals.

La ciència de dades combina el mètode científic, les matemàtiques i l'estadística, la programació especialitzada, l'anàlisi avançada, la intel·ligència artificial (IA) i, fins i tot, la narració per descobrir i explicar la informació empresarial oculta en les dades.

La ciència de dades és un enfocament multidisciplinari per extreure informació processable a partir del volum massiu i creixent de dades que recopilen les empreses actuals.

L'objectiu de la ciència de dades és extreure valor de les dades en totes les seves formes.

Les persones que treballen en el camp de la ciència de dades preparen les dades per a la seva anàlisi i processament, realitzen anàlisis de dades avançades i presenten els resultats per revelar patrons perquè les parts interessades puguin treure conclusions informades. A més, les persones que treballen en la ciència de dades fan servir tecnologies i eines per crear models per predir resultats, descobrir patrons subjacents i obtenir informació que pot conduir a accions que milloren els resultats futurs.

Les dades són una matèria primera. Les empreses necessiten formes de processar les dades per descobrir el seu valor. La ciència de dades és un procés científic que és repetible. Això no significa que la ciència de dades sigui mecànica i mancada de creativitat. No obstant això, el processament de dades (des de la recopilació de fonts de dades i neteja de dades a l'aprenentatge automàtic i, finalment la visualització) inclou passos únics que impliquen la transformació de les dades sense processar en informació.

Ciència de dades i metodologies


## Pàgina 5 del PDF

Els científics de dades que treballen amb dades comencen plantejant preguntes que comencen amb "per què?". Per exemple, per què la vida va passar dels oceans primigenis a la terra? La lluna i les marees van tenir alguna cosa a veure?

Una de les característiques més importants del científic de dades és ser sempre curiós.

Els 5 Per què

En analitzar dades, trobaràs un problema i necessitaràs comprendre el per què.

Els 5 Per què és una tècnica valuosa en la resolució de problemes que és fàcil de recordar. Pots determinar la causa arran d'un problema fent la pregunta "Per què?" cinc vegades.

Primer pregunta "Per què?", ha ets una resposta i torna a preguntar "Per què?". I així successivament! Cada resposta guiarà la següent pregunta "Per què?". La resposta al cinquè "Per què?" haurà de revelar la causa arran del problema.

Alguns problemes tenen més que una sola causa arrel. Si desitges descobrir diverses causes arrel, has de repetir aquest mètode plantejant una seqüència diferent de preguntes cada vegada.

Nota: El número 5 és la norma general i el nombre de preguntes "Per què?" que cal plantejar pot variar.

Primer Per què: Per què no arranca el meu automòbil?

Resposta: S'ha quedat sense bateria.

Deu canviar la bateria? Encara no!

Segon Per què: Per què m'he quedat sense bateria?

Resposta: L' alternador no funciona.

Haig de canviar l'alternador? Encara no!

Ciència de dades i metodologies


## Pàgina 6 del PDF

Tercer Per què: Per què no funciona l'alternador?

Resposta: La corretja de l'alternador està trencada.

Haig de canviar l'alternador? Encara no!

Quart Per què: Per què està trencada la corretja de l'alternador?

Resposta: La corretja de l'alternador ha superat la seva vida útil i no s'ha canviat.

Deu canviar la corretja de l'alternador i continuar? Encara no!

Cinquè Per què: Per què no s'ha canviat la corretja de l'alternador si ha superat la seva vida útil?

Resposta: No se li ha realitzat el manteniment al carro segons el programa de manteniment recomanat.

Ja acaba? Sí, has identificat la causa arrel del problema original.

Solució: Canviar la corretja de l'alternador i realitzar-li el manteniment recomanat a l' automòbil. Això permetrà que el cotxe torni a arrancar i evitarà les mateixes avaries i altres falles evitables en el futur.

Ciència de dades i metodologies


## Pàgina 7 del PDF

### La ciència, la tecnologia i les dades estan connectades

La ciència, la tecnologia i les dades són àrees que estan vinculades i han donat origen a la ciència de dades.

- La formació científica permet, al científic de dades, formular una hipòtesi i

seguir el mètode científic.

- Treballar amb tecnologia i eines permet al científic de dades començar a

classificar les dades i formular prediccions.

- El científic de dades permet obtenir informació de les dades estructurades en

bases de dades relacionals i dades sense estructurar, com material de vídeo, blogs i tuits.

La ciència, la tecnologia i les dades han estat vinculades des dels primers dies de la ciència als segles XIV i XV. Cada àrea continua evolucionant.

Ciència: proporciona coneixements matemàtics, com l' àlgebra lineal, l' estadística, la teoria de la probabilitat i més, per ajudar a resoldre problemes científics.

Ciència de dades i metodologies


## Pàgina 8 del PDF

Tecnologia: proporciona intel·ligència empresarial, mineria de dades, big data, anàlisi predictiva, aprenentatge automàtic, etc.

Dades: proporciona l'estat actual del món en què hi ha dades estructurades (com conjunts de dades i bases de dades) i dades no estructurades (com vídeos, blogs, imatges i música).

### L'anàlisi de dades davant la ciència de dades

L'anàlisi de dades i la ciència de dades són dos termes que se solen fer servir en el mateix context. Tanmateix, és important saber que són definicions diferents.

Ambdós camps treballen amb dades i comparteixen un mateix objectiu: traduir l'anàlisi de dades en intel·ligència empresarial.

La principal diferència entre l'anàlisi de dades i la ciència de dades és el que els analistes de dades i els científics de dades fan amb les dades, és a dir les tècniques usades. Així és com es diferencien:

- Els analistes de dades recopilen i examinen grans conjunts de dades per

identificar tendències, previsions i visualitzacions de dades per narrar una història convincent mitjançant informació processable. Aquesta informació ajuda les empreses a prendre decisions informades sobre les seves necessitats empresarials.

- Els científics de dades dissenyen i creen nous processos per al modelatge de

dades. Empren algoritmes, anàlisi predictiva i estadística. Els científics de dades tenen habilitats tècniques per organitzar les dades no estructurades i crear les seves pròpies metodologies per realitzar prediccions basades en tendències de dades.

Aquest diagrama il·lustra les diferències entre l'anàlisi de dades, la ciència de dades i el que tenen en comú.

Ciència de dades i metodologies


## Pàgina 9 del PDF

Font: Data Analytics vs. Data Science de CompTIA

Ciència de dades i metodologies


## Pàgina 10 del PDF

### Què és una metodologia?

Una metodologia és una “estratègia general que guia les activitats dins d'un procés”. Una metodologia no depèn de tecnologies ni eines, ni tampoc és un conjunt de tècniques o receptes. Més aviat, una tecnologia brinda als científics de dades un marc sobre com continuar amb qualsevol dels mètodes i processos que faran servir per obtenir respostes o resultats.

Els científics tenen el mètode científic. I, igual que els científics, els científics de dades necessiten una metodologia fonamental que els orienti per resoldre problemes.

Val la pena conèixer la història. Per començar, aquestes són les tres metodologies clàssiques de ciència de dades adoptades àmpliament:

- Procés estàndard intersectorial per a la mineria de dades (CRISP-DM)

- Extracció de coneixements en bases de dades (KDD)

- Mostrejar, Explorar, Modificar, Modelar, Avaluar (SEMMA).

CRISP-DM, KDD i SEMMA:

- Fan servir mètodes de mineria de dades

- Són les més indicades per a les dades estructurades

- Són útils per usar anàlisi descriptiva i predictiva

- Comparteixen algunes activitats comunes, com la recopilació de dades, la

transformació de dades, el modelatge de dades i l'avaluació de models

Ciència de dades i metodologies


## Pàgina 11 del PDF

### CRISP-DM

CRISP-DM significa Cross-Industry Standard Process for Data Mining o Procés estàndard intersectorial de mineria de dades).

Fundat per la iniciativa del Programa estratègic europeu de recerca i desenvolupament en tecnologies de la informació, CRISP-DM és una forma comprovada d'orientar la mineria de dades. Qualsevol indústria pot fer servir aquesta metodologia per ajudar a estructurar un projecte de ciència de dades.

CRISP-DM és un enfocament de ciència de dades flexible i integral.

CRISP-DM consta de sis fases amb fletxes que indiquen les dependències més

importants i freqüents entre les fases:

1. Comprensió del negoci 2. Comprensió de les dades 3. Preparació de les dades 4. Modelatge 5. Avaluació 6. Implementació

La seqüència de les fases no és estricta. CRISP-DM és iteratiu, cosa que significa que les fases es poden repetir per millorar gradualment el resultat. Els resultats d' algunes fases poden requerir que el cicle del projecte retorni a les fases anteriors.

El que fa única a la metodologia CRISP-DM és que comença amb la comprensió del negoci. Aquesta fase se centra a comprendre els objectius i requisits del projecte des de la perspectiva empresarial i definir el problema de dades a resoldre.

CRISP-DM és un dels enfocaments més populars per als projectes de ciència de dades.

Ciència de dades i metodologies


## Pàgina 12 del PDF

### KDD

KDD significa Extracció de coneixements en bases de dades.

KDD representa el procés general de recopilació de dades i el seu refinament metòdic. KDD sol constar de cinc passos:

1. Selecció 2. Preprocessament previ 3. Transformació 4. Mineria de dades 5. Interpretació i avaluació

La metodologia KDD pot ajudar les empreses a mantenir-se informades de les necessitats i comportaments dels clients i predir les futures tendències de compra per continuar sent competitives.

Tanmateix, el procés no aborda la realitat moderna dels projectes de ciència de dades, com la implementació d'una arquitectura de big data, les consideracions ètiques o els diferents rols en un equip de ciència de dades.

KDD és iteratiu, el que significa es poden integrar i transformar noves dades per obtenir resultats diferents i més apropiats. Els coneixements adquirits es poden reciclar en el procés, la qual cosa millora la seva eficàcia.

Font: KDD i Data Mining, Data Science Process Alliance, de Nick Hotz, juliol de

Ciència de dades i metodologies


## Pàgina 13 del PDF

### SEMMA

SEMMA representa els seus cinc passos:

1. Sample o Mostrejar 2. Explore o Explorar 3. Modify o Modificar 4. Models i modelistes 5. Avaluar o Avaluar

SEMMA és una metodologia de ciència de dades que ajuda a convertir les dades en coneixements. SEMMA pot ajudar a resoldre un ventall de problemes empresarials, com la identificació de fraus, la retenció i la rotació de clients, el màrqueting de bases de dades, la fidelització de clients, la segmentació del mercat i l'anàlisi de riscos.

L'Institut SAS va desenvolupar SEMMA com un procés de mineria de dades.

SEMMA està enfocat principalment en les tasques de modelatge de projectes de mineria de dades.

SEMMA també és un procés iteratiu, en què la resposta a un conjunt de preguntes sol portar a preguntes molt més interessants i específiques.

Font: Què és SEMMA?, Data Science Process Alliance, de Nick Hotz, maig de 2021

Ciència de dades i metodologies


## Pàgina 14 del PDF

### Quina metodologia farem servir al curs?

Aquests són els passos de la metodologia de ciència de dades que hauràs d’utilitzar durant aquest curs d’especialització:

1. Comprensió del negoci 2. Homologació i preparació de dades 3. Representació i transformació de dades 4. Visualització i presentació de dades 5. Models de dades 6. Implementar models de dades

Ciència de dades i metodologies


## Pàgina 15 del PDF

### Pas 1: Comprensió del negoci

Tots els projectes, independentment del gran que siguin, comencen amb la comprensió del negoci. Abans de realitzar qualsevol exploració de dades, l' equip haurà de comprendre el problema que s'ha de resoldre.

El patrocinador empresarial exerceix un paper crític. Els patrocinadors empresarials ocupen un lloc de lideratge. Inicien el projecte perquè té un "punt feble", per la qual cosa plantegen el problema empresarial a l'equip de projectes de ciència de dades i després recolza el projecte.

L' equip de projectes de ciència de dades examina el problema empresarial. Per a això utilitzen el pensament de disseny. El pensament de disseny és una metodologia de resolució de problemes que s enfoca en l'usuari, sentint empatia per l'usuari i determinant la millor experiència d' usuari.

Com a part d'aquest mètode, l'equip de projectes de ciència de dades pot organitzar un taller de pensament de disseny i aplicar tècniques per:

- definir el problema

- determinar els objectius del projecte

- desenvolupar personatges o personatges ficticis que representin els usuaris

finals típics

- documentar els requisits de la solució des d'una perspectiva empresarial

La definició del problema ajuda a establir les bases per a la possible resolució del problema empresarial. El patrocinador empresarial també ha de participar durant tot el projecte per brindar coneixements, revisar els resultats de les dades i garantir que el projecte mantingui el rumb.

Un cop s'hagi exposat el problema empresarial clarament, el científic de dades de l'equip definirà l'enfocament analític per resoldre el problema. Això implica expressar el problema en el marc de les tècniques estadístiques i d'aprenentatge automàtic.

Per exemple, si l'objectiu és predir la resposta d'un client als termes "sí" o "no", l'enfocament analític es podria definir com crear, provar i implementar alguna cosa anomenada el model de regressió logística. Els científics de dades són experts que compten amb moltes tecnologies i mètodes en la seva caixa d'eines.

Ciència de dades i metodologies


## Pàgina 16 del PDF

### Pas 2: Homologació i preparació de dades

Els científics de dades identifiquen i recopilen dades de fonts existents i, sovint noves, d'una empresa. Poden ser dades estructurades i no estructurades que siguin rellevants per al problema. Poden recuperar dades de fonts com:

- Arxius estàtics, com fulls de càlcul

- Bases de dades

- Internet

Un cop les dades estiguin en un format, el científic de dades necessita treballar-hi, pot començar l'exploració de dades. L'exploració inicial d'un conjunt de dades és important perquè ajuda els científics de dades a trobar patrons i relacions i descobrir informació inicial de les dades. Aquestes són algunes preguntes que el científic de dades pot pensar durant l'exploració inicial de les dades:

- Quines característiques de les dades semblen prometedores per a una anàlisi

més profunda?

- L'exploració ha revelat noves característiques sobre les dades?

- L'exploració ha canviat la hipòtesi inicial?

A continuació, el científic de dades prepara les dades. La preparació de dades és molt important i el pas que consumeix més temps en un projecte de ciència de dades. Implica la construcció del conjunt de dades que s' utilitzarà en el pas de modelatge. A més, la preparació de dades inclou netejar les dades, combinar-les de diverses fonts i assegurar-se que no hi hagi bretxes en les dades. La preparació de dades també inclou netejar o "polir" les dades perquè estiguin llestes per a la seva transformació.

Els científics de dades no poden assumir que les dades estiguin llestes per utilitzar-se, fins i tot si són dades estructurades. En general, les dades reals necessiten una mica de feina perquè poden:

- estar incompletes o tenir valors incorrectes

- estar malmesos amb línies trencades o tenir camps en llocs equivocats

- ser massa aleatoris

- ser irrellevant

Ciència de dades i metodologies


## Pàgina 17 del PDF

- ser un valor atípic, és un valor que es troba allunyat d'altres valors i que

esbiaixarà les dades

- ser un valor omès en alguns camps

Per als científics de dades pot ser un desafiament verificar manualment grans volums de dades emmagatzemades. Per tant, els científics de dades utilitzen processos automatitzats i eines per preparar les dades de forma ràpida i precisa.

### Pas 3: Representació i transformació de dades

El pas de representació i transformació de dades de la metodologia de ciència de dades tracta de:

- comprendre les dades

- avaluar la qualitat de les dades

- descobrir la informació inicial sobre les dades

Pensa en els científics de dades com detectius que investiguen un cas. Els científics de dades utilitzen moltes tècniques, eines i tipus d' anàlisi per representar millor i transformar les dades per detectar informació. Aquesta lliçó presenta algunes d'aquestes tècniques, però recorda que n'hi ha moltes més.

Estadístiques descriptives

Per comprendre les dades, el científic de dades pot utilitzar un enfocament matemàtic, com l' estadística descriptiva. L'estadística descriptiva resumeix quantitativament un conjunt de dades. Pot respondre a la pregunta: "Què passa?".

Els científics de dades poden crear una taula per descriure un gran conjunt de dades complexes i realitzar observacions sobre:

- Número (N): Quin és el nombre total d'observacions?

- Significat: Quina és la mitjana d'un conjunt de dos o més números?

- Mitjana: Quin és el número mitjà o "centre" en una llista ordenada de

números?

- Mode: Quin és el valor més observat en un conjunt de dades?

Ciència de dades i metodologies


## Pàgina 18 del PDF

- Mínim: Quin és l'extrem mínim d'un conjunt de dades?

- Màxim: Quin és l'extrem màxim d'un conjunt de dades?

- Com es distribueixen les dades en relació amb la mitjana?

Per exemple, la següent taula indica els ingressos mitjans familiars en dòlars americans dels clients d'una empresa, en funció del seu nivell educatiu. Les dades són ficticis i a efectes il·lustratius.

No va completar

l'escola

secundària

Títol de batxillerat Una mica

d'universitat

Títol universitari

Mitjana 51,48 56,90 70,94

Dev.estàndard 51 855 56 370 53 836 67 940

N

Mitjana 36,00 35,00 39,00 49,00

Mínim

Màxim

Visualitzacions exploratòries

De vegades, l'estadística pot ser enganyosa per si sola, per la qual cosa és important comptar amb altres tècniques. Els científics de dades també utilitzen visualitzacions exploratòries. Les visualitzacions exploratòries ajuden que les dades complexes siguin més accessibles i reveladores. Els científics de dades utilitzen visualitzacions inicials, com diagrames, gràfics i mapes per descobrir distribucions, trobar patrons i comprendre tendències.

Ciència de dades i metodologies


## Pàgina 19 del PDF

L'estadística descriptiva, les tècniques de visualització i moltes altres tècniques ajuden els científics de dades a comprendre les dades i avaluar-la la seva qualitat.

Els equips de ciència de dades han de validar la qualitat de les dades que utilitzen com a entrada per al modelatge predictiu, ja que unes dades de mala qualitat conduiran a un rendiment deficient del model més endavant en el procés.

Transformació de les dades mitjançant aprenentatge automàtic

La representació de dades va seguida de la transformació de dades.

Independentment del format de les dades d' origen, el científic de dades estructura i organitza les dades en un format compatible amb el model d' aprenentatge automàtic més eficient possible. L'aprenentatge automàtic és una branca de la intel·ligència artificial (IA) i les ciències computacionals que se centra en l'ús de dades i algorismes per imitar la forma en què els humans aprenen, millorant progressivament la seva precisió. Els models d'aprenentatge automàtic només comprenen números, no textos ni imatges, per la qual cosa els científics de dades poden necessitar transformar les dades no estructurades en un "0" o un "1".

Per exemple, el científic de dades pot desglossar el text en paraules, frases, símbols o altres elements significatius anomenats tokens. A continuació, la llista de tokens es converteix en l'entrada per al posterior processament en números. Aquesta tècnica denominada tokenització, que és una de les moltes tècniques de transformació de dades.

A més, els científics de dades utilitzen eines i llenguatges de transformació de dades, com Python, per realitzar anàlisis detallades i crear visualitzacions més complexes. Realitzen activitats programàtiques sobre el formateig de dades, inclosa la descripció de quins models poden ser els més idonis per a les dades.

Per facilitar l'anàlisi, els científics de dades solen necessitar normalitzar les dades en formats aptes per a models perquè siguin "dades ordenades" en lloc de "dades desordenades".

És possible que els científics de dades necessitin refinar l'enfocament analític seleccionat en el pas de Comprensió del negoci.

Ciència de dades i metodologies


## Pàgina 20 del PDF

### Pas 4: Visualització i presentació de dades

La visualització de dades és la culminació dels esforços de l' equip de ciència de dades per veure la informació que han produït les seves activitats de transformació de dades.

Les visualitzacions ajuden els científics de dades a posar a prova les seves hipòtesis i a comprovar les seves suposicions.

Les dades han de narrar una història i abordar el problema empresarial o pregunta que el projecte intenta respondre.

L'equip de ciència de dades utilitza programari per ajudar a visualitzar i treure conclusions finals de les dades. L'objectiu és tenir una visualització que sigui eficaç, atractiva i impactant.

Un tipus de visualització pot mostrar les dades d' una manera millor que un altre tipus de visualització..

### Pas 5: Entrenament de models de dades

Què s'entén per un model?

- Què és un model? Un model de dades identifica les dades, els atributs de

dades i les relacions o associacions amb altres dades. Un model de dades proporciona una vista generalitzada de les dades que representa l' escenari empresarial i les dades reals.

- Per què crear un model? El científic de dades pot desenvolupar un

enfocament més sistemàtic per abordar el problema empresarial identificat mitjançant la creació d'un model. L'objectiu principal de crear un model és realitzar millors prediccions per a l' empresa i obtenir una millor comprensió del sistema que s' està modelant.

Ciència de dades i metodologies


## Pàgina 21 del PDF

Recorda, els científics de dades utilitzen el mètode científic, ¡així que experimenten!

Poden seleccionar entre molts tipus diferents de models per realitzar prediccions sobre resultats futurs.

Els científics de dades han d'entrenar un model. Com? Utilitzen l'aprenentatge automàtic. Bàsicament, l'aprenentatge automàtic és ensenyar una computadora a resoldre problemes. L' aprenentatge automàtic permet a una màquina aprendre a partir de les dades sense programar-la amb regles. La màquina pot aprendre de les dades que se li proporcionen. L'algoritme d'aprenentatge automàtic "ingereix" dades per poder millorar la seva precisió.

Aquests són tres mètodes d'aprenentatge automàtic, en funció dels algorismes utilitzats i els resultats que es requereixen.

- Aprenentatge supervisat

- Aprenentatge no supervisat

- Aprenentatge reforçat

Webgrafia

- Què és el machine learning?:una introducció a l'aprenentatge automàtic

d'IBM que proporciona una descripció de la història de l'aprenentatge automàtic, les definicions importants, les aplicacions i les preocupacions en les empreses actuals

- Tutorial d'aprenentatge automàtic: una guia pas a pas per a principiants:

tutorials en línia de Simplilearn sobre l' aprenentatge automàtic, els tipus d' aprenentatge, els passos i més

- Termes clau d'aprenentatge automàtic, explicats: una descripció ràpida de

KDnuggets de 12 conceptes importants de l'aprenentatge automàtic

Aquesta és una taula en la qual es compara l' aprenentatge supervisat i l' aprenentatge no supervisat.

Ciència de dades i metodologies


## Pàgina 22 del PDF

Aprenentatge supervisat Aprenentatge no

supervisat

Procés Es proporcionen les variables d'entrada i sortida

Només es proporcionen dades d'entrada

Dades d'entrada Els algoritmes s'entrenen utilitzant dades etiquetades

Els algoritmes s'utilitzen amb dades que no estan etiquetades

Complexitat Mètode més senzill Computacionalment complex

Ús de dades Utilitza dades d' entrenament per identificar un vincle entre l' entrada i les sortides

No utilitza dades de sortida

Precisió dels

resultats

Mètode altament precís i confiable

Mètode menys precís i confiable

Exemples d' ús Detecció de fraus, classificació d'imatges,previsió meteorològica, previsió de mercat i estimació de l' esperança de vida

Segmentació de clients, marketing dirigit, comprensió significativa i sistemes que recomanen música o pel·lícules en streaming

### Pas 6: Implementació de models de dades

La implementació d'un model és el pas en què el model d' aprenentatge automàtic s'integra en l'entorn de producció de l'empresa. Els científics de dades realitzen aquest pas utilitzant el conjunt d'eines i el programari escollits per l'empresa. Un cop es guarda i implementi el model, aquest es pot utilitzar per seguir creant millors prediccions per a solucions futures. El model opera segons un pla i el científic de dades l'ha de mantenir.

Ciència de dades i metodologies


## Pàgina 23 del PDF

### Aplicació de la ciència de dades en el món real

Els científics de dades han canviat pràcticament totes les indústries

La ciència de dades ha revolucionat la forma en què es perceben les dades. La ciència de dades té moltes aplicacions en els sectors de les cures de la salut, la banca, el comerç electrònic, la fabricació, etc. Les empreses de Big Data com Amazon, Google i Facebook utilitzen conceptes de ciència de dades per obtenir informació i prendre decisions empresarials per a les seves organitzacions.

S'estan duent a terme projectes de ciència de dades a tot el món, des de la predicció d'efectes secundaris de medicaments a l'optimització de rutes durant les hores punta. La ciència de dades s'utilitza en una varietat de sectors i en tot tipus d'organitzacions; algunes fins i tot et poden sorprendre.

La ciència de dades pot:

- identificar i predir malalties i personalitzar recomanacions en el sector de les

cures de la salut

- optimitzar les rutes d' enviament en temps real per al transport

- avaluar amb precisió el rendiment dels atletes en els esports

- prevenir l'evasió fiscal i predir les taxes d'empresonament per als governs

- automatitzar la col·locació d'anuncis digitals en el comerç electrònic

- millorar les experiències en línia per als videojocs

- crear algoritmes per identificar socis compatibles per a xarxes socials

### Cures de la salut

Una de les majors oportunitats per a la ciència de dades està en l'àmbit sanitari. Les cures de la salut és un sector enorme, propicia per a l'alteració i el sorgiment de nous coneixements. Pensa en les enormes quantitats de registres mèdics electrònics, poblacions de pacients i imatges mèdiques.

Ciència de dades i metodologies


## Pàgina 24 del PDF

Cada persona generarà un milió de gigabytes (GB) de dades relacionades amb la salut al llarg de la seva vida, cosa que equival a uns 300 milions de llibres. En aquestes dades hi ha el secret de la salut i el benestar.

Exemples de ciència de dades en el sector de les cures de la salut:

- Google va desenvolupar una eina, LYNA (abreviatura per a Lymph Node

Assistant) per identificar tumors de càncer de mama que fan metàstasi en els ganglis limfàtics propers. Això pot ser difícil de veure per a l'ull humà, sobretot quan el nou creixement de càncer és petit. En un assaig, LYNA va identificar amb precisió el càncer metastàsic el 99 % de les vegades utilitzant el seu algoritme d'aprenentatge automàtic. No obstant això, es necessiten més proves abans que els metges puguin utilitzar-lo als hospitals.

- El programari d'Oncora utilitza l'aprenentatge automàtic per crear recomanacions personalitzades per a pacients amb càncer actuals basades en dades de pacients anteriors. Entre els centres de salut que utilitzen la plataforma de l'empresa es troben: UT Health San Antonio y Scripps Health

- El seu equip de radiologia col·labora amb els científics de dades d'Oncora per

a extraure 15 anys de dades sobre diagnòstics, plans de tractament, resultats i efectes secundaris de més de 50.000 registres de càncer. En base a aquestes dades, l'algoritme d'Oncora va aprendre a suggerir tractaments personalitzats de quimioteràpia i radiació.

### Transport i logística

Cada vegada més ciutats, organitzacions i departaments de transport utilitzen la ciència de dades per resoldre problemes i prioritzar inversions.

Exemples de ciència de dades en el sector del transport:

- Fanal(StreetLight)  utilitza la ciència de dades per modelar patrons de trànsit

per a vehicles, bicicletes i vianants als carrers d'Amèrica del Nord. En base a un flux mensual de bilions de punts de dades procedents de telèfons intel·ligents, dispositius dins del vehicle i més, els mapes de trànsit de

Ciència de dades i metodologies


## Pàgina 25 del PDF

Streetlight es mantenen actualitzats. Els mapes de l' empresa orienten diverses entitats de planificació urbana, inclòs el disseny del transport públic.

- Servei de paquets unit, UPS  utilitza la ciència de dades per optimitzar el

transport de paquets des del punt de lliurament a l'entrega. El sistema de navegació integrat de l'empresa, ORION, ajuda els conductors a triar rutes que estalviïn combustible. ORION ha estalviat a UPS aproximadament 160 milions de quilòmetres i 10 milions de galons de combustible a l'any mitjançant l'ús d'algoritmes avançats, IA i aprenentatge automàtic.

### Esports

El sector de l'esport també es beneficia de la ciència de dades, que es pot utilitzar per calcular estadístiques en diferents esports.

Exemples de la ciència de dades en els esports:

- WHOOP produeix dispositius wearable que realitzen el seguiment de les

dades físiques dels esportistes, com la freqüència cardíaca en repòs, el cicle del son i la freqüència respiratòria. L'objectiu és ajudar els esportistes a comprendre quan han d'intensificar l'entrenament i quan han de descansar, i assegurar-se que adopten els passos necessaris per treure el màxim rendiment al seu cos.

- Trace  proporciona als entrenadors de futbol equips de gravació i un sistema

d'IA que analitza les gravacions dels partits. Els jugadors porten un dispositiu de seguiment, anomenat Tracer, mentre que la càmera dissenyada especialment grava el partit. Després, el bot d'IA pren les seqüències i prepara els moments més importants del partit, des de tirs a la porteria a errors defensius, etc. Aquesta tecnologia permet als entrenadors i jugadors a obtenir informació més detallada de la gravació del partit.

Ciència de dades i metodologies


## Pàgina 26 del PDF

### Comerç electrònic

El comerç electrònic ha experimentat una explosió de popularitat des que Internet es va convertir en el mode principal de comunicació per a moltes persones. Les empreses utilitzen la ciència de dades per fer el seguiment de tot el relacionat amb el recorregut del client, des del màrqueting a les compres a les tendències de consum.

Et sona familiar? Per exemple, si fas servir les xarxes socials i busques un producte en línia, és possible que vegis anuncis per al mateix producte  a tot arreu just després a les teves xarxes socials, ¡a que sí?! Aquest és un exemple de com les empreses de comerç electrònic utilitzen la ciència de dades per a la publicitat.

Exemple de la ciència de dades en el comerç electrònic:

- Pàgina d'Instagram utilitza la ciència de dades per dirigir les seves

publicacions patrocinades, que venen de tot, des de sabatilles de moda a influencers que publiquen anuncis patrocinats. Els científics de dades de l'empresa extreuen dades sobre els usuaris, inclosa l'edat i el nivell educatiu.

Des d'allà, l'equip elabora algoritmes que converteixen els "m'agrada" i comentaris dels usuaris, el seu ús d'altres aplicacions i historial de navegació en prediccions sobre els productes que poden comprar.

### Plataformes de xarxes socials

L'auge de les xarxes socials ha alterat completament la forma en què la gent socialitza. En l'actualitat, moltes relacions comencen en línia, les dades sobre les persones influeixen en qui coneixeran a continuació.

Exemple de com la ciència de dades pot emmotllar la connexió humana:

- Quan els solters/es tenen una coincidència en Tinder  poden agrair als

científics de dades de l'empresa l’algorisme  que prioritza les coincidències entre els usuaris actius, els usuaris pròxims entre si i els usuaris que sembla ser del "tipus" de l'altre segons el seu historial de navegació.

Ciència de dades i metodologies


## Pàgina 27 del PDF

### L'equip de projectes de ciència de dades

La ciència de dades no és només fonts de dades i metodologies, també inclou persones. A la pràctica, diverses persones treballen en un equip. No és només un científic de dades! Els resultats de l'anàlisi són tan bons com l'equip responsable de recopilar, analitzar i interpretar les dades.

Un equip de projectes de ciència de dades treballa en projectes amb l'objectiu d'extreure informació valuosa de les dades per responsar a problemes empresarials.

- analista de dades

- científic de dades

- enginyer de dades

### Josep, analista de dades

Què fa en Josep?

Josep és a l'oficina tots els dies, treballa amb dades estructurades en bases de dades i utilitza l'estadística.

- La responsabilitat principal de Joseph és recopilar, organitzar, netejar i

analitzar grans volums de dades. Utilitza mètodes i eines normalitzats de la seva empresa per identificar tendències, trobar patrons i fer prediccions.

- Joseph coneix el sector i utilitza els seus coneixements del negoci.

- Joseph comunica la seva troballes i mostra la informació als patrocinadors

empresarials mitjançant visualitzacions i presentacions de dades per ajudar-los a prendre decisions i adoptar accions.

Quines són les característiques i habilitats útils que cal tenir?

- Cal ser metòdic

- Pensador crític

- Tenir experiència en l' ús d' eines de transformació de dades per netejar-los i

eines de visualització per mostrar la informació

- Ser un gran comunicador amb habilitats de presentació

Ciència de dades i metodologies


## Pàgina 28 del PDF

### Janna, científica de dades

Què fa la Janna?

Janna és a l'oficina i participa de principi a fi en els projectes.

- Atès el problema empresarial, Janna desenvolupa una hipòtesi per investigar

i trobar patrons ocults.

- Janna treballa amb dades de moltes fonts. Depenent del projecte, pot viatjar

o desplaçar-se al camp per recopilar dades i mesuraments. Les dades poden ser estructurades o no estructurades, si ja s'han "polit".

- Janna realitza experiments per crear models personalitzats mitjançant les

eines i metodologia de ciència de dades de l'empresa.

- Janna utilitza tècniques com l'aprenentatge automàtic per crear i entrenar

models que prediguin resultats futurs.

- En general, Janna transforma les dades en coneixements per generar

informació processable que es pugui utilitzar per millorar els resultats futurs.

Quines són les característiques i habilitats útils que cal tenir?

- Sentir sempre curiositat i preguntar-te "per què".

- Tenir una mentalitat científica i de recerca

- Ser solucionador de problemes

- Tenir coneixements de matemàtiques, estadística i aprenentatge automàtic

- Tenir experiència en eines d'anàlisi de dades

### Robert, enginyer de dades

Què fa en Robert?

Robert gestiona la infraestructura de dades de l'empresa. La seva responsabilitat principal és establir sistemes i processos que els analistes i científics de dades puguin utilitzar i en els quals puguin confiar en treballar amb dades.

- Robert entén el flux de dades i transforma grans volums de dades sense

processar en "canalitzacions" útils per a projectes.

- Robert s'enfoca en les eines i utilitza tècniques de programació avançades.

Ciència de dades i metodologies


## Pàgina 29 del PDF

- Robert treballa en els passos per provar i implementar els models

d'aprenentatge automàtic en la producció per a l'empresa.

Quines són les característiques i habilitats útils que cal tenir?

- Ser expert en tecnologia

- Tenir coneixements de matemàtiques, estadística i aprenentatge automàtic

- Ser expert en programació

- Estar familiaritzat amb l'arquitectura de la infraestructura (IA

Ciència de dades i metodologies


## Pàgina 30 del PDF

### Punts clau per recordar

1. La ciència de dades combina el mètode científic, les matemàtiques i

l'estadística, la programació especialitzada, l'anàlisi avançada, la intel·ligència artificial (IA) i, fins i tot, la narració per descobrir i explicar la informació empresarial oculta en les dades.

2.  Els científics de dades utilitzen metodologies que inclouen processos o

activitats que s'han de realitzar per obtenir resultats. Les metodologies també són científiques, per la qual cosa la clau és que són repetibles.

3. Les tres metodologies de ciència de dades àmpliament utilitzades són:

Cross-Industry Standard Process for Data Mining (CRISP-DM), Extracció de coneixements en bases de dades (KDD) i Mostrejar, Explorar, Modificar, Modelar i Avaluar (SEMMA).

4. Les activitats clau que tenen lloc durant un projecte de ciència de dades són:

1. Comprensió del negoci

2. Homologació i preparació de dades

3. Representació i transformació de dades

4. Visualització i presentació de dades

5. Entrenament de models de dades de trens

6. Implementació de models de dades

5. Els qui treballen en la ciència de dades utilitzen tecnologies i eines per crear

models. Els models s'utilitzen per predir resultats o descobrir patrons subjacents. La intenció és obtenir coneixements que condueixin a accions que millorin els resultats futurs.

6. Els científics de dades utilitzen l'aprenentatge automàtic per entrenar models.

L' aprenentatge automàtic consisteix essencialment a ensenyar una

Ciència de dades i metodologies


## Pàgina 31 del PDF

computadora a resoldre problemes. Permet a una màquina aprendre a partir de les dades sense programar-la amb regles. La màquina pot aprendre de les dades que se li proporcionen.

7. Les visualitzacions de dades han de ser efectives, atractives i impactants.

8. Una de les característiques més importants d'un científic de dades és ser

sempre curiós!

9. S'estan duent a terme projectes de ciència de dades en el món real, en les

plataformes de xarxes socials i sectors com el de les cures de la salut, el transport, els esports, el comerç electrònic, etc.

10.La ciència de dades és una tasca en equip! Els analistes de dades, els

científics de dades i els enginyers de dades col·laboren per resoldre problemes empresarials.

Ciència de dades i metodologies


## Pàgina 32 del PDF

### Webgrafia

Font: 30 aplicacions i exemples de ciència de dades, Built In, de Mae Rice i

actualitzacions de Matthew Urwin, agost de 2024

Ciència de dades i metodologies

---

*Font: material docent indicat a la capçalera. Adaptació per a estudi personal.*
