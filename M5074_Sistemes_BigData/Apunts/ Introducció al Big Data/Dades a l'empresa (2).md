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

### Índex

### Què són les dades internes?

Tipus de dades internes

Avantatges de les dades internes

Què són les dades externes?

Tipus de dades externes

Activitat: Distingir entre tipus de dades externes

Avantatges de les dades externes

Activitat: Avaluar l'ús de les fonts de dades per part de Retail Corp

Mètodes de recollida de dades

Mètodes manuals de recollida de dades

Mètodes automatitzats de recollida de dades

Monitorització contínua

Monitorització d'intervals

Recollida de dades basada en esdeveniments

Seguiment en línia

Activitat: Avaluar dades personalitzades i de tercers (pas 2)

Aspectes destacats de la gestió professional: Especialista en integració de dades

Bibliografia

de Catalunya

Dades a l’empresa


## Pàgina 3 del PDF

### Què són les dades internes?

Suposem que sou un analista de dades d'una gran empresa. Se us ha assignat la tasca d'analitzar el rendiment de l'empresa en mètriques operatives clau. Com es troba la informació rellevant per fer l'anàlisi correctament? La clau rau en les dades internes que posseeixen les empreses. En examinar aquestes dades, les empreses poden entendre millor les seves operacions i el seu rendiment. També els ajuda a identificar àrees de millora.

Les dades internes són informació que una organització genera i recopila dins de la seva organització per a la presa de decisions, l'anàlisi i els propòsits operatius.

Nota: Les dades internes de vegades s'anomenen dades primàries. Tot i que els analistes de dades van utilitzar els termes indistintament, hi ha diferències subtils. Anomenar les dades "internes" generalment se centra només en l'origen de les dades relatives a l'organització que les va recollir. Anomenar les dades "primàries" se centra en el paper que juguen les

dades en la recerca.

Per exemple, el departament de vendes d'una empresa minorista recopila dades internes sobre les compres dels clients, inclosos els noms dels productes, els imports de les transaccions i les dades demogràfiques dels clients.

L'anàlisi d'aquestes dades internes ajuda a l'empresa d'aquestes maneres:

1. L'empresa obté informació sobre les preferències dels clients, identifica productes

populars i entén els patrons de compra.

2. Amb aquesta informació, l'empresa pot prendre decisions basades en dades, com

ara optimitzar l'inventari, crear campanyes de màrqueting dirigides i millorar l'experiència general del client.

Amb les dades internes, l'empresa pot adaptar eficaçment les seves estratègies per satisfer les demandes dels clients i augmentar les vendes.

### Tipus de dades internes

Les empreses depenen de diversos tipus de dades internes per impulsar l'èxit empresarial.

Des de dades financeres i de vendes fins a informació dels empleats i mètriques operatives, les dades internes proporcionen molts coneixements que ajuden les empreses a racionalitzar les operacions, optimitzar estratègies i millorar els resultats.

Anem a veure els tipus de dades internes i com aquestes fonts de dades ajuden les empreses a assolir els objectius empresarials:

de Catalunya

Dades a l’empresa


## Pàgina 4 del PDF

- Les dades dels empleats són informació sobre els rols laborals i el rendiment dels

empleats. Proporciona informació sobre la productivitat, el compromís i la satisfacció laboral o de l'empresa.

- Les dades operatives són informació sobre les operacions diàries de l'organització,

com ara els volums de producció o els nivells d'inventari. Proporciona informació sobre àrees com l'eficiència dels processos, el temps que triga la producció i fins i tot l'optimització de l'enviament.

- Les dades financeres són informació sobre el rendiment financer de l'organització,

com ara ingressos, despeses i marges de benefici. Proporciona informació sobre àrees com ara pressupostos, previsions i inversions.

- Les dades de vendes són informació sobre productes o serveis venuts, com ara el

volum de vendes i els patrons de compra. Proporciona informació sobre les preferències dels clients i les tendències del mercat.

- Les dades de comunicació interna són informació d'eines de comunicació com el

correu electrònic o els missatges instantanis. Proporciona informació sobre la col·laboració dels empleats i el flux d'informació.

- Les dades de màrqueting abasten una àmplia gamma d'informació, com ara l'anàlisi

del lloc web, la participació a les xarxes socials, els comentaris dels clients i les xifres de vendes. Ofereix informació sobre les preferències i el comportament dels consumidors, permetent a les empreses perfeccionar les seves estratègies de màrqueting, optimitzar el seu pressupost i millorar el rendiment general.

- Les dades dels clients són informació recopilada sobre les persones que han

comprat o utilitzen els productes i serveis d'una empresa. Inclou perfils, historial de compres i comentaris. Proporciona informació sobre les preferències o el comportament dels clients.

### Avantatges de les dades internes

Amb les dades internes, podeu adaptar els vostres mètodes de recollida a l'objectiu desitjat.

Per exemple, una enquesta als empleats pot demanar als treballadors que enumerin l'organització d'oficina més eficaç i la que fomenta més fàcilment la col·laboració. Fins i tot podeu controlar la qualitat de les dades. Si els entrevistats no tenen en compte els números del grup de treball a les seves respostes, podeu recordar-los que ho facin i tornar a preguntar. Això il·lustra el poder de les dades internes. Explorem més els avantatges d'aquest valuós recurs.

- Rellevància: Les empreses poden adaptar les dades internes a les seves necessitats

i objectius únics. Les dades internes ajuden les empreses a identificar els seus punts forts i febles específics i a prendre decisions informades sobre com millorar.

- Rendició: L'ús de dades internes fomenta una cultura de responsabilitat i

transparència. Amb les dades internes, les empreses poden mesurar el rendiment de l'empresa, el departament i l'individu i fer un seguiment del progrés cap als objectius.

- Rendibilitat: Les empreses solen recopilar dades internes per a mètriques clau i

diversos equips interns utilitzen les mateixes dades internes. Aquest enfocament

de Catalunya

Dades a l’empresa


## Pàgina 5 del PDF

proporciona una solució rendible perquè l'empresa abordi preguntes habituals entre els equips.

- Puntualitat: Les dades internes generalment estan disponibles als repositoris

d'emmagatzematge de dades de l'empresa, cosa que pot ajudar a millorar el temps que es necessita per analitzar les dades i prendre decisions.

- Confidencialitat: La confidencialitat de les dades internes proporciona un avantatge

competitiu en garantir que la informació sensible segueixi sent exclusiva de l'empresa, reduint les preocupacions sobre els competidors que accedeixen i utilitzen els mateixos coneixements.

- Control: Les empreses gestionen més de prop la qualitat i la precisió de les dades

internes, millorant la seva fiabilitat. Aquest control pot ajudar les empreses a donar forma i millorar les dades per satisfer les seves necessitats específiques de presa de decisions i desenvolupament d'estratègies.

de Catalunya

Dades a l’empresa


## Pàgina 6 del PDF

### Què són les dades externes?

Ara que esteu familiaritzat amb les dades internes, aprenem sobre la seva contrapart: les dades externes.

Alguna vegada has utilitzat una estació meteorològica domèstica?

Moltes persones utilitzen aquests dispositius per determinar la temperatura local, la pressió baromètrica, la humitat o altres aspectes del clima.

L'estació meteorològica mostra les mesures meteorològiques de la vostra ubicació a la pantalla i sovint a l'aplicació del vostre telèfon intel·ligent.

L'estació meteorològica també pot mostrar una previsió de cinc dies per a la vostra ubicació. Aquesta previsió prové de dades de previsió meteorològica externes. De fet, l'empresa que va fabricar l'estació meteorològica podria compartir les vostres dades meteorològiques locals amb aquest proveïdor de dades extern.

En accedir a fonts de dades externes, com ara dades meteorològiques locals, les empreses poden desbloquejar informació valuosa més enllà del que poden proporcionar només amb les seves dades internes.

