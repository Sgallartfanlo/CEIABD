# T2.5 — Sistemes basats en coneixements

**M5071 — Models d’Intel·ligència Artificial**

## 1. Idea general

Els models de cerca vistos anteriorment exploren alternatives per trobar solucions. Els sistemes basats en coneixements, en canvi, representen explícitament informació del domini i la combinen amb els fets observats per obtenir conclusions que no es coneixien directament.

La presentació destaca quatre característiques: representació general del coneixement, combinació amb observacions puntuals, possibilitat de treballar amb ambigüitat i flexibilitat per incorporar nous coneixements o adaptar-se a canvis. Aquesta flexibilitat depèn del model i no implica necessàriament aprenentatge automàtic.

### 1.1. Components fonamentals

| Component | Funció |
|---|---|
| Base de coneixements | Emmagatzema regles, afirmacions, casos o altres representacions |
| Coneixement de fons | Informació inicial disponible sobre el domini |
| Base de fets | Informació concreta sobre la situació actual |
| Llenguatge de representació | Formalisme utilitzat per expressar el coneixement |
| Motor d'inferències | Deriva conclusions a partir del coneixement i els fets |
| Consultes | Permeten obtenir informació o plantejar objectius |

Una base de dades emmagatzema informació consultable. Una base de coneixements permet, a més, representar relacions i regles que poden utilitzar-se per deduir informació nova. La distinció no és absoluta: hi ha bases de dades que també ofereixen mecanismes deductius.

## 2. Raonament basat en regles i raonament simbòlic

La presentació els tracta conjuntament, tot i advertir que certa literatura els diferencia. El raonament simbòlic és una categoria àmplia en què el coneixement es representa mitjançant símbols i estructures lògiques. Un sistema basat en regles és una possible concreció d'aquest enfocament.

### 2.1. Regles de producció

```text
SI antecedent (condicions)
LLAVORS conseqüent (acció o conclusió)
```

Exemple didàctic d'administració de sistemes:

```text
R1: SI el servei HTTP no respon I el servidor és accessible
    LLAVORS comprovar el servei HTTP.
R2: SI el servei HTTP està aturat
    LLAVORS registrar una incidència del servei.
R3: SI el disc està ple
    LLAVORS generar una alerta d'emmagatzematge.
```

Les condicions s'avaluen respecte als fets actuals. Quan una regla es compleix, es pot executar una acció o afegir una conclusió a la base de fets. Si diverses regles són aplicables simultàniament, cal una estratègia per seleccionar-ne una.

### 2.2. Cicle de reconeixement i acció (diapositiva 7)

```mermaid
flowchart TD
 A[Base de fets i regles] --> B[Comparar fets amb antecedents]
 B --> C[Conjunt de conflicte: regles aplicables]
 C --> D[Resolució de conflictes]
 D --> E[Executar regla seleccionada]
 E --> F[Actualitzar fets o executar acció]
 F --> B
```

En cada cicle es determinen les regles que es poden activar. El conjunt de conflicte no significa necessàriament que les conclusions siguin contradictòries: simplement hi ha diverses regles candidates. El sistema pot repetir el procés fins que resolgui el problema o no hi hagi més regles aplicables. Cal evitar reactivar indefinidament una regla que no aporta cap canvi.

### 2.3. Exemple de diagrama de flux (diapositiva 8)

El material mostra un exemple simplificat de decisió sobre una sol·licitud de préstec. Si la quota no supera el 30% del sou, es concedeix. Si el supera, es comproven altres ingressos. Si aquests són suficients per baixar la proporció al 30% o menys, es concedeix; en cas contrari es comprova si hi ha aval. Sense aval es denega. La branca amb aval queda sense desenvolupar a la diapositiva.

```mermaid
flowchart TD
 A{Quota superior al 30% del sou?} -->|No| B[Concedit]
 A -->|Sí| C{Altres ingressos?}
 C -->|Sí| D{Quota superior al 30% dels ingressos totals?}
 D -->|No| B
 D -->|Sí| E{Té aval?}
 C -->|No| E
 E -->|No| F[Denegat]
 E -->|Sí| G[Branca no especificada al material]
```

