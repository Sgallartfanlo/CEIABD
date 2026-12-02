# Introducció a les Dades

**Mòdul:** M5074 — Sistemes de BigData  

> Apunts d’estudi amb síntesi, exemples complementaris i contingut textual del PDF reorganitzat per pàgines. Les dades numèriques i les previsions històriques del material no s’han actualitzat.

## Conceptes fonamentals

Les dades són observacions que es poden recopilar i interpretar. Una dada aïllada (per exemple, 25) necessita context: si representa graus Celsius, persones o euros, les conclusions són diferents. El valor apareix quan les dades permeten respondre una pregunta i prendre una decisió.

### Classificació de les dades

| Criteri | Tipus | Exemple | Utilitat |
|---|---|---|---|
| Origen en la recerca | Primàries | Enquesta feta per al projecte | Control del disseny de recollida |
| Origen en la recerca | Secundàries | Informe existent | Estalvi de temps i cost |
| Naturalesa | Quantitatives discretes | Nombre de comandes | Recomptes |
| Naturalesa | Quantitatives contínues | Temperatura | Mesures |
| Escala | Interval | Temperatura Celsius | Diferències significatives |
| Escala | Ràtio | Pes | Diferències i proporcions |
| Categoria | Nominal | Color | Agrupar sense ordre |
| Categoria | Ordinal | Satisfacció baixa, mitjana, alta | Ordenar categories |
| Format | Estructurades | Taula SQL | Consultes sistemàtiques |
| Format | No estructurades | Vídeo | Capturar contingut ric |

Aquestes classificacions són independents: una enquesta pròpia amb una escala de satisfacció és alhora primària, qualitativa ordinal i, si es desa en una taula, estructurada. Un identificador numèric no és necessàriament una variable quantitativa: no té sentit calcular la mitjana dels codis postals.

### Data Analysis i Data Analytics

El material distingeix l'anàlisi de preguntes concretes sobre dades disponibles i l'analítica com un procés més ampli, orientat també a prediccions i decisions futures. En el cinema, comptar entrades per sessió és anàlisi; estimar l'assistència de la setmana vinent és analítica predictiva. No són camps excloents.

### Exemple resolt

Una botiga té tres vendes de 10, 20 i 30 euros. La mitjana és (10 + 20 + 30)/3 = 20 euros. Els imports són quantitatius de ràtio; les tres vendes constitueixen un conjunt estructurat si es registren en files. Si la botiga reutilitza aquestes dades per a un estudi posterior, poden ser secundàries respecte d'aquell estudi, tot i ser internes.

## Repàs actiu

- Per què les dades són un actiu? Perquè permeten identificar patrons, reduir costos i orientar decisions.
- Quina diferència hi ha entre interval i ràtio? La ràtio té un zero absolut significatiu.
- És ordinal el color dels ulls? No, és nominal perquè no té un ordre natural.
- Per què una fotografia és no estructurada? El seu contingut no segueix un esquema tabular predefinit.
- Quina font triaries per estudiar una necessitat molt específica? Una font primària si el cost i el temps ho permeten; cal valorar si ja existeixen dades secundàries adequades.


---

## Desenvolupament extens del material original

Aquesta part conserva el contingut textual de la font per facilitar el repàs detallat; els exemples de la síntesi anterior són ampliacions didàctiques.


## Pàgina 2 del PDF

### Índex

Dades

Per què són importants les dades?

Quantes dades hi ha?

Data Analysis i Data Analytics

Data Analysis

Data Analytics

Activitat 1: Distingir entre anàlisi de dades i analítica de dades

Dades primàries i secundàries

Dades primàries

Dades secundàries

Característiques de les dades primàries i secundàries

Activitat 2:  Distingir entre dades primàries i secundàries

Dades quantitatives i qualitatives

Què són les dades quantitatives?

Característiques de les dades quantitatives

Ús de dades quantitatives

Tipus de dades quantitatives: discretes i contínues

Activitat 3: Categoritzar les dades d'intervals i ràtios

Què són les dades qualitatives?

Característiques de les dades qualitatives

Tipus de dades qualitatives: nominals i ordinals

Dades estructurades i no estructurades

Què són les dades estructurades?

Característiques de les dades estructurades

Exemples de dades estructurades

Beneficis i limitacions de les dades estructurades

Què són les dades no estructurades?

Característiques de les dades no estructurades

Exemples de tipus de dades no estructurades.

Beneficis i limitacions de les dades no estructurades

Distingir entre dades estructurades i no estructurades

Activitat 4: Dades estructurades i no estructurades Exemple: Administració Aeronàutica i Espacial de Mart

Activitat 5: Justificar fonts de dades

Habilitats necessàries en la gestió de dades (per posar al currículum)

Resum

Bibliografia

Dades


## Pàgina 3 del PDF

### Dades

Les dades estan al teu voltant, però què són exactament les dades? És el nombre de cases al vostre carrer, la temperatura diària a la vostra aplicació meteorològica i fins i tot les estadístiques recollides dels dispositius portàtils per assolir els vostres objectius de fitness.

Les dades són qualsevol informació que podeu recopilar, analitzar i interpretar per prendre decisions. Les dades són una col·lecció d'informació.

Les dades tenen una àmplia gamma d'aplicacions fora de la teva vida personal. A l’àmbit de salut, les dades ajuden els professionals mèdics a diagnosticar malalties. A la indústria de l'automòbil, les dades proporcionen informació de navegació per als vehicles autònoms. A més de la salut i el transport, diverses indústries, com ara el comerç minorista, les finances i l'entreteniment, depenen de les dades per proporcionar informació valuosa. Com a professional en l'àmbit de l'anàlisi de dades, hauríeu d'entendre com les empreses recopilen, analitzen i interpreten les dades.

### Per què són importants les dades?

El nostre món és ric en dades. Qualsevol empresa que tingui un lloc web o presència a les xarxes socials i que accepti pagaments electrònics està recopilant dades. Les empreses recullen dades sobre clients, hàbits dels usuaris, trànsit web, dades demogràfiques i molt més. Totes aquestes dades estan plenes de potencial si saps com gestionar-les.