Les dades externes són informació que una organització obté de fonts externes.

Nota: De la mateixa manera que les dades internes de vegades s'anomenen dades primàries, les dades externes són intercanviables amb el terme dades secundàries amb diferències subtils. El terme "dades externes" se centra en la font, mentre que "dades

secundàries" se centra en el paper que juguen les dades en l'anàlisi.

Penseu en un minorista de roba en línia que vulgui millorar la seva estratègia de preus de productes per seguir sent competitiu.

L'empresa recull dades externes de diverses fonts per recopilar informació sobre les tendències de preus de la competència.

Identifica patrons de preus i tendències estacionals analitzant dades de llocs web de la competència, informes d'investigació de mercat i publicacions del sector.

de Catalunya

Dades a l’empresa


## Pàgina 7 del PDF

Amb dades externes, el minorista pot prendre decisions informades sobre l'ajust de la seva estratègia de preus, assegurant-se que ofereix preus competitius alhora que maximitza els beneficis. Les dades externes també permeten al minorista mantenir-se al capdavant de les tendències del mercat i les preferències dels clients.

### Tipus de dades externes

Ara que ja sabeu què són les dades externes, aprendreu sobre els diferents tipus que podeu trobar.

- Les dades públiques són informació d'accés obert i lliure que qualsevol pot utilitzar,

compartir i redistribuir sense restriccions. Per exemple, els governs recopilen informació demogràfica sobre les seves poblacions, com ara edat, sexe, ingressos i nivells d'educació. Aquestes dades es posen a disposició del públic per a qualsevol persona per accedir-hi i utilitzar-les. És important tenir en compte que, tot i que les dades són obertes, la majoria de les dades públiques encara inclouen un acord de llicència, de manera que els analistes sempre haurien de comprovar la llicència abans d'utilitzar aquest tipus de dades.

- Les dades de tercers són informació que una empresa recopila de diverses fonts i

després ven a altres empreses.  Per exemple, una empresa de sabates pot vendre les dades dels seus clients a una empresa de roba. L'empresa de roba ara pot utilitzar aquestes dades per dirigir els seus esforços de màrqueting als clients de l'empresa de sabates.

- Les dades sindicades són informació que una única font recopila i llicència i després

posa a disposició de diverses empreses.  Per exemple, Nielsen, una empresa que recopila dades sobre diversos programes de mitjans com la televisió i els serveis de streaming, recull dades d'una mostra representativa de llars. Després, proporciona aquestes dades a les xarxes de televisió, anunciants i altres parts interessades. Amb aquestes dades, les xarxes i els anunciants poden prendre decisions estratègiques sobre la col·locació de la publicitat i la creació de contingut.

- Les dades d'associació són informació compartida entre dues o més empreses que

col·laboren per millorar la seva comprensió mútua, la presa de decisions i el rendiment empresarial.  Per exemple, una plataforma global de comerç electrònic col·labora amb diversos socis, com ara influencers i creadors de contingut.

L'empresa pot millorar les seves estratègies de màrqueting i ampliar la seva base de clients analitzant les dades compartides sobre referències i conversions de clients.

de Catalunya

Dades a l’empresa


## Pàgina 8 del PDF

### Activitat: Distingir entre tipus de dades externes

Ara que heu après sobre els diferents tipus de dades externes, apliqueu els vostres coneixements per fer coincidir el tipus de dades en funció d'un escenari.

Enunciats

1. Una empresa utilitza informació demogràfica recopilada pel govern per entendre

l'edat, el sexe, els ingressos i els nivells educatius del seu mercat objectiu. Una empresa de sabates ven les dades dels seus clients a una empresa de roba, que utilitza aquestes dades per dirigir els esforços de màrqueting als clients de l'empresa de sabates. Aquest escenari descriu dades externes classificades com a dades de tercers 2. Nielsen recull dades d'una mostra representativa de llars sobre diversos programes

de mitjans i proporciona aquestes dades a les xarxes de televisió i als anunciants.

Una plataforma global de comerç electrònic col·labora amb influencers i creadors de contingut, compartint dades sobre referències i conversions de clients per millorar les estratègies de màrqueting. Solucions

1 - Aquest escenari descriu dades externes classificades com a dades públiques

2 - Aquest escenari descriu les dades externes classificades com a dades sindicades

3 -Aquest escenari descriu dades externes classificades com a dades de third-party

de Catalunya

Dades a l’empresa


## Pàgina 9 del PDF

### Avantatges de les dades externes

Les organitzacions utilitzen dades externes per millorar el rendiment, reduir riscos i impulsar la innovació, avantatges que no necessàriament poden aconseguir només amb dades internes. Generar dades útils pot requerir molt de temps i cost. Les dades externes permeten a les empreses compartir la càrrega de recopilar dades útils i aprofitar l'experiència d'altres.

Explorem més de prop els avantatges de les dades externes.

- Exhaustivitat: Les dades externes donen a les empreses una imatge més àmplia i

completa del seu rendiment que les dades internes soles. Les empreses poden identificar tendències i patrons que no són evidents a partir de les seves dades internes. Les empreses també poden utilitzar dades externes per validar la informació existent, incloses les seves dades internes.

- Reducció de riscos: En incorporar dades externes a la seva anàlisi, les empreses

prenen decisions més informades. L'ús de fonts de dades més àmplies pot ajudar a reduir els riscos i millorar l'eficàcia de les estratègies corporatives.

- Competitivitat: Les dades externes poden donar a les empreses una visió més

profunda dels competidors, les tendències del mercat i els comportaments dels clients. Aquests coneixements ajuden les empreses a identificar noves oportunitats, obtenir un avantatge competitiu i mantenir-se al capdavant de les tendències del sector.

- Rendibilitat: En lloc de dur a terme estudis de recerca o enquestes costosos, les

empreses utilitzen fonts de dades externes existents. Fer-ho ajuda a reduir costos i millorar l'eficiència de la seva anàlisi.

- Innovació: Les dades externes sovint donen a les empreses noves idees i

perspectives. Pot estimular la innovació i la creativitat dins dels seus equips per desenvolupar nous productes o serveis, ajudant a les empreses a mantenir-se al capdavant de la corba.

de Catalunya

Dades a l’empresa


## Pàgina 10 del PDF

### Activitat: Avaluar l'ús de les fonts de dades per part de Retail Corp

Antecedents

Retail Corp és una corporació multinacional que produeix i ven diversos béns de consum, com ara aparells electrònics, electrodomèstics i productes de cura personal. L'empresa té presència global i opera a diversos països d'arreu del món. Retail Corp es manté a l'avantguarda del mercat de béns de consum gràcies a la seva capacitat per adaptar ràpidament les seves estratègies a les dinàmiques canviants. L'èxit de l'empresa rau en la seva gran comprensió de les preferències dels consumidors i les tendències del mercat, cosa que li permet introduir constantment productes innovadors que ressonen amb els clients.

Per exemple, quan va augmentar la demanda de dispositius domèstics intel·ligents, Retail Corp va capitalitzar ràpidament aquesta tendència, llançant una línia de gadgets d'avantguarda que ràpidament va guanyar força entre els consumidors experts en tecnologia. De la mateixa manera, quan la consciència ecològica es va convertir en un factor impulsor en les eleccions dels consumidors, Retail Corp va respondre llançant una gamma d'electrodomèstics d'eficiència energètica, establint-se com a líder en sostenibilitat dins de la indústria. Mitjançant l'ús de plataformes de xarxes socials, l'empresa identifica tendències virals i les integra ràpidament a les seves ofertes de productes. Aquest enfocament proactiu garanteix que Retail Corp segueixi sent rellevant i desitjable per al seu públic objectiu.

