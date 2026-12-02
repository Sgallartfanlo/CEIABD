# Dades a l'empresa

**Mòdul:** M5074 — Sistemes de BigData  

> Apunts d’estudi amb síntesi, exemples complementaris i contingut textual del PDF reorganitzat per pàgines. Les dades numèriques i les previsions històriques del material no s’han actualitzat.

## Conceptes fonamentals

La procedència de les dades condiciona la capacitat de controlar-ne la qualitat, el cost i la rellevància. Les dades internes descriuen l'activitat pròpia; les externes aporten context del mercat. Interna/externa fa referència a l'organització, mentre que primària/secundària depèn del propòsit de la recerca.

| Font | Exemple | Decisió que permet orientar |
|---|---|---|
| Vendes | Historial de tiquets | Reposició de productes |
| Operacions | Inventari i producció | Detectar colls d'ampolla |
| Finances | Ingressos i despeses | Pressupost |
| Clients | Historial i comentaris | Segmentació |
| Empleats | Enquestes de satisfacció | Millorar processos |
| Externa pública | Estadístiques demogràfiques | Seleccionar mercats |
| Sindicada | Informe d'audiències compartit | Comparar públics |
| Tercers | Dades d'un proveïdor | Ampliar coneixement del mercat |
| Associació | Informació compartida amb un soci | Coordinar campanyes |

### Recollida manual i automatitzada

| Mètode | Quan convé | Risc principal |
|---|---|---|
| Enquesta | Preguntes comparables a molts participants | Biaix de resposta |
| Entrevista | Comprendre motivacions | Temps i interpretació |
| Observació | Registrar comportament | Biaix de l'observador |
| Continu | Variables que canvien constantment | Volum i cost |
| Intervals | Mesures periòdiques suficients | Perdre canvis entre mostres |
| Esdeveniments | Registrar una acció significativa | Configurar malament el desencadenant |
| Seguiment en línia | Entendre l'ús d'una aplicació | Privacitat i excés de dades |

Instrumentar significa preparar el sistema perquè registri dades automàticament. Per exemple, un servidor pot registrar una petició quan arriba, una sonda pot mesurar CPU cada minut i un monitor pot generar una alerta quan detecta una incidència. Cal definir què es registra, amb quina freqüència, on es desa i qui hi pot accedir.

### Cas resolt: Retail Corp

Per explicar una baixada de vendes, s'utilitzen dades internes (preus, inventari, comandes i devolucions) i externes (tendències de mercat i competència). Si hi ha moltes visites però poc estoc, la manca de disponibilitat és una hipòtesi; si també baixa la demanda del sector, pot existir un factor extern. Cal contrastar les hipòtesis amb dades, no confondre correlació amb causalitat.

### Integració

```mermaid
flowchart LR
 A[Fonts internes] --> C[Extracció]
 B[Fonts externes] --> C
 C --> D[Neteja i transformació]
 D --> E[Emmagatzematge]
 E --> F[Anàlisi i decisions]
```

L'especialista en integració defineix equivalències entre camps, resol formats incompatibles i valida els resultats. El recopilador obté i organitza dades, comprova errors i documenta la recollida.

## Repàs actiu

- Internes i primàries són sinònims exactes? No, són criteris diferents.
- Per què comprar dades sindicades? Per compartir costos, assumint que no són exclusives.
- Què diferencia el monitoratge continu del basat en esdeveniments? El primer registra de manera sostinguda, el segon davant d'un desencadenant.
- Per què combinar fonts? Per completar i contrastar la visió interna.
- Quin risc té el seguiment web? Recollir més informació de la necessària i incomplir els requisits de privacitat aplicables.


---

## Desenvolupament extens del material original

Aquesta part conserva el contingut textual de la font per facilitar el repàs detallat; els exemples de la síntesi anterior són ampliacions didàctiques.


## Pàgina 2 del PDF

### Objectius

- Distingir entre dades internes i externes: definició, tipus i avantatges

- Conèixer els mètodes manuals de recollida de dades: enquestes, entrevistes i observació