Les dades són fonamentals per als negocis i tenen un gran valor. Les dades són un dels actius més valuosos que poden tenir les organitzacions, ja sigui en els negocis, les finances, l’atenció sanitària, el comerç minorista, la tecnologia, el màrqueting o altres indústries. El nombre d’empreses que utilitzen insights de dades continua creixent. Els insights de dades tenen el potencial d’ajudar moltes empreses a:

- millorar les operacions

- entendre millor els usuaris finals o clients

- impulsar l’eficiència - reduir costos

- augmentar els beneficis

- trobar noves innovacions

Les dades poden salvar vides. Les organitzacions sense ànim de lucre, els governs i les institucions acadèmiques també intenten trobar insights en les dades que puguin ajudar a resoldre desafiaments globals, com la pobresa, el canvi climàtic, les malalties, la desigualtat i el terrorisme. Utilitzen tecnologies i recerques innovadores per obtenir beneficis socials, sanitaris i ambientals.

Les dades resolen problemes. Les persones analistes de dades donen sentit a les dades.

Segueixen un procés per recopilar, netejar i transformar dades amb l’objectiu d’obtenir informació de les dades per respondre la pregunta, Què ens diuen les dades? L’objectiu és

Dades


## Pàgina 4 del PDF

utilitzar els coneixements adquirits per ajudar a prendre decisions millors i informades i resoldre problemes.

### Quantes dades hi ha?

Des de patrons de trànsit i descàrregues de música fins a historials web i registres mèdics, les dades es registren, s’emmagatzemen i s’analitzen per fer possible la tecnologia i els serveis dels quals el món depèn cada dia.

Quantes dades creus que es creen al món cada dia?

S’estima que el món genera 2,5 trilions de bytes de dades cada dia. Un trilió és el nombre 1 seguit de 18 zeros!

Considera aquestes estadístiques de creació de dades:

- la gent realitza 3.000 milions de minuts de trucades a Teams cada dia.

- la gent comparteix 5.000 milions de vídeos i fotos a Snapchat cada dia.

- s’envien 333,2 mil milions de correus electrònics diàriament.

- la gent gasta 1 milió de dòlars per minut en línia.

Font: How Much Data Is Created Every Day in 2025? Source: Statista, Bernard Marr & Co.

La quantitat de dades seguirà creixent a mesura que el món avanci cap a un futur encara més impulsat per les dades.

Es preveu que per al 2026, la creació global de dades creixi fins a més de 180 zettabytes. Un zettabyte és el nombre 1 seguit de 21 zeros! L’any 2020, la quantitat de dades creades i replicades va assolir un nou màxim. El creixement va ser més gran del que s’esperava a causa de l’augment de la demanda per la pandèmia de la COVID-19, ja que més persones van treballar i estudiar des de casa i van utilitzar més sovint opcions d’entreteniment domèstic.

Font: Amount of data created, consumed, and stored 2010-2025 del Departament de Recerca de Statista, maig de 2022

Aquest diagrama mostra el creixement exponencial de les dades i en quin punt ens trobem avui.

Dades


## Pàgina 5 del PDF

### Data Analysis i Data Analytics

La gent sovint intercanvia els dos termes quan es parla de Data Analysis  i Data Analytics.

En ciència de dades, però, tenen significats diferents i no són intercanviables. Data Analysis és un component de l'anàlisi de dades i s'ocupa de tècniques específiques per entendre les dades i respondre preguntes (passat). L'analítica de dades, en canvi, engloba estratègies d'ús de dades, aplicant diversos mètodes per influir en decisions i estratègies de manera contínua (futur).

Data Analysis

Les dades són més útils quan les interpreteu. Aquí és on entra l'anàlisi de dades.

L'anàlisi de dades és el procés d'examinar, netejar, transformar i modelar dades per ajudar a trobar informació útil, arribar a conclusions i donar suport a la presa de decisions.

Normalment, l'anàlisi de dades respon a preguntes específiques sobre un conjunt de dades, que és una col·lecció discreta d'informació, normalment sobre alguna cosa específica. Per exemple, un analista de dades pot utilitzar dades per respondre preguntes específiques per a un negoci minorista, com ara:

- "Quins són els nostres productes més venuts?"

- "En quines èpoques de l'any les vendes arriben al màxim?"

Explorem un exemple d'anàlisi de dades. Suposem que sou un gerent de cinema i teniu informació o "dades" sobre la venda d'entrades durant l'últim any. Exemples d'aquestes dades inclouen la informació següent:

- Pel·lícules projectades durant l'any

- La data i l'hora de cada projecció

- El nombre de persones que van assistir a cada projecció

- Els grups d'edat dels assistents a cada projecció

- Les crispetes i begudes venudes per a cada projecció

Dades


## Pàgina 6 del PDF

L'anàlisi de dades és similar a ser detectiu. Analitzeu les dades per cercar patrons i estadístiques. Per exemple, és possible que les pel·lícules d'animació a la tarda tinguin més assistents que les que es mostren al vespre o que es venguin més crispetes de blat de moro durant les pel·lícules d'acció dels divendres a la nit. Amb aquests coneixements, podeu prendre millors decisions empresarials per a la vostra sala de cinema. Podeu programar pel·lícules d'animació a la tarda per maximitzar la venda d'entrades i emmagatzemar més crispetes de blat de moro per a les pel·lícules d'acció de divendres a la nit.

Per tant, l'anàlisi de dades consisteix a trobar patrons en les dades per prendre decisions informades.

Data Analytics

L’analítica de dades inclou una varietat de tècniques i processos destinats a utilitzar dades per donar suport a les decisions empresarials i predir resultats.

L'analítica de dades és l'aplicació de tècniques i processos per recopilar, analitzar i interpretar dades per identificar tendències, fer prediccions i millorar la presa de decisions.