Darrere de l'agilitat i l'èxit de Retail Corp hi ha la seva astuta anàlisi de dades internes i externes. Aprofitant els coneixements de les dades de vendes, els comentaris dels clients, les tendències del mercat i les accions de la competència, l'empresa navega pel panorama competitiu amb precisió, evolucionant contínuament per satisfer les necessitats i desitjos canviants dels consumidors.

Fonts de dades internes

Retail Corp recopila i emmagatzema grans quantitats de dades internes sobre les seves vendes, producció, màrqueting i comportament dels clients. L'equip de dades de l'empresa dissenya un sistema que integra totes les seves dades internes en una base de dades centralitzada. El sistema permet a l'empresa accedir a dades en temps real i generar informes sobre les seves operacions. Per exemple, el sistema produeix informes sobre els

de Catalunya

Dades a l’empresa


## Pàgina 11 del PDF

nivells d'inventari, les tendències de vendes, l'eficiència de la producció i la satisfacció del client.

Retail Corp utilitza dades internes per controlar el creixement dels ingressos, la quota de mercat i la rendibilitat. L'equip directiu de l'empresa revisa periòdicament les dades i les utilitza per prendre decisions estratègiques. Per exemple, si les dades de vendes mostren una disminució de la demanda d'un producte concret, l'empresa podria reduir la producció o canviar la seva estratègia de màrqueting.

Fonts de dades externes

Retail Corp també utilitza dades externes per informar els seus processos de presa de decisions. L'empresa es subscriu a diversos proveïdors de dades que ofereixen informes d'investigació de mercat, tendències del sector i anàlisis de la competència. L'empresa també supervisa plataformes de xarxes socials i fòrums en línia per entendre el sentiment i el comportament dels clients.

Retail Corp utilitza dades externes per identificar noves oportunitats de mercat. Per exemple, si els informes d'investigació de mercat indiquen una demanda creixent de productes ecològics, l'empresa podria invertir en investigació i desenvolupament per produir aquests productes. L'empresa també utilitza dades externes per fer un seguiment de les activitats dels seus competidors i ajustar les seves estratègies en conseqüència.

Activitat: Avaluar l'ús de les fonts de dades per part de Retail Corp

de Catalunya

Dades a l’empresa


## Pàgina 12 del PDF

### Mètodes de recollida de dades

El vostre telèfon intel·ligent ha mostrat alguna vegada un anunci de producte per a un producte que acabeu d'investigar? Potser heu respost una enquesta en línia, heu valorat un producte en línia o heu respost algunes preguntes per a algú en un quiosc de botiga. Sigui com sigui, algú va recopilar i utilitzar aquestes dades per mostrar-vos anuncis orientats.

Les empreses poden recopilar les vostres dades mitjançant mètodes manuals o automatitzats.

- La recollida manual de dades generalment requereix més esforç humà, una

interacció més directa de persona a persona o de persona a grup i una documentació acurada.

- La recollida automatitzada de dades es basa en eines i tecnologia per recopilar i

processar dades. Els mètodes automatitzats solen ser més ràpids i eficients i poden gestionar grans volums de dades.

Tant la recollida de dades manual com la automatitzada tenen els seus avantatges i desavantatges. Els investigadors i les empreses han d'escollir el mètode adequat en funció dels seus objectius i recursos. Explorem els mètodes de recollida de dades manuals i automatitzats, començant pels mètodes manuals.

### Mètodes manuals de recollida de dades

La recollida manual de dades implica la recopilació d'informació mitjançant processos directes i pràctics sense l'ús d'eines o programari automatitzats. Aquest enfocament permet una interacció més personal i pot ser especialment útil en entorns on les eines digitals no són factibles o quan un analista necessita una comprensió detallada i matisada de qüestions complexes. No obstant això, pot consumir més temps i pot introduir un major risc d'error humà en la recollida i anàlisi de dades.

La recollida manual de dades inclou tres mètodes bàsics.

- Les enquestes són conjunts de preguntes específiques que s'utilitzen per recopilar

informació d'una mostra representativa de persones per entendre patrons, tendències i perspectives dins d'una població específica.

- Les entrevistes són converses estructurades i atractives amb els participants per

recollir coneixements, opinions o experiències sobre un tema o àrea de recerca.

- L'observació és una tècnica d'investigació on observeu i registreu els comportaments

o altres característiques dels individus en un entorn realista.

### Mètodes automatitzats de recollida de dades

Els mètodes automatitzats de recollida de dades solen ser més ràpids i eficients que els mètodes manuals. Impliquen l'ús d'eines i tecnologia per recopilar i processar dades.

L'automatització pot reduir les interrupcions i millorar les operacions comercials. Mitjançant

de Catalunya

Dades a l’empresa


## Pàgina 13 del PDF

un mètode manual, els analistes poden recopilar dades sobre gairebé qualsevol cosa. Els mètodes automatitzats, però, requereixen que l'investigador sigui capaç d'instrumentar el mecanisme pel qual està recopilant dades.

La instrumentació consisteix a configurar equips o programari per registrar automàticament quantitats físiques, comportaments o activitats, que després es poden analitzar per obtenir informació o prendre decisions. Per exemple, es pot instrumentar un lloc web per capturar dades sobre clics del ratolí, tocs i fins i tot moviments oculars. Aquestes dades poden ajudar els analistes a descobrir com la gent utilitza el seu lloc web i quin contingut és més valuós.

Els sistemes recopilen dades automàticament de quatre maneres bàsiques.

- El monitoratge continu recull dades a un ritme ininterromput.

- El seguiment en línia recull dades sobre l'activitat en línia dels clients.

- El monitoratge  d'intervals recull dades només a intervals regulars.

- La recollida de dades basada en esdeveniments només recull dades quan un

esdeveniment o desencadenant es produeix fora de la rutina habitual.

Monitorització contínua

A mesura que les empreses creixen, és possible que hagin de supervisar contínuament màquines, llocs web, equips de seguretat o qualsevol altra cosa que es pugui instrumentar.

Alguna cosa instrumentada per a la supervisió contínua envia un flux constant de dades a un dispositiu o ordinador dissenyat per capturar-les. Les dades recopilades d'aquesta manera no només ajuden a les organitzacions a entendre les tendències i patrons històrics, sinó que també ajuden a identificar esdeveniments inesperats.

El monitoratge continu recull dades a un ritme ininterromput.

Per exemple, considereu una empresa de fabricació d'aliments.

- Necessitats de dades

L'empresa pot controlar contínuament els paràmetres de la màquina, com ara la temperatura, la pressió o la densitat de l'oli.

- Aquestes dades ajuden a l'empresa a identificar la causa i l'efecte de determinats esdeveniments, com ara la qualitat dels productes de forn.

- Aquestes dades també ajuden a l'empresa a analitzar patrons històrics i proporcionen informació base que l'empresa pot utilitzar per investigar processos més eficients.

de Catalunya

Dades a l’empresa


## Pàgina 14 del PDF

- Recollida de dades

Com que el monitoratge continu requereix una recollida constant de dades, l'empresa ha d'implementar un sistema automatitzat per recopilar dades i lliurar-les a un emmagatzematge de dades fiable.

- Emmagatzematge de dades

Finalment, l'emmagatzematge de dades hauria de tenir prou capacitat per acomodar el flux continu de dades. Depenent del volum de dades que recopili l'empresa, és possible que hagi d'augmentar l'espai d'emmagatzematge de dades. Com que aquest enfocament recull moltes dades, els analistes han de disposar de procediments i mètodes per processar les dades relativament ràpidament i descartar les dades que no són útils. És possible que els paràmetres que no proporcionen cap valor analític a llarg termini només s'hagin de conservar durant uns dies, sobretot si la màquina no ha experimentat cap problema.

El monitoratge continu de dades és una pràctica essencial per a qualsevol organització que tracti diversos tipus de dades.