- Comprendre els mètodes automatitzats: monitoratge continu, d'intervals, basat en esdeveniments i seguiment en línia

- Diferenciar dades sindicades, de tercers i personalitzades

- Identificar sortides professionals relacionades amb la gestió de dades a l'empresa


## Pàgina 3 del PDF

### Què són les dades internes?

Definició

Informació que una organització genera i recopila dins de la seva pròpia estructura per a la presa de decisions, l'anàlisi i finalitats operatives.

Nota: sovint s'anomenen també dades primàries, tot i que el terme "primàries" es refereix al paper de les dades en la recerca, mentre que "internes" es refereix al seu origen.

Exemple

El departament de vendes d'una empresa minorista recopila dades internes sobre les compres dels clients: noms dels productes, imports de les transaccions i dades demogràfiques dels clients.

- Preferències: l'empresa identifica productes populars i patrons de compra

- Decisions basades en dades: optimitzar inventari, campanyes de màrqueting dirigides i millora de l'experiència del client


## Pàgina 4 del PDF

### Tipus de dades internes

Dades dels empleats

Rols laborals, productivitat, compromís i satisfacció

laboral.

Dades operatives

Volums de producció, nivells d'inventari, eficiència dels processos.

Dades financeres

Ingressos, despeses, marges de benefici,

pressupostos i previsions.

Dades de vendes

Volum de vendes i patrons de compra dels clients.

Dades de comunicació interna

Correu electrònic i missatgeria: col·laboració i flux

d'informació.

Dades de màrqueting

Anàlisi web, xarxes socials, comentaris i xifres de

vendes.

Dades dels clients

Perfils, historial de compres i comentaris.


## Pàgina 5 del PDF

### Avantatges de les dades internes

Rellevància

Adaptades a les necessitats i objectius únics de

l'empresa.

Rendició

Fomenten la responsabilitat i la transparència

internes.

Rendibilitat

Un mateix conjunt de dades serveix a diversos

equips.

Puntualitat

Disponibles als repositoris propis: anàlisi més

ràpida.

Confidencialitat

Informació exclusiva, no accessible als

competidors.

Control

L'empresa gestiona de prop la qualitat i la

precisió.


## Pàgina 6 del PDF

### Què són les dades externes?

Definició

Informació que una organització obté de fonts externes a la pròpia empresa.

Nota: també s'anomenen dades secundàries. "Externes" es refereix a la font; "secundàries", al seu paper en l'anàlisi.

Exemple

Un minorista de roba en línia recull dades externes (llocs web de la competència, informes de mercat, publicacions del sector) per identificar patrons de preus i tendències estacionals, i així ajustar la seva estratègia de preus.

- Permeten prendre decisions informades sobre l'ajust de l'estratègia de preus

- Ajuden a mantenir-se al capdavant de les tendències del mercat i les preferències dels clients


## Pàgina 7 del PDF

### Tipus de dades externes

Dades públiques

Accés obert i lliure (p. ex. dades demogràfiques governamentals). Sovint inclouen un acord de llicència a comprovar.

Dades de tercers

Una empresa recopila dades de diverses fonts i les ven a altres empreses (p. ex. una sabateria ven dades a una empresa de roba).

Dades sindicades

Una única font recopila i llicencia dades, i les posa a disposició de diverses empreses (p. ex. Nielsen amb audiències de TV).

Dades d'associació