És un exemple educatiu de representació de regles, no un criteri real o universal per concedir finançament.

## 3. Motor d'inferències

És el component que interpreta les representacions lògiques i obté nous fets a partir del coneixement disponible. Les diapositives 9–11 distingeixen dos elements principals:

- **Intèrpret de regles:** identifica les regles aplicables i executa les deduccions a partir dels fets o objectius.
- **Estratègia de control:** selecciona la regla que s'ha d'aplicar primer; resol conflictes i influeix en el cost temporal.

L'arquitectura relaciona la base de coneixements i la base de fets amb el motor d'inferències. Aquest pot interactuar amb una interfície d'usuari i fonts externes de dades.

### 3.1. Estratègies de control

| Estratègia | Com selecciona la regla |
|---|---|
| Ordre de regles | Segueix una prioritat predefinida |
| Freqüència d'ús | Prioritza la regla més o menys utilitzada |
| Prioritat de fets | Dona preferència a regles associades a determinats fets |
| Antiguitat | Prioritza fets nous o antics |
| Amplada | Explora primer deduccions del mateix nivell |
| Profunditat | Segueix primer una cadena de deduccions |
| Aleatòria | Selecciona una regla a l'atzar |

L'estratègia pot afectar la velocitat i, en sistemes amb accions incompatibles o efectes laterals, també el comportament observable. No totes les regles han de ser executades necessàriament.

## 4. Encadenament endavant i endarrere

### 4.1. Forward chaining (encadenament endavant)

Parteix dels fets coneguts i aplica regles fins a deduir nous fets o conclusions. És un procés dirigit per les dades.

Exemple didàctic:

```text
Fets inicials: servidor_accessible, http_aturat
R1: http_aturat -> servei_no_disponible
R2: servidor_accessible AND servei_no_disponible -> incidencia_aplicacio
R3: incidencia_aplicacio -> notificar_administrador
```

Primer R1 dedueix que el servei no està disponible. R2 combina aquest fet nou amb l'accessibilitat del servidor. R3 permet deduir que cal notificar l'administrador. Cada conclusió es pot reutilitzar en altres regles.

```python
def forward_chaining(fets, regles):
    fets = set(fets)
    canvi = True
    while canvi:
        canvi = False
        for condicions, conclusio in regles:
            if set(condicions) <= fets and conclusio not in fets:
                fets.add(conclusio)
                canvi = True
    return fets

regles = [
    ({'http_aturat'}, 'servei_no_disponible'),
    ({'servidor_accessible', 'servei_no_disponible'}, 'incidencia_aplicacio'),
    ({'incidencia_aplicacio'}, 'notificar_administrador')
]
fets = {'servidor_accessible', 'http_aturat'}
assert 'notificar_administrador' in forward_chaining(fets, regles)
```

Aquest motor didàctic només tracta regles positives que afegeixen fets. Acaba quan no es poden afegir més conclusions.

### 4.2. Backward chaining (encadenament endarrere)

Parteix d'un objectiu que es vol demostrar. Busca les regles que tenen aquest objectiu com a conseqüent i comprova recursivament els antecedents. És un procés dirigit per l'objectiu.

Amb les mateixes regles, per demostrar `notificar_administrador` cal demostrar `incidencia_aplicacio`, que requereix `servidor_accessible` i `servei_no_disponible`. El primer és un fet inicial; el segon deriva de `http_aturat`, també conegut. Per tant, es pot demostrar l'objectiu.

```python
def backward_chaining(objectiu, fets, regles, cami=frozenset()):
    if objectiu in fets:
        return True
    if objectiu in cami:
        return False
    cami = cami | {objectiu}
    for condicions, conclusio in regles:
        if conclusio == objectiu and all(
            backward_chaining(c, fets, regles, cami) for c in condicions
        ):
            return True
    return False

assert backward_chaining('notificar_administrador', fets, regles)
```

En aquest exemple de regles positives, `False` indica que no s'ha pogut demostrar l'objectiu amb els fets disponibles; no implica que sigui fals en el món real.

### 4.3. Comparativa