Els administradors de dades, que gestionen l'emmagatzematge de dades, han de tenir en compte el tipus i la freqüència de les dades entrants i planificar emmagatzemar-les per recuperar-les fàcilment. De vegades, les empreses implementen emmagatzematge redundant (sistemes de failover), plans de còpia de seguretat de dades i sistemes d'alerta en cas que alguna cosa vagi malament durant la recollida.

Les empreses haurien d'utilitzar el monitoratge continu si necessiten realitzar un seguiment en temps real o entendre tendències i patrons històrics.

Avantatges i desavantatges de la supervisió contínua

El monitoratge continu de dades ofereix molts avantatges i desavantatges.

Avantatges

- Dades detallades: el monitoratge continu proporciona nombrosos punts de dades per analitzar tendències i establir alertes.

- Emmagatzematge cronològic de dades: el monitoratge continu informa de les dades en l'ordre en què es produeixen les dades. L'empresa pot registrar el temps associat a les dades i comprovar si hi ha esdeveniments.

- Facilitat d'anàlisi: la freqüència de recollida de dades i l'emmagatzematge cronològic faciliten l'anàlisi de dades.

Desavantatges

de Catalunya

Dades a l’empresa


## Pàgina 15 del PDF

- Despeses addicionals de recollida de dades: les empreses sovint han d'invertir en

maquinari i programari addicionals per a l'automatització que captura i transmet dades contínues.

- Processament addicional de dades, temps d'administració i costos: és possible que

les empreses hagin d'implementar emmagatzematge redundant (sistemes de commutació per error), plans de còpia de seguretat de dades i notificacions d'alertes.

- Volum de dades: la quantitat de dades disponibles pot aclaparar els analistes de

dades.

Monitorització d'intervals

Per a molts escenaris, la supervisió contínua pot ser excessiva. Les necessitats de dades d'una empresa poden no justificar els costos i els recursos invertits per desenvolupar un sistema de monitorització contínua. En aquests casos, una solució més eficient és recollir dades a intervals regulars durant breus períodes de temps.

El monitoratge  d'intervals recull dades només a intervals regulars.

La freqüència i durada d'aquest tipus de recollida de dades pot variar en funció de les necessitats i recursos de l'empresa. Per exemple, suposem que el propietari d'una botiga minorista valora la seguretat però no té els recursos per supervisar contínuament la seva botiga. El propietari es posa en contacte amb una empresa de seguretat domèstica i explica la seva situació. El representant de seguretat assenyala que la majoria dels robatoris es produeixen de la 1:00 a les 5:00 del matí. El representant ofereix programar un sistema de monitorització de vídeo per funcionar només en aquest interval de temps cada dia.

D'aquesta manera, el sistema recopila només les dades més necessàries, estalviant costos de recollida, emmagatzematge i administració.

Les empreses haurien d'utilitzar el monitoratge d'intervals si no requereixen un seguiment continu en temps real per a alertes o per establir tendències.

Avantatges i desavantatges del control d'intervals

El monitoratge d'intervals pot ser un enfocament eficaç per recollir dades que es produeixen en un calendari regular o per recollir dades de mostra que un analista pot utilitzar per extrapolar. Tanmateix, en situacions en què els esdeveniments es produeixen en un horari irregular o inesperat, un analista pot perdre esdeveniments clau quan captura dades a intervals. Exploreu els següents avantatges i desavantatges d'aquest enfocament per capturar dades.

Avantatges

de Catalunya

Dades a l’empresa


## Pàgina 16 del PDF

- Dades detallades: el monitoratge d'intervals proporciona nombrosos punts de dades per analitzar tendències i establir alertes.

- Emmagatzematge cronològic de dades: el monitoratge d'intervals informa de les dades en l'ordre en què es produeixen les dades. L'empresa pot registrar el temps associat a les dades i comprovar si hi ha esdeveniments.

- Facilitat d'anàlisi: la freqüència de recollida de dades i l'emmagatzematge cronològic faciliten l'anàlisi de dades.

- Costos reduïts: el monitoratge d'intervals només recull les dades necessàries, donant lloc a costos de recollida, emmagatzematge i administració de dades més baixos que el monitoratge continu.

Desavantatges

- Despeses addicionals de recollida de dades: les empreses sovint han d'invertir en maquinari i programari addicionals per a l'automatització que captura i transmet dades d'intervals.

- Processament addicional de dades, temps d'administració i costos: és possible que les empreses hagin d'implementar emmagatzematge redundant (sistemes de commutació per error), plans de còpia de seguretat de dades i notificacions d'alertes.

- Possibilitat de perdre dades significatives: la recollida de dades d'interval es basa en planificacions creades a partir d'anàlisis prèvies. Si es produeix un esdeveniment crític fora de la recollida de dades planificada, és possible que l'esdeveniment no es detecti.

Recollida de dades basada en esdeveniments

Molts dispositius mòbils admeten el que els tecnòlegs anomenen notificacions push. Si alguna vegada has rebut una notificació al dispositiu mòbil que algú t'ha enviat un missatge de text, has rebut una notificació automàtica. Una notificació automàtica és una notificació que s'activa quan es produeix un esdeveniment, com ara quan algú us envia un missatge de text.

Els analistes de dades poden utilitzar una tecnologia similar per recopilar dades. En lloc de recopilar dades contínuament o a intervals,  la recollida basada en activadors captura dades quan les dades s'envien des d'una font basada en un activador o un esdeveniment. Per exemple, podeu tenir una aplicació al vostre dispositiu mòbil que compti totes les notificacions que arriben. Quan s'envia una notificació, l'aplicació detecta l'esdeveniment i incrementa el seu recompte intern en un. Pot ser que aquesta no sigui una aplicació molt útil, però és un exemple de recollida de dades basada en triggers.

de Catalunya

Dades a l’empresa


## Pàgina 17 del PDF

La recollida de dades basada en esdeveniments (també coneguda com a recopilació de dades basada en triggers) implica la captura d'informació basada en accions o ocurrències específiques, conegudes com a triggers o esdeveniments.

Tenint en compte els costos i les necessitats de recursos per a la recollida de dades contínua i a intervals, és possible que una empresa no necessiti o vulgui recopilar dades per a operacions o escenaris rutinaris. És possible que el propietari d'una botiga minorista no vulgui controlar contínuament el moviment de tots els clients de la seva botiga. Però potser voldran saber quan algú entra o surt per la porta principal. El propietari de la botiga pot instrumentar la part frontal amb un taulell que s'activa quan algú entra o surt. Quan es produeix qualsevol d'aquests esdeveniments, el comptador augmenta el recompte en un. El mètode de recollida basada en esdeveniments redueix la necessitat de supervisió, recopilació i emmagatzematge continus. La recopilació de dades basada en esdeveniments té les capacitats següents:

- Detecció d'esdeveniments específics

- Recollida i processament de dades tan aviat com es produeix un esdeveniment fora del normal

- Emmagatzematge de brots de dades a intervals prèviament indefinits

La recollida de dades basada en transaccions és un subconjunt de la recollida de dades basada en activadors i se centra específicament en la captura d'informació relacionada amb les transaccions dels clients, com ara les compres fetes a la botiga o en línia. Aquest mètode gira principalment al voltant del registre dels detalls de la transacció en si, inclòs el que es va comprar, quan es va comprar i a quin preu. La recollida de dades basada en transaccions és un subconjunt de la recollida de dades basada en activadors perquè les transaccions es poden considerar activadores i la recollida de dades basada en activadors abasta una gamma més àmplia d'esdeveniments més enllà de les transaccions.