L’analítica de dades és un enfocament més proactiu dissenyat per anticipar tendències (insights) i comportaments futurs basats en els passats. Sovint implica algoritmes automatitzats i conjunts de dades complexos per predir tendències futures. Per exemple, un professional de l'analítica de dades pot utilitzar dades per predir patrons de vendes futurs, predir la demanda de productes o identificar noves oportunitats de mercat.

De nou, imagina't com a gerent de cinema. Aquesta vegada, explorem com podeu utilitzar l'anàlisi de dades per agafar el que heu après de la vostra anàlisi de dades i ampliar-lo.

- Podeu segmentar les dades en funció de la temporada o de les productores de pel·lícules o recopilar dades d'una base de dades nacional de pel·lícules. A continuació, podeu aplicar tècniques de modelatge de dades o eines de visualització a aquestes dades per predir la popularitat de les properes pel·lícules.

- També podeu utilitzar eines analítiques per explorar la viabilitat d'un servei de "crispetes de blat de moro lliurades al vostre seient".

Amb l’analítica de dades, s'amplia l'abast per processar dades i utilitzar eines analítiques més enllà del que normalment passa en l'anàlisi de dades.

Dades


## Pàgina 7 del PDF

### Activitat 1: Distingir entre anàlisi de dades i analítica de dades

Dades


## Pàgina 8 del PDF

### Dades primàries i secundàries

Els analistes de dades classifiquen les dades de diverses maneres, com ara  mitjançant el mètode utilitzat per recollir dades. El mètode de recollida determina si les dades són d'un dels dos tipus:

- Primària

- Secundaria

### Dades primàries

Imagina que vols demanar pizza. Truques a la teva pizzeria preferida només per descobrir que el negoci està tancat permanentment! Necessites trobar un nou restaurant. Vols trobar un restaurant local amb la millor pizza al preu més raonable. Per ajudar-vos a prendre la teva decisió, pots utilitzar dades primàries.

Les dades primàries són dades que l'investigador o algú amb qui treballa directament recopila per als seus propis propòsits, com ara respondre a una pregunta relacionada amb el negoci. Els investigadors solen recopilar dades primàries mitjançant mètodes com enquestes, experiments, d'observacions o entrevistes.

Pots recopilar dades primàries sobre la pizza mitjançant els mètodes següents:

- Publica una enquesta a Facebook per sol·licitar l'opinió dels teus amics.

- Parla o "entrevista" amics per descobrir les seves opinions.

En cada cas, estàs recopilant les dades vosaltres mateixos. Amb les dades primàries, pots adaptar els mètodes de recollida al vostre objectiu. Per exemple, la teva enquesta de Facebook pot demanar als teus amics que enumerin no només la millor pizza local, sinó la millor pizza a l'estil de Blanes. Fins i tot pots controlar la qualitat de les dades. Si els entrevistats no tenen en compte el preu en les seves respostes, pots recordar-los que ho facin i tornar a preguntar.

La recollida de dades primàries té limitacions, com ara temps i cost. Pots fer una enquesta senzilla de Facebook en qüestió de minuts, però les enquestes formals i ben dissenyades requereixen més temps i recursos. Reptes similars s'apliquen a les entrevistes.

### Dades secundàries

Pensa en l'exemple de la pizza. Imagina que vols la teva pizza el més aviat possible i no tens temps per enquestar o entrevistar tots els teus amics per obtenir les seves opinions.

Pots confiar en dades secundàries.

Les dades secundàries són dades que una altra persona, departament, empresa o organització recull per als seus propis propòsits, no els de l'investigador. Els investigadors poden utilitzar dades secundàries per ajudar-los a assolir els seus objectius. Les fonts de

Dades


## Pàgina 9 del PDF

dades secundàries d'ús freqüent inclouen informes governamentals, bases de dades en línia i empreses privades.

Pots recopilar dades secundàries sobre pizza en línia mitjançant els mètodes següents.

- Llegir una varietat de ressenyes de clients.

- Comprovar les valoracions mitjanes dels clients, com ara 1-5 estrelles, i les valoracions de costos, com ara 1-4 signes de euro.

En cada cas, confies en dades secundàries proporcionades per una organització externa, com ara Yelp. L'organització recopila, organitza i publica les dades en línia per a un propòsit diferent, però us estalvia temps i esforç. I el nombre de ressenyes dels clients pot superar amb escreix el nombre d'opinions que podeu recollir a través d'enquestes o entrevistes. Així, obtindràs un conjunt d'opinions més gran i divers sobre les quals basar la teva decisió.

Però la comoditat de les dades secundàries té un preu. Per exemple, algunes dades poden ser irrellevants perquè no pots adaptar els resultats de la cerca als teus objectius específics.

Els clients poden basar les seves ressenyes en factors com el rendiment del servidor o l'estat de l'edifici, no en la qualitat, el tipus i el preu de la pizza.

### Característiques de les dades primàries i secundàries

Però, per què és important conèixer les característiques de les dades primàries i secundàries? En resum, les organitzacions han de recopilar el millor tipus de dades tenint en compte el seu temps i recursos. Les dades primàries poden proporcionar informació més útil si les organitzacions tenen el temps i el pressupost. En cas contrari, les organitzacions poden utilitzar dades secundàries perquè són més barates i fàcils de recopilar.

La taula següent resumeix les diferències entre les dades primàries i secundàries.

Dades primàries Dades secundàries

L'empresa recull les dades directament mitjançant mètodes com enquestes, experiments, d'observacions o entrevistes.

Una altra persona, departament, empresa o organització recull les dades i les presenta en fonts com ara informes governamentals i bases de dades en línia.

Les dades solen ser més precises i rellevants per a l'objectiu desitjat.

És possible que les dades no siguin tan precises o rellevants per a l'objectiu desitjat.

L'empresa pot personalitzar el procés de recollida de dades i controlar la qualitat de les dades.

És possible que l'empresa hagi de confiar en les dades recopilades per a un propòsit diferent i que les dades no satisfan completament les necessitats de l'empresa.

La recollida de dades pot ser més costosa i requereix més temps.