| Aspecte | Endavant | Endarrere |
|---|---|---|
| Punt de partida | Fets | Objectiu |
| Direcció | Fets → conclusions | Objectiu → antecedents |
| Ús habitual | Obtenir conclusions quan arriben dades | Comprovar una hipòtesi concreta |
| Risc | Deduccions irrellevants per a una consulta | Repetició de subobjectius o cicles |

## 5. Avantatges, inconvenients i bones pràctiques

**Avantatges** (diapositiva 13): control explícit de les decisions, explicabilitat de les regles, possibilitat d'introduir excepcions ad hoc, incorporació de coneixement humà, menor dependència de grans conjunts de dades d'entrenament i reajustament iteratiu.

**Inconvenients:** molts problemes, com el reconeixement facial, són difícils de codificar amb regles explícites; els dominis poc delimitats poden resultar ineficients; cal coneixement especialitzat per crear les regles i el manteniment es complica quan el nombre de regles és elevat.

### 5.1. Recomanacions de disseny (diapositiva 14)

1. Identificar els escenaris possibles i els casos excepcionals.
2. Definir respostes específiques quan no es compleixin les condicions habituals.
3. Preparar un diagrama de flux abans d'implementar el sistema.
4. Consultar totes les persones amb coneixement rellevant.
5. Revisar els errors periòdicament, especialment a l'inici, i afegir o corregir regles.

### 5.2. Integració amb altres models d'IA

Els sistemes de regles poden actuar abans o després d'un altre model. Abans, poden filtrar casos i decidir quins necessiten un tractament especialitzat. Després, poden validar, limitar o modular la sortida perquè respecti normes del domini. Les regles només poden garantir allò que efectivament comproven, no tota la legalitat o correcció d'una decisió.

```mermaid
flowchart LR
 A[Dades] --> B[Filtratge amb regles]
 B --> C[Model IA especialitzat]
 C --> D[Validació amb regles]
 D --> E[Resultat]
```

## 6. Representacions simbòliques

### 6.1. Lògica proposicional

Cada proposició és vertadera o falsa. Les proposicions atòmiques són indivisibles dins del formalisme i es combinen mitjançant operadors lògics.

| Operador | Símbol | Significat |
|---|---|---|
| Negació | ¬P | No P |
| Conjunció | P ∧ Q | P i Q |
| Disjunció | P ∨ Q | P o Q (inclusiva) |
| Implicació | P → Q | Si P, llavors Q |
| Bicondicional | P ↔ Q | P si i només si Q |

Taula de veritat (ampliació didàctica):

| P | Q | ¬P | P ∧ Q | P ∨ Q | P → Q | P ↔ Q |
|---|---|---|---|---|---|---|
| V | V | F | V | V | V | V |
| V | F | F | F | V | F | F |
| F | V | V | F | V | V | F |
| F | F | V | F | F | V | V |

La implicació només és falsa quan l'antecedent és vertader i el conseqüent fals. De P i P→Q es pot deduir Q (modus ponens), però de Q no es pot deduir P automàticament.

La limitació que exposa la diapositiva 16 és la dificultat de representar generalitzacions sobre objectes. Per exemple, no hi ha un quantificador «tots» que permeti expressar una sola regla sobre tots els humans; cal codificar explícitament cada cas rellevant.

### 6.2. Lògica de predicats (primer ordre)

És més expressiva perquè permet representar objectes, variables, propietats, relacions i quantificadors. Les afirmacions continuen sent vertaderes o falses en una interpretació determinada.

- Constant: `Socrates` o `Iker`, un objecte concret.
- Variable: `x`, `y`, que poden representar objectes del domini.
- Predicat: `Persona(x)`, `PareDe(y, x)`, expressió que pot ser vertadera o falsa.
- Funció: retorna un objecte del domini, per exemple `mare_de(x)`. Aclariment: els exemples de funcions de la diapositiva 17 tenen noms que també es poden interpretar com a predicats; formalment una funció retorna un terme i un predicat expressa una relació lògica.
- Quantificador universal `∀`: per a tot objecte del domini.
- Quantificador existencial `∃`: existeix almenys un objecte del domini que compleix la condició.