Tornant a la recollida de dades basada en triggers, tingueu en compte les vostres transaccions financeres. Superviseu les vostres transaccions amb targeta de dèbit? El teu banc sí! Per exemple, suposem que el vostre patró de despesa típic a la vostra targeta de dèbit implica transaccions regulars i més petites, com ara queviures, sopars fora i factures de serveis públics. Aquestes transaccions són coherents amb el vostre comportament establert i es produeixen dins d'una certa freqüència i rang monetari. Un dia, decideixes comprar un dispositiu electrònic car a través de la teva targeta de dèbit. A causa de la naturalesa inusual de la transacció en comparació amb els vostres patrons de despesa típics i una desviació significativa dels vostres hàbits de despesa habituals tant pel que fa a l'import gastat com al tipus de compra, el vostre banc pot bloquejar la vostra targeta de dèbit per a futures transaccions fins que els truqueu per confirmar que heu fet la transacció. La compra va desencadenar aquesta recollida de dades i la posterior cadena d'esdeveniments.

Avantatges i desavantatges de la recollida de dades basada en esdeveniments

de Catalunya

Dades a l’empresa


## Pàgina 18 del PDF

La gestió de notificacions és un problema amb el qual els fabricants de dispositius mòbils lluiten contínuament. És bo que la gent rebi una notificació quan rebin un missatge de text o un correu electrònic o quan un familiar publiqui una imatge nova a les xarxes socials. Però pot ser aclaparador quan desenes d'aplicacions envien diverses notificacions, de vegades al mateix temps. De la mateixa manera, la recollida de dades basada en esdeveniments pot ser una manera eficient i rendible de recopilar dades, però requereix planificació i gestió.

Avantatges

- Dades rellevants per al client: les empreses poden implementar accions basades en regles que s'executen automàticament després d'un esdeveniment inusual.

- Dades rendibles: la recollida de dades basada en esdeveniments és més rendible que la supervisió contínua i d'intervals i, en general, no requereix tant emmagatzematge i gestió posterior a la recollida.

Desavantatges

- Despeses addicionals de recollida de dades: les empreses sovint han d'invertir en maquinari i programari addicionals per a l'automatització que captura i transmet dades basades en esdeveniments. Tanmateix, depenent dels desencadenants de dades i del nombre de clients afectats, és possible que l'empresa hagi de planificar un sistema de mida com si estiguessin recopilant dades contínues.

- Processament addicional de dades, temps d'administració i costos: és possible que les empreses hagin d'implementar emmagatzematge redundant (sistemes de commutació per error), plans de còpia de seguretat de dades addicionals i notificacions d'alerta.

- Planificació i ajust: per recopilar les dades adequades per als esdeveniments adequats, una empresa haurà de dedicar prou temps a planificar quins esdeveniments instrumentar i assegurar-se que es produeixen desencadenants per als esdeveniments adequats. Els analistes i tècnics de dades hauran de supervisar el sistema de recollida de dades i estar preparats per fer ajustos si les dades no es recullen correctament.

Seguiment en línia

Els llocs web i les aplicacions són algunes de les eines més fàcils d'equipar amb capacitats de supervisió. Internet es finançava en gran mesura amb la publicitat, de manera que les empreses que depenen d'aquest tipus d'ingressos han dissenyat eines en línia amb seguiment integrat des de zero. Les eines web actuals poden controlar cada clic, desplaçament i acció que realitza un usuari en un navegador web o aplicació mòbil. La recopilació i l'ús d'aquestes dades pot ajudar les empreses a oferir millors serveis, oferir productes més rellevants i millorar l'experiència general de l'usuari.

de Catalunya

Dades a l’empresa


## Pàgina 19 del PDF

El seguiment en línia recull dades sobre l'activitat en línia dels usuaris.

Les empreses dediquen molt de temps i recursos a dissenyar l'experiència del client en línia.

Un objectiu crític per al negoci en línia és determinar els punts del viatge en línia en què el client perd l'interès en comprar el producte. El seguiment en línia ajuda les empreses a identificar aquests moments, aprendre d'ells i després ajustar el lloc web per abordar-los.

Les empreses també utilitzen el seguiment per a altres propòsits. Els ajuda a identificar i corregir errors. També captura el comportament i les dades demogràfiques específiques dels clients per a una anàlisi posterior. Amb el coneixement obtingut d'aquesta anàlisi, les empreses poden orientar anuncis per atraure un tipus específic de client.

Avantatges i desavantatges de la recollida de dades en línia

El seguiment en línia ofereix els següents avantatges i desavantatges.

Seleccioneu cada pestanya per obtenir més informació sobre els avantatges i els inconvenients de la recollida de dades en línia.

Avantatges

- Dades detallades: les empreses obtenen informació detallada sobre el comportament dels clients.

- Recollida passiva: funcions de seguiment en línia com una forma d'observació en línia. Recull dades de manera passiva sense interrompre els clients ni interferir amb la seva activitat.

- Suport per a anàlisis complexes: les dades recollides són útils per a models analítics sofisticats

Desavantatges

- Despeses addicionals de recollida de dades: recopilar, processar i emmagatzemar dades de seguiment en línia pot ser bastant car donats els sistemes que les empreses han de posar en marxa. Depenent del nombre de clients diaris, és possible que l'empresa hagi de planificar un sistema que pugui gestionar grans quantitats de dades.

- Processament addicional de dades, temps d'administració i costos: és possible que les empreses hagin d'implementar emmagatzematge redundant (sistemes de conmutació per error), plans de còpia de seguretat de dades addicionals i notificacions d'alerta.

- Requisits de permís: les dades recollides depenen del permís del client, que es pot revocar en qualsevol moment.

- Planificació prèvia necessària: les dades poden ser aclaparadores i confuses sense una planificació suficient per a la recopilació.

de Catalunya

Dades a l’empresa


## Pàgina 20 del PDF

de Catalunya

Dades a l’empresa


## Pàgina 21 del PDF

Activitat: Seleccioneu un mètode de recollida de dades adequat (pas 2)

Pensament analític, pensament crític

Al pas 1, heu seleccionat un mètode de recollida manual de dades adequat per a EcoMart en la seva recerca de millorar l'eficiència operativa i augmentar les vendes. Ara, EcoMart ja ha utilitzat mètodes automatitzats de recollida de dades; Heu d'identificar quin mètode automatitzat han utilitzat i per què.

Pas 2

1. Estudi 1: EcoMart implementa etiquetes RFID (identificació per radiofreqüència) en

productes seleccionats per fer un seguiment de les interaccions amb els clients.

2. Estudi 2: EcoMart implementa sensors a tota la botiga per rastrejar el trànsit de

vianants en diferents seccions.

3. Estudi 3: EcoMart analitza el comportament de navegació en línia al seu lloc web per

entendre les preferències dels clients i adaptar les recomanacions de productes.

4. Estudi 4: EcoMart supervisa la longitud de la cua de caixa en diferents moments del

dia per optimitzar els nivells de personal.

Quin tipus de recollida de dades automatitzada ha utilitzat EcoMart en cadascun dels seus estudis? Justifiqueu la vostra resposta.

de Catalunya

Dades a l’empresa


## Pàgina 22 del PDF

### Aspectes destacats de la gestió de la carrera: recopiladors de dades

Els recopiladors de dades solen recopilar, organitzar i fer un seguiment de les dades amb finalitats d'anàlisi i informes. Com a recopilador de dades, podeu treballar en diverses indústries, des de l'esport, les finances o la salut fins a la fabricació, l'hostaleria o fins i tot l'exploració espacial. El paper del recopilador de dades pot variar molt i pot incloure les responsabilitats següents:

- Adquisició de dades: recopilació de dades de diverses fonts, incloses enquestes i entrevistes o recopilació de dades de bases de dades o Internet

- Entrada de dades: Introducció o actualització de dades en bases de dades o fulls de càlcul

- Control de qualitat: comprovació de la integritat i precisió de les dades i resolució d'incoherències o errors