La recollida de dades pot ser més barata i ràpida.

Dades


## Pàgina 10 del PDF

### Activitat 2:  Distingir entre dades primàries i secundàries

Dades


## Pàgina 11 del PDF

### Dades quantitatives i qualitatives

### Què són les dades quantitatives?

Ets un aficionat al bàsquet que analitza les estadístiques dels jugadors o de l'equip per trobar patrons, correlacions i tendències en el rendiment? (Com vam veure l’any passat a la xerrada del club Salt).  Potser la cuina és la teva afició. Alguna vegada heu de calcular quanta farina, sucre, ous i aromes necessiteu per al nombre de magdalenes que posareu al forn? O sou un estudiant que revisa les vostres notes anteriors per determinar els punts necessaris per acabar el curs amb una bona nota?

Tots aquests números són exemples de dades quantitatives.

Les dades quantitatives, o dades numèriques, són dades directament mesurables de naturalesa numèrica. Les dades quantitatives són la columna vertebral de molts camps de recerca. Proporciona proves concretes i permet comparacions precises.

Per exemple, en la investigació biomèdica, les dades quantitatives tenen un paper crucial en els assajos clínics. Els assaigs clínics són estudis de recerca que ajuden els metges i investigadors a determinar si els nous tractaments, intervencions, fàrmacs o dispositius mèdics són segurs i efectius. Les dades numèriques recollides sobre variables com l'eficàcia del tractament o els resultats dels pacients ajuden els investigadors a avaluar l'eficàcia de les intervencions o mesurar la progressió de la malaltia.

Característiques de les dades quantitatives

Les dades quantitatives inclouen valors numèrics i s'emmagatzemen ordenadament en fulls de càlcul i bases de dades estàndard. Les dades quantitatives tenen diverses característiques definitòries que les fan adequades per a mètodes de recerca quantitatius, anàlisi estadística i processos de presa de decisions.

- Les dades quantitatives són inherentment numèriques, permetent càlculs matemàtics

i anàlisis estadístiques.

- Les dades quantitatives són precises, permetent comparacions, correlacions i

inferències estadístiques.

Dades


## Pàgina 12 del PDF

- Les dades quantitatives són objectives i imparcials, se centren en fets més que en

opinions o interpretacions.

Ús de dades quantitatives

Tot i que les dades quantitatives són objectives, això no vol dir que, com s'hagi d'utilitzar les dades hagi de ser sempre evident. Els analistes de dades encara tenen feina per fer… Per exemple, suposem que un assaig clínic mostra que el 70% dels participants que van prendre un placebo van respondre de manera similar als que van prendre un medicament en particular. Això vol dir que el medicament és ineficaç? Això vol dir que l'empresa que produeix el medicament hauria d'aturar més inversions? Vol dir que l'empresa hauria de fer més investigacions? Tot i que l'estudi va produir resultats quantitatius, s’ha de respondre a totes aquestes preguntes.

Tipus de dades quantitatives: discretes i contínues

Ara que coneixem què són les dades quantitatives, anem a veure els seus dos tipus principals:

- Discret

- Continu

Dades discretes Les dades discretes representen només elements específicament numerables. Per exemple, podeu comptar el nombre específic de persones en una sala d'espera, en un autobús o en una taula propera d'un restaurant.

Les dades discretes representen només elements específicament numerables. Per exemple, podeu comptar el nombre específic de persones en una sala d'espera, en un autobús o en una taula propera d'un restaurant.

Les dades discretes són dades quantitatives que inclouen enters o nombres enters, com ara 1, 2, 3, els seus homòlegs negatius -1, -2, -3 o fins i tot 0. Els valors són separats i diferents; No hi pot haver decimals ni fraccions.

Per exemple, el nombre d'estudiants en una classe són dades discretes. Pots tenir 30 o 42 estudiants, però no 32,5 estudiants. De la mateixa manera, pots tenir 8 o 10 cases en un carrer, però no 8,8 cases. Els nombres discrets també poden ser negatius. Podeu descriure els pisos sota el nivell del carrer com els pisos -1, -2 o -3. Però no trobareu el sòl -1.33.

Dades continues A diferència de les dades discretes, les dades continues poden contenir decimals o fraccions. Podeu subdividir-lo en molts decimals i mesurar-lo en una escala o continu.

Dades


## Pàgina 13 del PDF

Les dades continues són dades quantitatives que representen mesures de qualsevol valor dins d'un rang o interval especificat.

Les dades contínues poden adquirir valors infinits dins de l'interval especificat. Per exemple, imagineu que esteu generant un nombre aleatori entre 0 i 1. Amb dades contínues, podeu generar qualsevol nombre possible entre ells, com ara 0,11, 0,567 o 0,98765.

Les dades contínues poden incloure angles, alçada o altres mesures similars.

Tipus de dades contínues: Interval i relació

Ara que ja sabeu distingir entre dades discretes i contínues, heu de saber que hi ha dos tipus de dades contínues:

- Dades d'interval

- Dades de ràtio/proporció

Tant les dades d'interval com les de proporció es poden mesurar en una escala on cada punt està a la mateixa distància dels punts adjacents. Penseu en un rellotge de 12 hores. Les marques de les hores són numèriques i igualment espaiades. I entre qualsevol parell de marques horàries adjacents, trobareu quatre marques de minuts i segons igualment espaiades.

Però, què diferencia les dades d'interval i de proporció?

Les dades d'interval són dades contínues mesurades al llarg d'una escala on no existeix cap zero absolut o veritable. Un  zero absolut o veritable es refereix a l'absència de la propietat que esteu mesurant.  Les dades de ràtio o proporció si que existeix el zero.

Penseu en la temperatura mesurada en Fahrenheit. La diferència entre 90 ° F i 100 ° F és de 10 graus, que també és la diferència entre 10 ° F i 20 ° F.  El mateix s'aplica a Celsius.