Compartides entre dues o més empreses col·laboradores (p. ex. una plataforma d'e-commerce amb influencers).


## Pàgina 8 del PDF

### Avantatges de les dades externes

- Exhaustivitat: una visió més àmplia del rendiment, complementant o validant les dades internes

- Reducció de riscos: fonts més àmplies ajuden a prendre decisions més informades

- Competitivitat: visió més profunda dels competidors, el mercat i els clients

- Rendibilitat: evita haver de dur a terme estudis o enquestes costosos propis

- Innovació: noves idees i perspectives que estimulen la creativitat


## Pàgina 9 del PDF

### Cas pràctic: Retail Corp

Corporació multinacional de béns de consum que combina dades internes i externes per adaptar ràpidament les seves estratègies a les tendències del mercat.

Fonts de dades internes

- Base de dades centralitzada amb vendes, producció, màrqueting i comportament de clients

- Informes en temps real: nivells d'inventari, tendències de vendes, eficiència de producció, satisfacció del client

- Control del creixement d'ingressos, quota de mercat i rendibilitat

Fonts de dades externes

- Subscripció a proveïdors de dades: informes de mercat, tendències del sector, anàlisi de la competència

- Supervisió de xarxes socials i fòrums en línia

- Identificació de noves oportunitats de mercat (p. ex. productes ecològics)


## Pàgina 10 del PDF

### Mètodes de recollida de dades

Recollida manual

Recopilació d'informació mitjançant processos directes i pràctics, sense eines automatitzades.

+ Interacció personal i comprensió detallada de qüestions complexes

– Consumeix més temps i comporta més risc d'error humà

Recollida automatitzada

Ús d'eines i tecnologia per recopilar i processar dades.

+ Més ràpida i eficient; gestiona grans volums de dades

– Requereix instrumentar el mecanisme de recollida i planificar l'emmagatzematge


## Pàgina 11 del PDF

### Mètodes manuals de recollida de dades

Enquestes

Conjunts de preguntes específiques per

recopilar informació d'una mostra

representativa i entendre patrons i

tendències.

Entrevistes

Converses estructurades i atractives amb

participants per recollir coneixements,

opinions o experiències.

Observació

Tècnica en què s'observen i registren

comportaments o característiques dels

individus en un entorn realista.


## Pàgina 12 del PDF

### Mètodes automatitzats de recollida

La instrumentació consisteix a configurar equips o programari per registrar automàticament dades que després es poden analitzar per obtenir informació o prendre decisions. Els sistemes ho fan de quatre maneres bàsiques:

Monitoratge continu

Recull dades a un ritme ininterromput.

Seguiment en línia

Recull dades sobre l'activitat en línia dels usuaris.

Monitoratge d'intervals

Recull dades només a intervals regulars.

Recollida basada en esdeveniments

Recull dades quan es produeix un esdeveniment o desencadenant.


## Pàgina 13 del PDF

### Monitoratge continu

Exemple: una empresa de fabricació d'aliments controla contínuament la temperatura, la pressió o la densitat de l'oli de la màquina per identificar causa-efecte en la qualitat del producte i analitzar patrons històrics.

Avantatges

- Dades detallades: molts punts per analitzar tendències i establir alertes

- Emmagatzematge cronològic: es registra l'ordre temporal dels esdeveniments

- Facilitat d'anàlisi gràcies a la freqüència i l'ordre de les dades

Desavantatges

- Despeses addicionals de maquinari i programari per a l'automatització

- Processament, administració i costos addicionals (redundància, còpies de seguretat, alertes)

- Volum de dades que pot aclaparar l'anàlisi


## Pàgina 14 del PDF

### Monitoratge d'intervals

Exemple: una botiga programa el sistema de videovigilància perquè funcioni només de 1:00 a 5:00, l'interval horari amb més robatoris, estalviant costos de recollida i emmagatzematge.

Avantatges

- Dades detallades i emmagatzematge cronològic per a l'anàlisi de tendències

- Facilitat d'anàlisi gràcies a la freqüència regular

- Costos de recollida, emmagatzematge i administració més baixos que el monitoratge continu

Desavantatges

- Despeses addicionals de maquinari i programari

- Processament, administració i costos addicionals

- Possibilitat de perdre dades significatives si un esdeveniment crític passa fora de l'interval planificat


## Pàgina 15 del PDF

### Recollida de dades basada en esdeveniments

Exemple: el patró de despesa habitual amb targeta de dèbit (compres petites i regulars) canvia bruscament amb una compra electrònica cara i inusual. El banc detecta la desviació i bloqueja la targeta fins confirmar l'operació.

Avantatges

- Dades rellevants per al client: accions automàtiques després d'un esdeveniment inusual

- Més rendible que el monitoratge continu i d'intervals: menys emmagatzematge i gestió posteriors

Desavantatges

- Despeses addicionals de maquinari i programari per capturar i transmetre dades

- Processament, administració i costos addicionals

- Cal planificació i ajust acurats: triar bé quins esdeveniments instrumentar


## Pàgina 16 del PDF

### Seguiment en línia

Les eines web actuals poden controlar cada clic, desplaçament i acció d'un usuari en un navegador o app mòbil, ajudant les empreses a oferir millors serveis i millorar l'experiència de l'usuari.

Avantatges

- Dades detallades sobre el comportament dels clients

- Recollida passiva: no interromp l'activitat del client

- Suport per a models analítics sofisticats

Desavantatges

- Despeses addicionals de recollida, processament i emmagatzematge

- Requisits de permís: el client pot revocar el consentiment en qualsevol moment

- Cal planificació prèvia; si no, les dades poden ser aclaparadores


## Pàgina 17 del PDF

### Dades sindicades, de tercers i personalitzades

Sindicades

Definició

Una única font recopila, llicencia i posa a disposició

de diverses empreses (p. ex. Nielsen).

Avantatge clau

Redueix costos: es reparteixen entre molts

compradors.

Desavantatge clau

No exclusives: poc avantatge competitiu.

De tercers

Definició

Una empresa recull dades de diverses fonts i les

ven a altres empreses (corredors de dades).

Avantatge clau

Ajuden a identificar nous mercats i compradors

potencials.

Desavantatge clau

Control limitat sobre la metodologia de recollida.

Personalitzades

Definició

Recopilades i adaptades a les necessitats

específiques d'una empresa (p. ex. Netflix).

Avantatge clau

Màxima rellevància, precisió i avantatge competitiu.

Desavantatge clau

Cost elevat i temps de recollida més llarg.


## Pàgina 18 del PDF

### Dades personalitzades: el cas Netflix

Netflix recopila i analitza els hàbits de visualització i les preferències dels seus usuaris per crear recomanacions de contingut personalitzades per a cada usuari.

Com que té accés i control exclusius d'aquestes dades i no les comparteix amb els competidors, obté un avantatge competitiu significatiu en el mercat de l'entreteniment de vídeo.

Preguntes que un analista pot respondre amb dades personalitzades: tendències de comportament al llarg del temps · comparació amb la

competència en satisfacció del client · factors que influeixen en les decisions de compra.


## Pàgina 19 del PDF

### Sortides professionals

Especialista en integració de dades

- Recollida de dades de diverses fonts

- Transformació i neteja de dades

- Assignació de dades als camps correctes

- Processos ETL (extreure, transformar, carregar)

- Gestió de la qualitat de les dades

- Integració de sistemes i documentació

Recopilador de dades

- Adquisició de dades (enquestes, entrevistes, bases de dades)

- Entrada de dades en bases de dades o fulls de càlcul

- Control de qualitat i resolució d'incoherències

- Anàlisi bàsica per identificar tendències

- Preparació d'informes i visualitzacions


## Pàgina 20 del PDF

### Resum i bibliografia

- Les dades internes ofereixen rellevància, control i confidencialitat; les externes aporten exhaustivitat i visió competitiva

- La recollida pot ser manual (enquestes, entrevistes, observació) o automatitzada (monitoratge continu, d'intervals, basat en esdeveniments, seguiment en línia)

- Les dades sindicades, de tercers i personalitzades es diferencien pel grau d'exclusivitat, cost i rellevància per a l'empresa

Font principal: Dades a l'empresa (M5074_NF1_DOC00b) i BigData (M5074_NF1_DOC04a), Institut Sa Palomera, CE IA&BD, curs 2026/2027.

Recursos citats al document original: Harvard Business Review (Davenport i Redman) · EVAL Academy (biaix de mostreig) · Drive Research (dades sindicades) · IBM (Internet de les coses).

---

*Font: material docent indicat a la capçalera. Adaptació per a estudi personal.*