- Anàlisi de dades: Realitzar anàlisis bàsiques per identificar tendències o troballes de dades, sovint utilitzant eines com Excel o programari estadístic especialitzat

- Informes: Preparar informes o visualitzacions per presentar dades de manera clara i eficaç a les parts interessades

- Coordinació: Treballar amb altres membres de l'equip per garantir que els mètodes de recollida de dades s'alineen amb els objectius del projecte i compleixen les regulacions o directrius ètiques pertinents

Els recopiladors de dades han de ser detallats, tenir fortes habilitats organitzatives i sentir-se còmodes treballant amb eines d'entrada i anàlisi de dades. El seu treball proporciona les

de Catalunya

Dades a l’empresa


## Pàgina 23 del PDF

dades fonamentals que permeten a les organitzacions prendre decisions informades basades en l'evidència empírica.

Mentalitat de creixement, recerca

Exploreu les posicions de recollida de dades! Preneu-vos un moment i penseu en els vostres interessos personals. Consulteu llocs de treball com ara Indeed,Monster Jobs o LinkedIn i cerqueu posicions de recopilador de dades que s'alineïn amb els vostres interessos.

1. Enumereu dues o tres posicions que us agradin i identifiqueu les habilitats que

aquestes posicions tenen en comú.

2. Com es poden obtenir o millorar aquestes habilitats?

Dades sindicades

T'ha passat algun dels següents esdeveniments?

- Estàs veient la televisió a la nit i trobes programes de televisió i pel·lícules del segle passat.

- Esteu veient el lloc web del vostre equip esportiu preferit i observeu la previsió meteorològica per hora.

- Esteu comprant un ordinador portàtil nou i trobeu marcs d'informació que mostren rànquings d'ordinadors portàtils. Observeu la font d'informació que apareix al text en pantalla o que es mostra com a títol després de la informació.

Què tenen en comú els programes de televisió antics, la informació meteorològica i les recomanacions d'ordinadors portàtils referenciades al lloc web? Tots són exemples de dades sindicades.

Nota: Recordeu que les dades sindicades, un tipus de dades externes, són informació que una única font recopila, llicencia i posa a disposició de diverses empreses.

A més, recordeu que les dades dels clients, un tipus de dades internes, són informació recopilada sobre els clients que proporciona informació sobre les seves preferències o comportament.

de Catalunya

Dades a l’empresa


## Pàgina 24 del PDF

Les empreses de mitjans reben centenars d'idees de contingut televisiu diàriament. Alguna vegada t'has preguntat com decideixen quins programes de televisió produir i emetre?

Utilitzen les dades dels clients per obtenir informació sobre el comportament dels clients. No obstant això, per millorar la seva visió de les tendències del mercat estretes i especialitzades, les empreses complementen aquestes dades de clients amb dades sindicades. Aquestes dades sindicades inclouen dades de mercat completes a nivell de indústria i coneixements i tendències de mercat més amplis.

La naturalesa genèrica de les dades sindicades les posa a disposició de qualsevol persona que vulgui comprar-les. En altres paraules, les dades no són excloents. Aquesta no exclusivitat significa que les empreses podrien no obtenir un avantatge competitiu significatiu a l'hora d'obtenir i utilitzar aquestes dades. No obstant això, les dades sindicades sovint són rendibles per a les empreses per combinar-les amb dades internes per crear històries convincents.

Avantatges

Per què les empreses utilitzarien dades sindicades? Examineu alguns dels seus avantatges.

Els proveïdors de dades distribueixen els costos d'adquisició de dades entre diversos clients, reduint els costos per als compradors. En vendre les mateixes dades a diversos compradors, els venedors poden reduir el seu preu de venda per obtenir més vendes.

Les dades sindicades s'assemblen i es poden comprar, estalviant així temps als clients.

Les dades sindicades sovint inclouen dades a nivell de sector. Aquestes dades ajuden les empreses a identificar tendències significatives del mercat i comportaments dels consumidors.

Desavantatges

A continuació, examineu per què les empreses podrien decidir no utilitzar dades sindicades.

de Catalunya

Dades a l’empresa


## Pàgina 25 del PDF

Els proveïdors de dades dissenyen dades sindicades per vendre-les a diversos clients. El resultat són dades que poden no ajustar-se a les necessitats específiques d'una empresa.

Amb les dades sindicades, teniu un control limitat sobre els mètodes de recollida i la qualitat del proveïdor de dades, cosa que pot afectar la precisió i la rellevància de les dades. Una empresa ha de fer la seva investigació per assegurar-se que les dades compleixen els seus estàndards de qualitat.

Les actualitzacions de les dades sindicades poden ser massa poc freqüents si l'empresa necessita dades en temps real per prendre decisions informades.

És possible que les dades sindicades no ofereixin una visió completa del mercat o de la indústria. Per exemple, és possible que les dades no incloguin regions geogràfiques, segments de clients o categories de productes específics.

Dades de tercers

Alguna vegada heu cercat un producte en línia i heu observat anuncis de productes relacionats mentre continuàveu navegant pel web? Aquests anuncis es mostren perquè les empreses de tercers fan un seguiment de la vostra activitat i utilitzen aquesta informació per mostrar-vos anuncis orientats. Aquestes empreses dissenyen els anuncis per atraure els vostres interessos, cosa que us fa més probable que hi feu clic.

Nota: recordeu que les dades de tercers són dades que una empresa recull de diverses fonts i després ven a altres empreses.

Un distribuïdor de dades de tercers o un corredor de dades compra dades de diverses fonts.

El corredor de dades torna a vendre aquestes dades en un format empaquetat a les empreses que troben valor en les dades agrupades.

Considereu el següent exemple de dades de tercers rellevants per a la indústria del servei d'alimentació.

- Dades disponibles

Les següents dades de servei d'alimentació estan disponibles per a la zona en un codi postal determinat:

- Venda d'aliments preparats

- Creixement total de la població

- Nombre actual de famílies amb nens

- Tendències projectades a tres anys que identifiquen el nombre de famílies amb fills

- Tendències laborals

- Distribuïdors externs

de Catalunya

Dades a l’empresa


## Pàgina 26 del PDF

Els distribuïdors de tercers, o corredors de dades, adquireixen aquestes dades per vendre-les a altres empreses.

- Compradors potencials

Aquestes dades ajuden a identificar nous mercats per a diversos compradors potencials:

- Aspirants a emprenedors de food trucks

- Els propietaris actuals de restaurants consideren obrir un nou restaurant a la zona

- Promotors immobiliaris que contemplen la construcció d'un nou espai de restauració per llogar

Abans de comprar les dades, els compradors poden avaluar-les per assegurar-ne la qualitat i la rellevància.

Comunicació escrita, pensament analític

Imagina que has obert amb èxit el teu propi negoci. Veneu menjar especial per a gossos en una gran àrea urbana. T'especialitzes en menjar, accessoris i llaminadures per a gossos d'alta gamma.

Voleu fer créixer la vostra base de clients. Considereu comprar un informe d'investigació de mercat d'un corredor de dades. El corredor de dades comparteix una mostra d'un dels seus conjunts de dades d'investigació de mercat per mostrar-vos què poden oferir. Decidiu avaluar la utilitat de les seves dades.

Nota: Al llarg d'aquesta activitat, avaluareu els conjunts de dades en dos passos.

Descarregueu el següent document PDF "Avaluació del conjunt de dades" i introduïu-hi les vostres respostes. Deseu l'avaluació completada com a prova de l'avaluació de conjunts de dades de tercers.

Tingueu en compte que cap dels dos passos té una resposta incorrecta. El vostre objectiu és aplicar el que esteu aprenent i explicar cada elecció que feu.

Conjunt de dades Evaluation.pdf

92 KB

Pas 1

Primer, reviseu el conjunt de dades següent.