Tanmateix, tot i que el número 20 és el doble de la mida del 10, 20 ° F no és necessàriament el doble de calent que 10 ° F.  Això es deu al fet que les escales Fahrenheit i Celsius no tenen zero absolut, que és necessari perquè les proporcions siguin significatives en una escala determinada. Si la temperatura és de 0 ° F o 0 ° C, això no vol dir que no hi hagi temperatura, sinó que és una temperatura de transició entre negativa i positiva. Cap temperatura es qualifica com "la temperatura mesurada com a res".

Un altre exemple és el cicle de 24 hores en un rellotge, que mesura l'hora del dia. Si ens fixem en la diferència entre les 13:00 i les 14:00, és exactament una hora, igual que la diferència entre les 23:00 i la mitjanit. Tanmateix, un rellotge no té un punt zero absolut o

Dades


## Pàgina 14 del PDF

veritable que signifiqui l'absència de temps: mitjanit (o 0:00 en un format de 24 hores) no vol dir que no hi hagi temps; en canvi, és el començament d'un nou dia.

### Activitat 3: Categoritzar les dades d'intervals i ràtios

### Què són les dades qualitatives?

Quan realitzeu una trucada amb el representant d'atenció al client d'una empresa, de vegades us fan una o dues preguntes de l'enquesta. Poden preguntar-vos per què heu trucat o si van resoldre totes les vostres preocupacions en aquell moment. En respondre a aquestes preguntes, proporcioneu a l'empresa dades qualitatives.

Les dades qualitatives, o dades categòriques, són dades descriptives que representen característiques no numèriques com ara aparences, experiències, opinions, comportaments, actituds o creences.

Les dades qualitatives poden ser informació en un formulari que demana el color dels ulls, com ara marró, blau i verd, o dades meteorològiques del telèfon, com ara assolellat, plujós o ventós. Les dades qualitatives també poden ser comentaris d'un client sobre el cafè, com ara "és excel·lent", "fa massa calor" o "és fort però massa fred".

No podeu comptar ni mesurar directament dades qualitatives, com ara l'opinió d'un client sobre la xocolata calenta a la cafeteria local. Les dades qualitatives se centren en les subtileses i matisos d'aquestes preguntes, oferint una comprensió més profunda de les

opinions dels clients.

Les dades qualitatives consisteixen en informació rica i descriptiva que captura l'essència de les experiències, opinions i comportaments. Els analistes recullen dades qualitatives mitjançant entrevistes, observacions i mètodes similars. Els analistes de dades utilitzen dades qualitatives per obtenir informació sobre els comportaments, actituds i preferències de les persones.

Les dades qualitatives no sempre signifiquen dades subjectives. Per exemple, el color dels ulls d'una persona té un valor objectiu: és cert o fals que els seus ulls són d'un color determinat. Tanmateix, les dades en si no són numèriques i no es poden mesurar ni analitzar numèricament. De vegades, les dades qualitatives s'anomenen dades categòriques perquè són dades que es poden posar en categories o grups en lloc de fórmules.

Dades


## Pàgina 15 del PDF

Característiques de les dades qualitatives

Les dades qualitatives ofereixen als investigadors l'oportunitat d'aprofundir en el context i capturar els matisos, experiències i significats associats amb el tema d'estudi. No es pot aconseguir aquesta profunditat d'informació només a través de dades quantitatives.

Les dades qualitatives tenen les següents característiques.

- Les dades qualitatives no són numèriques per naturalesa. Captura característiques

difícils de quantificar.

- Les dades qualitatives són descriptives i conceptuals. Proporciona una comprensió

rica del context i la complexitat de les dades.

- Les dades qualitatives són subjectives. Captura les experiències i perspectives

d'individus o grups.

Les dades qualitatives poden incloure respostes contextuals d'una sola paraula, respostes explicatives basades en text o ambdues.

Descobrim com un analista de dades en comerç electrònic pot utilitzar enquestes de resposta contextual d'una sola paraula. En aquest exemple, una empresa de comerç electrònic busca comentaris dels clients sobre un producte nou. Aquí, s'ha demanat al client que seleccioni la resposta d'una sola paraula que millor descrigui la seva opinió sobre diversos aspectes del nou producte.

Dades


## Pàgina 16 del PDF

Les enquestes de resposta contextual d'una sola paraula permeten als clients proporcionar comentaris sobre el que els agrada o no els agrada d'un producte sense entrar en detalls.

Les respostes de context d'una sola paraula es poden proporcionar a l'enquesta com es demostra aquí o configurar-les per permetre als participants oferir la seva pròpia resposta de context d'una sola paraula. De qualsevol manera, un analista de dades pot utilitzar aquesta informació per analitzar tendències i sentiments, identificant temes comuns i punts de retroalimentació que podrien no ser evidents només a través de dades numèriques.

Mitjançant l'agregació de respostes d'una sola paraula, els analistes de dades desenvolupen una imatge més clara de la satisfacció del client i les àrees que necessiten millores. Aquests coneixements poden conduir a decisions empresarials més efectives i millorar la participació del client.

Tipus de dades qualitatives: nominals i ordinals

Els analistes de dades classifiquen les dades qualitatives en dos tipus:

- Dades nominals

- Dades ordinals

Dades


## Pàgina 17 del PDF

Dades nominals Les dades nominals poden tenir valors com ara ulls marrons, ulls blaus, ulls avellana o ulls verds. Tingueu en compte que els valors no són numèrics i les diferències en els valors no són numèriques.

Les dades nominals són dades agrupades en categories que no tenen valor numèric natural, ordre o classificació.

Els analistes poden agrupar les dades nominals en categories, però les dades nominals no tenen un ordre o jerarquia significatius. De vegades, els analistes de dades assignen valors numèrics a cada element de dades nominal anomenat per solucionar aquesta limitació i crear un model de dades. Tot i així, aquestes xifres no tenen cap significat.

Representen una manera d'organitzar o ordenar les dades.

Dades ordinals Les dades ordinals contenen valors que inclouen termes com molt probable i improbable. Tot i que els elements de text no són numèrics, aquests termes tenen valor i un ordre de valor, també conegut com a ordre de magnitud.

