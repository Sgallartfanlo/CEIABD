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

### Objectius

- Entendre què són les dades i per què són fonamentals per a les empreses

- Diferenciar Data Analysis i Data Analytics

- Distingir dades primàries i secundàries

- Diferenciar dades quantitatives (discretes/contínues, interval/ràtio) i qualitatives (nominals/ordinals)

- Distingir dades estructurades i no estructurades, amb els seus beneficis i limitacions


## Pàgina 3 del PDF

- Salut i automoció: diagnòstic mèdic i navegació de vehicles autònoms

- Comerç, finances i entreteniment: informació valuosa per a la presa de decisions

- Les dades resolen problemes: els analistes recopilen, netegen i transformen dades per respondre "què ens diuen les dades?"

### Què són les dades?

Definició

Qualsevol informació que es pugui recopilar, analitzar i interpretar per prendre decisions. Les dades són una col·lecció d'informació: des del nombre de cases al carrer fins a la temperatura diària o les estadístiques d'un rellotge intel·ligent.


## Pàgina 4 del PDF

### Per què són importants les dades?

Valor per als negocis

Les dades són un dels actius més valuosos de les organitzacions. Els insights de dades ajuden a:

- Millorar les operacions

- Entendre millor els clients

- Impulsar l'eficiència i reduir costos

- Augmentar els beneficis

- Trobar noves innovacions

Un impacte més enllà del negoci

Les dades poden salvar vides: ONG, governs i institucions acadèmiques les utilitzen per abordar reptes globals com la pobresa, el canvi climàtic, les malalties, la desigualtat i el terrorisme.

Els analistes de dades segueixen un procés de recollida, neteja i transformació per obtenir informació i prendre decisions més ben informades.


## Pàgina 5 del PDF

### Quantes dades hi ha?

### 2,5 trilions

de bytes de dades generats cada

dia al món

### 180+ zettabytes

previstos per al 2026 (creixement

exponencial)

### 3.000 M min.

de trucades a Teams cada dia

### 333,2 mil M

de correus electrònics enviats

diàriament

El creixement de les dades és exponencial: l'any 2020 es va assolir un nou màxim a causa de la pandèmia de la COVID-19, amb més gent treballant, estudiant i consumint entreteniment des de casa.


## Pàgina 6 del PDF

### Data Analysis i Data Analytics

Data Analysis (passat)

Procés d'examinar, netejar, transformar i modelar dades per trobar informació útil i donar suport a la presa de decisions.

Respon preguntes específiques: "Quins són els nostres productes més venuts?"

Exemple: un gerent de cinema analitza les vendes d'entrades per trobar patrons (pel·lícules d'animació a la tarda, crispetes en pel·lícules d'acció).

Data Analytics (futur)

Aplicació de tècniques i processos per identificar tendències, fer prediccions i millorar la presa de decisions de manera contínua.

Enfocament proactiu: anticipa tendències i comportaments futurs.

Exemple: el mateix gerent de cinema utilitza modelatge de dades per predir la popularitat de pel·lícules futures.


## Pàgina 7 del PDF

### Dades primàries i secundàries

Dades primàries

Dades que l'investigador (o algú amb qui treballa) recopila directament per als seus propis propòsits, mitjançant enquestes, experiments, observacions o entrevistes.

Exemple: publicar una enquesta a Facebook o entrevistar amics per triar la millor pizzeria.

Avantatge: es pot adaptar la recollida a l'objectiu i controlar-ne la qualitat.

Limitació: requereix més temps i cost.

Dades secundàries

Dades que una altra persona, empresa o organització recull per als seus propis propòsits (informes governamentals, bases de dades en línia, empreses privades).

Exemple: llegir ressenyes de clients a Yelp per triar restaurant.

Avantatge: estalvia temps i sol oferir un volum més gran.

Limitació: pot ser menys rellevant o precisa per al teu objectiu.


## Pàgina 8 del PDF

### Primàries vs. secundàries: comparativa

Dades primàries

Dades secundàries

L'empresa recull les dades directament (enquestes, experiments, observacions, entrevistes).

Una altra persona/empresa/organització les recull (informes governamentals, bases de dades en línia).

Solen ser més precises i rellevants per a l'objectiu desitjat.

Poden no ser tan precises o rellevants per a l'objectiu desitjat.

Es pot personalitzar la recollida i controlar-ne la qualitat.

Cal confiar en dades recollides amb un propòsit diferent.

Recollida més costosa i que requereix més temps.

Recollida més barata i ràpida.


## Pàgina 9 del PDF

- Numèriques: permeten càlculs matemàtics i anàlisis estadístiques

- Precises: permeten comparacions, correlacions i inferències estadístiques

- Objectives: se centren en fets, no en opinions

### Dades quantitatives

Definició

Dades numèriques, directament mesurables. Són la columna vertebral de molts camps de recerca (p. ex. assajos clínics): proporcionen proves concretes i permeten comparacions precises.


## Pàgina 10 del PDF

### Dades discretes i contínues

Dades discretes

Elements específicament numerables: enters (1, 2, 3...) o els seus homòlegs negatius. No poden tenir decimals ni fraccions.

Exemple: nombre d'estudiants d'una classe (30, no 32,5) o pisos d'un edifici (-1, -2, però mai -1,33).

Dades contínues

Mesures de qualsevol valor dins d'un rang, amb valors infinits possibles (poden incloure decimals o fraccions).

Exemple: generar un nombre aleatori entre 0 i 1 (0,11 / 0,567 / 0,98765) o mesures d'angle o alçada.

Es divideixen en dades d'interval i de ràtio.


## Pàgina 11 del PDF