de Catalunya

Dades a l’empresa


## Pàgina 27 del PDF

Codi postal del client

Nombre de gossos

Ingressos anuals del client

Nombre de gats

Nombre de persones a la llar

Nombre de vegad client compra me gossos al mes

100.000 dòlars

50.000 dòlars

50.000 dòlars

75,000 dòlars

85.000 dòlars

Ara, avalueu el conjunt de dades responent a les preguntes següents:

1. Les dades que es mostren a cada columna us són útils com a propietari de

l'empresa? Explica el teu pensament.

2. A partir d'aquesta mostra, compraríeu aquest conjunt de dades de tercers? Explica el

teu pensament.

Utilitzant el PDF "Avaluació del conjunt de dades" que heu descarregat, escriviu la vostra resposta al camp proporcionat.

Avalua el teu pensament

La teva resposta té en compte el següent?

Ampliar per a algunes reflexions més

Reviseu les vostres respostes i assegureu-vos que heu abordat els conceptes següents:

Pregunta 1

- Les dades del codi postal de l'informe són útils si inclouen àrees que la vostra empresa té previst servir. Com a empresa local, només hauríeu de mirar les dades de mercat rellevants i properes.

- Les dades sobre el nombre de gossos són útils per entendre quin percentatge del mercat té gossos, que forma part del vostre enfocament empresarial.

- Les dades sobre els ingressos anuals no són directament útils perquè els ingressos totals no us informen sobre els hàbits de despesa d'un consumidor per a les seves mascotes.

- Les dades sobre el nombre de gats no aborden el creixement del vostre negoci per a gossos, però les dades us poden ajudar a entendre altres productes que podeu portar que funcionarien bé.

de Catalunya

Dades a l’empresa


## Pàgina 28 del PDF

- Les dades que identifiquen el nombre de persones a la llar no afecten el vostre negoci i no són necessàriament valuoses.

- Necessiteu les dades sobre les compres mensuals de menjar per a gossos perquè la vostra especialitat empresarial és el menjar per a gossos de gamma alta.

- Per a la vostra determinació final, tingueu en compte quantes columnes de dades són útils per a l'empresa i quantes no. Doneu suport a la vostra afirmació amb aquesta comparació.

La teva resposta a la primera pregunta podria ser similar a aquesta:

La informació sobre els codis postals dels clients i el nombre de gossos és molt rellevant per al meu negoci. Aquestes dades em poden ajudar a adaptar les meves estratègies de màrqueting a àrees específiques amb una alta concentració de clients potencials. Entendre la freqüència de les compres de menjar per a gossos em permet predir les vendes i gestionar l'inventari de manera eficaç.

Pregunta 2

- Considereu la integritat de les dades. Avalueu si les dades de la mostra cobreixen un conjunt complet de variables per ajudar a prendre decisions empresarials informades.

- Les dades són rellevants per als vostres objectius empresarials? Avalueu si les dades s'alineen amb els vostres objectius empresarials, com ara augmentar la participació dels clients o orientar-vos a llars amb ingressos alts.

- Considereu si el conjunt de dades inclou informació actualitzada o si és històrica, ja que això pot afectar la rellevància i el moment de les vostres estratègies de màrqueting.

- Penseu en l'origen de les dades i la seva fiabilitat. El corredor de dades té bona reputació i proporciona dades precises i precises?

La teva resposta a la segona pregunta podria ser similar a aquesta:

No, no compraria aquest conjunt de dades de tercers. Tot i que inclou informació rellevant com els codis postals dels clients i el nombre de gossos, no té detalls sobre els hàbits de despesa dels clients en productes per a mascotes. Alguns punts de dades, com el nombre de gats i persones a la llar, no són útils per a les meves necessitats empresarials. Prefereixo un conjunt de dades que se centri més en el comportament de despesa relacionat amb les mascotes.

de Catalunya

Dades a l’empresa


## Pàgina 29 del PDF

Dades personalitzades

Suposem que treballeu per a una empresa que ven patins de gel per a hoquei i patinatge artístic. Vens patins internacionalment, però la majoria de les teves vendes provenen dels Estats Units i el Canadà. Menys nord-americans participen en hoquei i patinatge artístic que els canadencs. Voleu saber si més nens dels estats del sud dels Estats Units s'inscriuen a classes de patinatge sobre gel o participen en lligues d'hoquei juvenil. Necessiteu dades personalitzades.

Les dades personalitzades són dades recopilades i adaptades a les necessitats i objectius específics d'una empresa o individu.

Les empreses poden establir els seus propis objectius i especificacions per a les dades personalitzades. Amb dades personalitzades, les empreses obtenen una comprensió profunda d'una indústria, segment de mercat o grup de consumidors en particular. Aquestes dades proporcionen informació molt específica i específica que les dades sindicades poden no incloure.

Penseu en el paper crucial que juguen les dades personalitzades per a Netflix. Netflix recopila i analitza les dades dels hàbits de visualització i les preferències dels usuaris per crear recomanacions de contingut personalitzades per a cada usuari. Netflix té accés i control exclusius d'aquestes dades. Com que Netflix no comparteix aquestes dades amb els competidors, l'empresa té un avantatge competitiu significatiu al mercat de l'entreteniment de vídeo.

Un analista de dades pot utilitzar dades personalitzades per respondre preguntes com ara els exemples següents:

Quines tendències i patrons existeixen en el comportament dels clients al llarg del temps?

Com es compara el servei d'atenció al client del nostre producte o servei amb els competidors en termes de satisfacció del client?

Quins factors influeixen en les decisions de compra dels clients?

Avantatges

Examinem els avantatges de les dades personalitzades amb més detall.

de Catalunya

Dades a l’empresa


## Pàgina 30 del PDF

- Aplicabilitat: L'ús de dades personalitzades ajuda a garantir que l'anàlisi i la

informació s'apliquin a les necessitats d'una empresa.

- Rellevància i precisió: quan recopilen dades personalitzades, els analistes poden

adaptar els seus mètodes de recollida a la pregunta de recerca específica. Fer-ho augmenta la rellevància i la precisió de les dades.

- Avantatge competitiu: l'anàlisi de dades úniques i patentades proporciona a una

empresa informació de màrqueting, vendes, fabricació i enviament possiblement no disponible per als seus competidors.

Desavantatges

- Cost elevat: els proveïdors solen cobrar preus premium per les dades

personalitzades. El cost pot ser massa elevat per a algunes empreses.

- Dades potencialment obsoletes: la recopilació de dades personalitzades pot trigar

setmanes o fins i tot mesos, depenent de l'abast del projecte i de la complexitat de les dades. Les dades poden estar obsoletes fins i tot abans que comenci l'anàlisi.

- Preocupació pel control de qualitat:El corredor de dades personalitzades pot recopilar

les dades mitjançant una metodologia defectuosa. Si és així, les dades poden produir resultats inexactes o poc fiables, donant lloc a conclusions incorrectes o enganyoses.

de Catalunya

Dades a l’empresa


## Pàgina 31 del PDF

Activitat: Avaluar dades personalitzades i de tercers (pas 2)

Al pas 1, heu avaluat un conjunt de dades de tercers per determinar el seu valor per a la vostra empresa d'aliments especialitzats per a gossos que dóna servei a una gran àrea urbana. Ara, avaluareu un conjunt de dades personalitzat amb el mateix propòsit.

Pas 2

Primer, reviseu el conjunt de dades següent.

Codi postal del client

Nombre de gossos

Quantitat mitjana de diners gastats en menjar per a gossos al mes

Quantitat mitjana de diners gastats en joguines per a gossos al mes

Nombre de vegades que el client compra joguines per a gossos al mes

Nombre de vegades que el client compra menjar per a gossos al mes

20 dòlars 20 dòlars

30 dòlars 100 dòlars