Exemple clàssic de Sòcrates:

```text
∀x (Persona(x) → Mortal(x))
Persona(Socrates)
Per tant: Mortal(Socrates)
```

Exemple existencial del material:

```text
∃y PareDe(y, Iker)
```

Això afirma que existeix algun pare d'Iker, però no n'identifica automàticament el nom sense més informació.

| Característica | Proposicional | Predicats |
|---|---|---|
| Unitat | Proposició atòmica | Predicats i termes |
| Variables d'objecte | No | Sí |
| Quantificadors | No | Sí |
| Generalització | Explícita per a cada cas | Regles generals |
| Expressivitat | Menor | Major |

## 7. Raonament imprecís

El coneixement real pot ser incomplet, incert o ambigu. Pot resultar impossible enumerar totes les situacions, disposar d'una teoria científica completa o obtenir totes les dades requerides. La diapositiva 19 proposa associar valors addicionals al coneixement i cita tres tipus de models: probabilístics, factors de certesa i lògica difusa.

### 7.1. Models probabilístics: inferència bayesiana

**Ampliació didàctica dels models enumerats al material.** La probabilitat representa la incertesa sobre un esdeveniment o hipòtesi. La inferència bayesiana actualitza una probabilitat inicial a partir d'evidències.

`P(H|E) = P(E|H) · P(H) / P(E)`

Exemple hipotètic: una avaria afecta el 10% dels dispositius. Una alerta apareix en el 90% dels avariats i en el 20% dels no avariats. La probabilitat d'avaria quan hi ha alerta és:

`P(avaria|alerta) = (0,9 · 0,1) / (0,9 · 0,1 + 0,2 · 0,9) = 1/3`

Una alerta és evidència, però no una demostració absoluta de l'avaria.

### 7.2. Factors de certesa

Representen el grau de confiança assignat a un fet o regla. Es poden combinar evidències segons el mecanisme concret del sistema. Per exemple, una regla de diagnòstic pot tenir una confiança de 0,8. Aquest valor no és necessàriament una probabilitat estadística calibrada; no hi ha una fórmula universal per combinar factors de certesa.

### 7.3. Lògica difusa (fuzzy logic)

Representa conceptes graduables mitjançant graus de pertinença entre 0 i 1. Per exemple, una temperatura de 28 °C podria tenir un grau de pertinença de 0,6 al conjunt «temperatura alta», segons la funció definida.

La diferència fonamental és que la probabilitat tracta la incertesa sobre si ocorre un esdeveniment, mentre que la lògica difusa pot representar en quin grau es compleix un concepte vague. Un grau de pertinença de 0,6 no vol dir necessàriament que hi hagi un 60% de probabilitat que faci calor.

## 8. Raonament basat en casos (CBR)

Case-Based Reasoning resol problemes nous recuperant experiències anteriors similars i adaptant-ne les solucions. Els casos poden guardar la descripció del problema, el context, la solució aplicada i el resultat obtingut. Hi ha diverses formes de representar-los i recuperar-los, i el CBR sovint es combina amb altres models.

### 8.1. Cicle de les quatre R (diapositiva 21)

```mermaid
flowchart LR
 A[Nou problema] --> B[Retrieve: recuperar casos similars]
 B --> C[Reuse: adaptar la solució]
 C --> D[Revise: comprovar i corregir]
 D --> E[Retain: conservar el cas útil]
 E --> F[Base de casos]
 F --> B
```

1. **Retrieve:** cercar casos similars al problema actual.
2. **Reuse:** reutilitzar o adaptar la solució anterior.
3. **Revise:** provar la proposta i corregir-la quan calgui.
4. **Retain:** guardar l'experiència validada per poder utilitzar-la en el futur.

Exemple didàctic: un servidor web retorna un error 503. La base de casos conté incidències anteriors per servei aturat, saturació i problemes de dependències. El sistema recupera el cas més semblant segons els símptomes observats, adapta la proposta de resolució, verifica el resultat i guarda la nova incidència amb les particularitats detectades. La similitud no garanteix que la causa sigui la mateixa.