Les dades ordinals són dades agrupades en categories que tenen un ordre natural o basat en l'escala.

Com fan amb les dades nominals, els analistes de vegades assignen números a les dades ordinals. Els analistes utilitzen preguntes de dades ordinals per ordenar respostes qualitatives i no numèriques, com ara opinions sobre un servei, en respostes mesurables.

Imagina que ets el gerent d'una cafeteria. T'interessa saber quin cafè agrada més als teus clients. Per esbrinar-ho, creeu una enquesta que enumera les cinc begudes de cafè més populars. La vostra enquesta demana als clients que indiquin amb quina freqüència demanen cada cafè i classifiquin les seves preferències.

Dades


## Pàgina 18 del PDF

### Dades estructurades i no estructurades

### Què són les dades estructurades?

Les dades estructurades presenten la informació d'una manera ordenada i organitzada.

Compareu-ho amb endreçar una habitació desordenada i posar-ho tot al seu lloc. Les dades estructurades faciliten la cerca i la comprensió de la informació.

Les dades estructurades són dades, normalment caracteritzades com a quantitatives, ben organitzades i fàcilment llegides pels ordinadors.

Podeu introduir fàcilment dades estructurades a les columnes del full de càlcul. Per exemple, penseu en una taula ben organitzada que enumera diferents tipus i quantitats de fruites. Podeu introduir el tipus de fruita en una columna i el número de cada fruita en una segona columna. Aquesta estructura us ajuda a trobar i analitzar ràpidament informació com ara el nombre de pomes, taronges i plàtans disponibles.

Els analistes de dades sovint treballen amb dades estructurades per respondre preguntes relacionades amb el negoci, com per exemple:

- Previsió d'ingressos: El departament de finances podria demanar la previsió

d'ingressos de l'any vinent.

- Tendències de clients: El departament de fabricació podria preguntar si l'empresa va

experimentar una tendència a la baixa o a l'alça en el nombre de queixes dels clients el mes passat.

Característiques de les dades estructurades

Les dades estructurades tenen característiques diferents que us poden ajudar a diferenciar-les d'altres tipus de dades. Explorem alguns dels indicadors clau:

Format coherent

Les dades estructurades normalment s'organitzen en un format tabular coherent i predefinit, com ara taules, fulls de càlcul o bases de dades.

Dades


## Pàgina 19 del PDF

Tipus de dades

Les dades estructurades s'associen amb tipus de dades clarament definits, com ara números, dates o text.

Model de dades

Les dades estructurades sovint segueixen un model de dades. Un model de dades és un diagrama de flux que mostra com s'estructuren les dades, com es connecten diferents peces d'informació i quines regles o limitacions s'apliquen a les dades.

Fitxers llegibles per màquina

Dissenyats intencionadament per a una fàcil lectura per part dels ordinadors, els fitxers llegibles per màquina són dades estructurades que normalment s'emmagatzemen en fitxers de text senzills, cosa que permet als ordinadors entendre-les i processar-les fàcilment.

Exemples de dades estructurades

Gairebé totes les empreses utilitzen dades estructurades. De fet, algunes indústries tenen l'obligació legal de fer un seguiment de tipus específics de dades estructurades. Per exemple, les companyies logístiques han de mantenir els registres dels conductors de camions, els fabricants farmacèutics han de mantenir les dades de fabricació i les escoles han de registrar les notes i l'assistència dels estudiants.

Els exemples següents destaquen els tipus de dades estructurades importants en diferents indústries.

Dades


## Pàgina 20 del PDF

Minoristes en línia Els minoristes en línia depenen de les dades dels clients per impulsar el negoci. Normalment emmagatzemen i fan un seguiment de les dades estructurades següents:

- El nombre de clients registrats

- El número de compte del client

- El nom i cognoms, l'adreça, la província o l'estat,         el país i el codi postal o postal del client

- El número de telèfon del client, inclòs el codi de país

- La informació de compra del client, inclòs el número d'article, el nombre d'articles, el preu, les dates de compra, els imports pagats i altra informació relacionada

Empreses fabricants La majoria de les empreses tenen dades de vendes i clients, i algunes empreses tenen dades de fabricació que emmagatzemen i supervisen.

Les empreses manufactureres supervisen de prop els següents elements de dades estructurades:

- Costos laborals

- Tarifes, impostos i despeses d'enviament

- Ingressos per producte

- Ingressos per país Empreses farmacèutiques Les empreses farmacèutiques supervisen els mateixos tipus de dades estructurades que altres fabricants. Per al compliment legal, les empreses farmacèutiques tenen requisits addicionals d'informes de dades estructurades i fan un seguiment dels elements de dades següents:

- Nom del medicament

- Informació del lloc de fabricació

- Costos de fabricació per píndola

- Dades de proves de drogues

- Dades d'eficàcia dels fàrmacs

Empreses de desenvolupament de programari Les empreses de desenvolupament de programari solen emmagatzemar, supervisar i analitzar les següents dades estructurades:

- Notes de la versió del programari

Dades


## Pàgina 21 del PDF

- Temps necessari per solucionar cada problema

- Nombre de versions de programari produïdes

- Números de revisió de programari

- Nombre de baixades d'aplicacions

Beneficis i limitacions de les dades estructurades

Ara enteneu les dades estructurades i coneixeu alguns exemples del sector. Podríeu pensar que les dades estructurades sempre són la millor opció: estan clarament organitzades i podeu afegir-les fàcilment a les bases de dades. Però té inconvenients.

Beneficis Limitacions

- Emmagatzemar, accedir i consultar dades estructurades fàcilment

- Actualitzar (afegir, editar i suprimir) dades ràpidament

- Realitza tasques de mineria de dades de manera eficient

- Proporciona intel·ligència empresarial eficaç i tangible

- Permet una major seguretat de les dades perquè una estructura clara fa que l'aplicació de les regles de seguretat sigui fàcil i automatitzable

- Construeix models analítics fàcilment