25 dòlars 50 dòlars

40 dòlars 25 dòlars

30 dòlars 30 dòlars

Ara, avalueu el conjunt de dades responent a les preguntes següents:

1. Les dades de cada columna són valuoses per a vosaltres com a propietari d'una

empresa? Explica el teu pensament.

2. Basant-vos en aquesta mostra, compraríeu el conjunt de dades personalitzat que

costa uns quants milers de dòlars més que un conjunt de dades menys personalitzat?

Utilitzant el PDF "Avaluació del conjunt de dades" que heu descarregat, escriviu la vostra resposta al camp proporcionat.

Avalua el teu pensament

La teva resposta té en compte el següent?

Ampliar per a algunes reflexions més

Reviseu les vostres respostes i assegureu-vos que heu abordat els conceptes següents:

Pregunta 1

de Catalunya

Dades a l’empresa


## Pàgina 32 del PDF

- Les dades del codi postal de l'informe són útils si inclouen àrees que la vostra empresa té previst servir. Com a empresa local, només hauríeu de mirar les dades de mercat rellevants i properes.

- Les dades sobre el nombre de gossos ajuden a entendre quin percentatge del mercat té gossos, que forma part del vostre enfocament empresarial.

- Les dades sobre els ingressos anuals no són directament útils perquè els ingressos totals no us informen sobre els hàbits de despesa d'un consumidor per a les seves mascotes.

- Les dades sobre el nombre de gats no aborden el creixement del vostre negoci per a gossos, però les dades us poden ajudar a entendre altres productes que podeu portar que funcionarien bé.

- Les dades que identifiquen el nombre de persones a la llar no afecten el vostre negoci i no són necessàriament valuoses.

- Necessiteu les dades sobre les compres mensuals de menjar per a gossos perquè la vostra especialitat empresarial és el menjar per a gossos de gamma alta.

- Per a la vostra determinació final, tingueu en compte quantes columnes de dades són útils per a l'empresa i quantes no. Doneu suport a la vostra afirmació amb aquesta comparació.

La teva resposta a la primera pregunta podria ser similar a aquesta:

La informació sobre els codis postals dels clients i el nombre de gossos és molt rellevant per al meu negoci. Aquestes dades em poden ajudar a adaptar les meves estratègies de màrqueting a àrees específiques amb una alta concentració de clients potencials. Entendre la freqüència de les compres de menjar per a gossos em permet predir les vendes i gestionar l'inventari de manera eficaç.

Pregunta 2

- Considereu la integritat de les dades. Avalueu si les dades de la mostra cobreixen un conjunt complet de variables per ajudar a prendre decisions empresarials informades.

- Les dades són rellevants per als vostres objectius empresarials? Avalueu si les dades s'alineen amb els vostres objectius empresarials, com ara augmentar la participació dels clients o orientar-vos a llars amb ingressos alts.

- Considereu si el conjunt de dades inclou informació actualitzada o si és històrica, ja que això pot afectar la rellevància i el moment de les vostres estratègies de màrqueting.

de Catalunya

Dades a l’empresa


## Pàgina 33 del PDF

- Penseu en l'origen de les dades i la seva fiabilitat. El corredor de dades té bona reputació i proporciona dades precises i precises?

La teva resposta a la segona pregunta podria ser similar a aquesta:

Consideraria comprar aquest conjunt de dades de tercers. Conté informació rellevant com els codis postals dels clients, el nombre de gossos i detalls sobre els hàbits de despesa dels clients en menjar i joguines per a gossos, com ara la quantitat mitjana gastada mensualment i el nombre de vegades al mes que els clients van fer compres.

de Catalunya

Dades a l’empresa


## Pàgina 34 del PDF

### Aspectes destacats de la gestió professional: Especialista en integració de dades

Els especialistes en integració de dades en el camp de l'anàlisi de dades s'encarreguen de combinar dades de diferents fonts per proporcionar una visió unificada.

Les tasques dels especialistes en integració de dades solen incloure les següents.

- Recollida de dades: recopilació de dades de diverses bases de dades, aplicacions i fonts externes

- Transformació de dades: neteja, estandardització i conversió de dades en un format utilitzable

- Assignació de dades: assignació precisa de dades de diferents fonts als camps correctes dins d'un sistema determinat

- Extreure, transformar, carregar processos: Disseny i implementació de processos d'extracció i càrrega (ETL) per moure dades entre sistemes

- Gestió de la qualitat de les dades: garantir la precisió, la coherència i la fiabilitat de les dades integrades

- Integració de sistemes: integració de dades en diferents sistemes, plataformes i aplicacions

- Documentació: Creació i manteniment de documentació per a processos i fluxos de treball d'integració de dades

- Resolució de problemes: Identificació i resolució de problemes relacionats amb la integració de dades i els processos ETL

En realitzar aquestes tasques, els especialistes en integració de dades ajuden les seves organitzacions a aconseguir visions coherents i coherents de les seves dades, que és essencial per a una anàlisi i presa de decisions efectives.

Pensament analític, resolució de problemes

La teva empresa està llançant una nova campanya de màrqueting per augmentar la seva quota de mercat en el sector minorista. El projecte implica un enfocament holístic de la integració de dades utilitzant dades de tercers i personalitzades.

- L'objectiu és desenvolupar estratègies de màrqueting dirigides que utilitzin informació de dades per atraure nous clients i retenir els existents.

de Catalunya

Dades a l’empresa


## Pàgina 35 del PDF

- Les dades de tercers inclouen tendències del mercat, informes de comportament del consumidor i anàlisis competitives d'agències externes. Ajuda la vostra empresa a entendre les condicions més àmplies del mercat, identificar oportunitats potencials i comparar-se amb els competidors.

- Les dades personalitzades es recullen a partir de les enquestes de clients, els registres de vendes i les interaccions a les xarxes socials de la vostra empresa.

Proporciona informació específica sobre les preferències dels vostres clients, els comportaments de compra i els comentaris sobre els vostres productes i serveis.

La vostra tasca és explicar breument el següent a l'equip del projecte:

1. Per a què es poden utilitzar les dades de tercers o per què són valuoses?

2. Per a què es poden utilitzar les dades personalitzades o per què són valuoses?

de Catalunya

Dades a l’empresa


## Pàgina 36 del PDF

### Bibliografia

Per explorar més en profunditat els conceptes tractats en aquest document , consulteu aquests recursos:

- La vostra organització necessita una estratègia de dades pròpia (s'obre en una

pestanya nova) - En aquest bloc de Harvard Business Review, els experts en anàlisi de dades Thomas H. Davenport i Thomas C. Redman expliquen per què les empreses haurien de confiar més en les dades internes per obtenir un avantatge competitiu.

- Biaix de mostreig: identificar i evitar el biaix en la recollida de dades(s'obre en una

pestanya nova) - En aquest bloc de l'Acadèmia EVAL, l'analista de dades Sheldon Kallio descriu cinc tipus de biaix que poden afectar la recollida de dades i ofereix consells per evitar-los.

- Què són les dades sindicades? [Exemples + Pros i contres](s'obre en una pestanya

nova) – En aquest bloc de Drive Research, l'investigador de mercat George Kuhn explica com funcionen les dades sindicades, en descriu exemples i en resumeix els pros i els contres.

- En aquest vídeo, Torsten Steinbach, arquitecte sènior de la plataforma de dades al

núvol d'IBM, explica l'evolució del big data i l'anàlisi i l'impacte de la tecnologia serverless.

- Què és la Internet de les coses? (s'obre en una pestanya nova) – Aquest lloc web

d'IBM ofereix una visió detallada de l'Internet de les coses (IoT), inclosos els seus usos, riscos i futur.

de Catalunya

Dades a l’empresa

---

*Font: material docent indicat a la capçalera. Adaptació per a estudi personal.*