### Dades d'interval i de ràtio

Totes dues es mesuren en una escala amb punts equidistants. La diferència clau és l'existència d'un zero absolut: l'absència total de la propietat mesurada.

Dades d'interval — sense zero absolut

Exemple: la temperatura en °F o °C. La diferència entre 90° i 100° és de 10 graus, igual que entre 10° i 20°. Però 20°F no és el doble de calent que 10°F, perquè 0° no significa "absència de temperatura".

Dades de ràtio — amb zero absolut

Exemple: un rellotge de 24 hores. La diferència entre les 13:00 i les 14:00 és una hora, com entre les 23:00 i la mitjanit. Tot i així, les 0:00 no signifiquen "absència de temps", sinó l'inici d'un nou dia.


## Pàgina 12 del PDF

- No numèriques: capturen característiques difícils de quantificar

- Descriptives i conceptuals: proporcionen una comprensió rica del context

- Subjectives: capturen experiències i perspectives d'individus o grups

### Dades qualitatives

Definició

Dades descriptives (o categòriques) que representen característiques no numèriques: aparences, experiències, opinions, comportaments o creences. No sempre són subjectives (p. ex. el color d'ulls és objectiu, però no numèric).


## Pàgina 13 del PDF

### Dades nominals i ordinals

Dades nominals

Categories sense valor numèric natural, ordre o classificació.

Exemple: color dels ulls (marró, blau, avellana, verd). Es poden assignar números per organitzar-les, però aquests números no tenen cap significat d'ordre.

Dades ordinals

Categories amb un ordre natural o basat en una escala.

Exemple: "molt probable" / "improbable", o una enquesta que demana classificar la preferència entre cinc tipus de cafè. Els termes no són numèrics, però sí que tenen un ordre de magnitud.


## Pàgina 14 del PDF

### Dades estructurades

Definició

Dades ben organitzades i fàcilment llegides pels ordinadors (normalment quantitatives). Es poden introduir directament a columnes de fulls de càlcul o bases de dades.

Exemple: previsió d'ingressos (finances) o tendències de queixes de clients (fabricació).

Característiques clau

- Format coherent: taules, fulls de càlcul, bases de dades

- Tipus de dades clars: números, dates, text

- Segueixen un model de dades (diagrama de com es connecten i quines regles apliquen)

- Fitxers llegibles per màquina: fàcils de processar per ordinadors


## Pàgina 15 del PDF

### Exemples de dades estructurades per sector

Minoristes en línia

Nombre de clients, número de compte, adreça, telèfon, historial de compres.

Empreses fabricants

Costos laborals, tarifes i impostos, ingressos per producte i per país.

Empreses farmacèutiques

Nom del medicament, lloc de fabricació, dades de proves i eficàcia.

Desenvolupament de programari

Notes de versió, temps de resolució d'incidències, baixades d'apps.


## Pàgina 16 del PDF

### Dades estructurades: beneficis i limitacions

Beneficis

- Emmagatzemar, accedir i consultar fàcilment

- Actualitzar (afegir, editar, suprimir) ràpidament

- Mineria de dades eficient

- Intel·ligència empresarial tangible

- Més seguretat: regles fàcils d'automatitzar

- Models analítics fàcils de construir

Limitacions

- Utilitat limitada al propòsit previst

- Actualitzar-les davant de nous requisits requereix temps i recursos

- Flexibilitat limitada per emmagatzemar tot tipus de dades


## Pàgina 17 del PDF

### Dades no estructurades

Definició

Dades (normalment qualitatives) que no segueixen un format predefinit ni tenen organització integrada. No es poden processar amb les eines habituals de dades estructurades.

Àudio

Enregistraments d'entrevistes o

reunions.

Vídeo

Imatges de càmeres de vigilància.

Imatges

Fotografies (p. ex. de vacances).

Text

Publicacions a xarxes socials.


## Pàgina 18 del PDF

### Estructurades vs. no estructurades

No estructurades: beneficis

- Capturen informació complexa, matisada i nativa

- Es poden recollir de manera ràpida i senzilla

No estructurades: limitacions

- Difícil gestió pel gran volum i formats indefinits

- Requereixen eines especialitzades d'anàlisi

Analogia de la casa: les dades estructurades són com articles endreçats en un lloc fix (llibres alfabètics, roba penjada); les no estructurades són com un "calaix de sastre" — valuoses, però més difícils de trobar i organitzar.


## Pàgina 19 del PDF

### Cas pràctic: MASA — assentament a Mart

MASA (Administració Aeronàutica i Espacial de Mart) recull dades sobre tots els aspectes del projecte per garantir llançaments segurs. Un mateix element de dada pot pertànyer a més d'una categoria alhora.

Dada

Primària/Secundària

Quantitativa/Qualitativa

Estructurada/No estructurada

Velocitat de llançament de coets

Primària

Quantitativa

Estructurada

Patrons meteorològics

Secundària

Quantitativa

Estructurada

Densitat de deixalles espacials

Secundària

Quantitativa

Estructurada

Vídeo de sobrevol

Primària

Qualitativa

No estructurada

Transmissions de ràdio

Primària

Qualitativa

No estructurada


## Pàgina 20 del PDF

### Habilitats, resum i bibliografia

- Resolució de problemes i pensament crític: triar entre dades primàries/secundàries i identificar-ne el tipus

- Pensament analític: categoritzar dades d'interval/ràtio i nominal/ordinal en escenaris reals

- Atenció al detall: distingir dades estructurades i no estructurades i justificar-ne l'ús

---

*Font: material docent indicat a la capçalera. Adaptació per a estudi personal.*