- La utilitat es limita al propòsit previst

- Requereix molt de temps i recursos per actualitzar-se quan canvien els requisits de dades

- Flexibilitat limitada per emmagatzemar tot tipus de dades

Dades


## Pàgina 22 del PDF

### Què són les dades no estructurades?

Les dades no estructurades són similars a un trencaclosques amb peces que falten i sense imatge com a orientació. Les eines i mètodes de dades convencionals lluiten per muntar el trencaclosques perquè es basen en instruccions clares i patrons definits. Necessites un pensament creatiu i enfocaments innovadors per descobrir els coneixements amagats en les dades no estructurades.

Les dades no estructurades són dades, normalment caracteritzades com a qualitatives, que no segueixen un format predefinit i no tenen cap organització o estructura integrada. Per tant, no pot ser processat i analitzat per eines i mètodes de dades que analitzen dades

estructurades.

Penseu en un missatge de text d'un amic, que és un exemple de dades no estructurades.

Intentar determinar la veritable intenció del teu amic pot ser un repte al principi. El missatge conté emocions i pensaments i no segueix una estructura específica, com ara una taula o un gràfic. Per entendre el significat del text, heu de llegir i interpretar les paraules, el context i el to.

Característiques de les dades no estructurades

Diverses característiques clau diferencien les dades no estructurades de les dades estructurades. Les dades no estructurades no encaixen perfectament en taules o bases de dades i no segueixen un model de dades.

Diversos formats de fitxer

Les dades no estructurades poden tenir diversos formats de fitxer, com ara text, imatges, vídeo o àudio.

Grans requisits d'emmagatzematge

Els formats de dades no estructurades poden tenir un gran volum o mida de fitxer, el que significa grans requisits d'emmagatzematge.

Anàlisi addicional

Les dades contenen informació valuosa que pot necessitar tècniques avançades d'anàlisi de dades per descobrir-les.

Exemples de dades no estructurades

Dades


## Pàgina 23 del PDF

Les dades no estructurades ofereixen flexibilitat i abasten diversos tipus de dades, com ara àudio, vídeos, imatges i text.

Exemples de tipus de dades no estructurades.

Les dades no estructurades ofereixen flexibilitat i abasten diversos tipus de dades, com ara àudio, vídeos, imatges i text.

Àudio

Els enregistraments d'entrevistes o discursos són exemples d'  arxius d'àudio. Aquests fitxers poden contenir informació valuosa, com ara entrevistes amb clients, discussions en grups de discussió o enregistraments de reunions importants. L'extracció d'informació dels fitxers d'àudio implica transcriure el contingut parlat i aplicar tècniques per entendre i extreure informació significativa.

Vídeo

Un exemple d'  arxius de vídeo són les imatges de les càmeres de vigilància. Les imatges poden contenir una gran quantitat d'informació, com ara els moviments, els comportaments i les interaccions de les persones. Aquests fitxers de vídeo no estan estructurats perquè no s'adhereixen a un format o organització específics. L'extracció d'informació útil de les dades de vídeo requereix tècniques avançades, com ara la visió per ordinador i l'anàlisi de vídeo.

Imatges

Les fotografies de vacances són exemples d'imatges. En una col·lecció de fotos, cada imatge conté molta informació visual, però les dades de les imatges no estan estructurades.

Processant i analitzant aquestes imatges, podeu obtenir informació sobre els llocs visitats, les activitats realitzades i els records capturats durant les vacances.

Text

Les publicacions a les xarxes socials són exemples de text. Els usuaris comparteixen aquestes publicacions basades en text en plataformes com X (abans Twitter) i Facebook.

Aquests llocs no tenen una estructura estandarditzada. En analitzar aquestes publicacions, les empreses poden entendre les opinions, tendències i preferències dels clients per informar la seva presa de decisions i millorar els productes o serveis.

Beneficis i limitacions de les dades no estructurades

Abans de decidir si voleu incloure dades no estructurades a l'anàlisi, reviseu els avantatges i les limitacions de les dades no estructurades.

Dades


## Pàgina 24 del PDF

Beneficis Limitacions

- Captura informació

complexa, matisada i nativa

- Es pot recollir de manera

ràpida i senzilla

- Dificulta la gestió de dades a causa

del gran volum de dades i els formats indefinits

- Requereix eines especialitzades per

gestionar

### Distingir entre dades estructurades i no estructurades

Ara que enteneu les característiques de les dades estructurades i no estructurades, utilitzem una analogia senzilla per explorar més sobre com distingir les dues. Penseu en les dades estructurades i no estructurades com a articles domèstics.

Dades estructurades

Imagineu les dades estructurades com a articles domèstics que tenen llocs d'emmagatzematge específics. Per exemple, llibres disposats alfabèticament en una prestatgeria, plats ordenadament apilats als armaris de cuina o roba ben penjada en un armari.

Aquesta organització us permet identificar i accedir ràpidament a aquests elements sempre que sigui necessari.

En termes digitals, les dades estructurades es refereixen a la informació que s'organitza i formata sistemàticament, com ara en bases de dades o fulls de càlcul. Les dades estructurades inclouen entrades com noms, dates i adreces que es poden ordenar o cercar fàcilment.

Dades no estructurades

Les dades no estructurades, en canvi, són similars a la barreja eclèctica d'articles que podríeu emmagatzemar en un garatge, o el famós "calaix de sastre". Penseu en articles com cartes antigues, records aleatoris o mobles voluminosos, diversos i que no s'ajusten a un esquema organitzatiu estàndard. Tot i que poden ser més difícils de categoritzar o trobar, encara tenen un valor individual significatiu.

Dades


## Pàgina 25 del PDF

Digitalment, les dades no estructurades poden ser correus electrònics, publicacions a les xarxes socials i contingut multimèdia com vídeos i fitxers d'àudio. Aquest tipus de dades no s'adapta perfectament als formats de bases de dades tradicionals, però és ric en informació crítica per a l'anàlisi.