### 8.2. Comparació amb sistemes de regles

| Regles | Casos |
|---|---|
| Coneixement explícit general | Experiències particulars |
| Aplica antecedents i conseqüents | Recupera i adapta solucions |
| Requereix formalitzar normes | Requereix casos representatius |
| Explicació mitjançant regles aplicades | Explicació mitjançant precedents similars |

## 9. Sistemes experts

Un sistema expert és un subtipus de sistema basat en coneixements que intenta reproduir la capacitat de decisió d'un expert humà en un domini concret. És especialment útil com a suport a la presa de decisions quan hi ha pocs especialistes disponibles. No és necessàriament equivalent a un expert generalista ni substitueix automàticament la validació humana.

### 9.1. Arquitectura (diapositiva 23)

```mermaid
flowchart LR
 A[Expert humà] --> B[Base de coneixements]
 B <--> C[Motor de regles i inferències]
 D[Usuari no expert] <--> E[Interfície d usuari]
 E <--> C
```

L'usuari proporciona informació mitjançant la interfície i rep una recomanació o conclusió. El motor consulta el coneixement incorporat pels especialistes i aplica el raonament adequat. La base de coneixements és el component que conserva el saber del domini.

### 9.2. Construcció del sistema (diapositiva 24)

- L'enginyer de coneixement entrevista l'expert humà per recollir criteris, casos, excepcions i procediments.
- Formalitza aquest coneixement en una base utilitzant regles o altres representacions.
- L'expert avalua les decisions del sistema i proporciona feedback.
- L'enginyer revisa el sistema i el procés es repeteix.

El coneixement de l'expert i el treball de formalització són complementaris. Si un expert no pot explicitar el seu criteri o si el domini canvia ràpidament, el desenvolupament i el manteniment poden resultar complicats.

### 9.3. Eines indicades a la presentació

| Eina | Tipus | Aplicació |
|---|---|---|
| CLIPS | Llenguatge i entorn de sistemes experts | Regles de producció |
| Prolog | Llenguatge de programació lògica | Fets, regles i consultes |
| CBRkit | Llibreria de Python | Raonament basat en casos |

CLIPS i Prolog no són llibreries de Python, tal com adverteix el material. Disposen dels seus propis intèrprets i mecanismes d'execució.

## 10. Preguntes de repàs T2.5

1. Què diferencia base de coneixements i motor d'inferències? Una conserva el coneixement; l'altre l'utilitza per deduir conclusions.
2. Què és una regla de producció? Una estructura condició–acció o condició–conclusió.
3. Què és el conjunt de conflicte? El conjunt de regles aplicables que cal considerar.
4. Quina diferència hi ha entre encadenament endavant i endarrere? El primer parteix dels fets i el segon d'un objectiu.
5. Per què la lògica de predicats és més expressiva? Perquè permet objectes, variables, relacions i quantificadors.
6. És el mateix un grau fuzzy que una probabilitat? No: mesuren aspectes diferents.
7. Quines són les quatre R del CBR? Retrieve, Reuse, Revise i Retain.
8. Quina és la funció de l'enginyer de coneixement? Recollir, formalitzar i mantenir el coneixement del domini.
9. Tot sistema basat en coneixements és expert? No; els sistemes experts són un subtipus.
10. Per què és important revisar les regles? Per corregir omissions, conflictes i comportaments inadequats.

---

## Exercicis d’autoavaluació resolts

### Exercici 6. Inferència

Fets: A i B. Regles: A∧B→C, C→D, D→E. Amb encadenament endavant s'obté C, després D i finalment E. Amb encadenament endarrere es prova E cercant D, després C i finalment A i B.

## Errors típics d’examen

- Confondre la base de coneixements amb el motor d'inferències.
- Interpretar una implicació com una equivalència.
- Confondre probabilitat, factors de certesa i pertinença difusa.

## Glossari ràpid

| Terme | Definició |
|---|---|
| Inferència | Obtenció de conclusions a partir del coneixement |
| CBR | Raonament basat en casos |
| Sistema expert | Sistema de coneixement especialitzat en un domini |