Les dades estructurades són similars a articles domèstics ben organitzats, fàcilment accessibles i fàcils de gestionar. Les dades no estructurades, que s'assemblen al contingut d'un espai desordenat, requereixen més esforç per filtrar-les, però també poden revelar informació valuosa quan s'exploren. Tots dos tipus de dades són importants i, quan s'analitzen de manera eficaç, poden proporcionar beneficis significatius.

### Activitat 4: Dades estructurades i no estructurades

Dades


## Pàgina 26 del PDF

### Exemple: Administració Aeronàutica i Espacial de Mart

A continuació, coneixereu les empreses que utilitzen diversos tipus de dades com a part de les seves operacions diàries. Començareu llegint sobre l'Administració Aeronàutica i Espacial de Mart (MASA).

Antecedents

MASA planteja i desenvolupa un pla perquè els humans visquin a Mart. L'empresa té com a objectiu convertir-se en la primera empresa a crear un assentament a Mart. Assolir aquest objectiu requereix una investigació i una recollida de dades increïbles. MASA ha de recollir dades sobre tots els aspectes del projecte. Amb vides humanes en joc, MASA també ha d'analitzar amb precisió les dades per a llançaments exitosos, habitatge i sostenibilitat.

Categories de tipus de dades

Reviseu els següents tipus de dades relacionades amb el llançament que MASA té previst recopilar. Tingueu en compte que aquests elements de dades formen part de més d'un tipus de dades.

Dades

Primària o secundària

Quantitatiu o qualitatiu

Estructurat o no estructurat

Velocitat de llançament de coets

Primari Quantitatiu Structured

Estadístiques de consum de combustible

Primari Quantitatiu Structured

Dades de càrrega útil Primari Quantitatiu Structured

Patrons meteorològics

Secundari

Quantitatiu

Structured

Densitat de deixalles espacials Secundari

Quantitatiu

Structured

Forces gravitatòries Secundari Quantitatiu Structured

Càlculs de distància Secundari Quantitatiu Structured

Vídeo de sobrevol Primari Qualitatiu No estructurat

Transmissions de ràdio Primari Qualitatiu No estructurat

Explorem la raó d'algunes d'aquestes classificacions.

Dades


## Pàgina 27 del PDF

Per què les dades de velocitat de llançament de coets es classifiquen com a dades primàries?

MASA té àmplies dades sobre llançaments de coets en els seus repositori de dades, que es remunten als seus primers dies d'experimentació. La companyia està investigant i recopilant dades sobre la velocitat de llançament de coets de les seves pròpies fonts, exclusivament per al propòsit de la seva iniciativa actual. Les dades que un investigador o empresa recopila per als seus propis objectius empresarials són dades primàries.

Per què es classifica la densitat de deixalles espacials com a dades quantitatives?

Els planificadors de la missió han d'estimar les possibilitats que un vehicle espacial xoqui amb les deixalles i determinar les precaucions a prendre si es produeix una col·lisió. Per fer-ho, els planificadors necessiten dades numèriques sobre les deixalles espacials.

Aquestes dades inclouen el nombre d'objectes que un vehicle pot trobar a diferents altituds.

Les dades de naturalesa numèrica que es poden mesurar directament són dades quantitatives.

Per què es classifiquen les imatges de vídeo com a dades no estructurades?

Els vídeos no segueixen un format estàndard. Podeu emmagatzemar vídeos com a fitxers, però no podeu organitzar les dades de vídeo en un format tabular net com podeu fer amb els números. Les dades que no segueixen un format predefinit i no tenen cap organització o estructura integrada són dades no estructurades.

### Activitat 5: Justificar fonts de dades

Dades


## Pàgina 28 del PDF

### Habilitats necessàries en la gestió de dades (per posar al currículum)

- Resolució de problemes

o Determinar per què una empresa pot optar per utilitzar dades primàries o

secundàries per prendre decisions empresarials clau

- Pensament crític

o Distingir entre dades quantitatives i qualitatives

o Identificar el tipus de dades

- Pensament analític, atenció al detall

o Distingir entre anàlisi de dades i anàlisi de dades

o Distingir entre dades estructurades i no estructurades

- Pensament analític

o Categoritzar les dades d'interval i proporció

o Categoritzar dades ordinals i nominals

o Aplicar els coneixements de dades quantitatives i qualitatives a un escenari

empresarial

- Recerca, mentalitat de creixement

o Identificar els recursos disponibles per a la superació personal

o Explorar i definir habilitats de pensament crític i creatiu

- Resolució de problemes, comunicació

o Identificar recursos que us poden ajudar a desenvolupar o millorar les vostres

habilitats

- Atenció al detall, pensament creatiu

o Identificar i enumerar exemples de dades no estructurades

- Pensament analític, agilitat d'aprenentatge

o Exploreu com les empreses utilitzen dades estructurades i no estructurades

per gestionar el negoci

- Pensament analític, pensament crític

o Analitza el tipus de dades que necessita l'empresa

o Justificar la selecció del tipus de dades

Dades


## Pàgina 29 del PDF

- Pensament crític, pensament creatiu

o Justificar la inclusió o exclusió de dades i les seves fonts en funció de les

característiques de les dades

### Resum

### Bibliografia

Per explorar més en profunditat els conceptes tractats en aquest mòdul, consulteu aquests recursos:

- Investigació qualitativa versus quantitativa: mètodes i anàlisi de dades - En aquest

article, l'investigador i educador de psicologia Saul Mcleod descriu dades quantitatives i qualitatives i mètodes de recerca.

- 4 tipus de dades: nominals, ordinals, discrets i continus - Aquest article de Great

Lake Services proporciona informació de fons i exemples de dades nominals, ordinals, discretes i contínues.

Dades


## Pàgina 30 del PDF

- Dades estructurades versus no estructurades: quina diferència hi ha?  – En aquest

article, els experts d'IBM Cloud comparen els pros i els contres de les dades estructurades i no estructurades.

Dades

---

*Font: material docent indicat a la capçalera. Adaptació per a estudi personal.*
