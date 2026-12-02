# T2.4 — Problemes de satisfacció de restriccions

**M5071 — Models d’Intel·ligència Artificial**

## 1. Idea general: CSP

Un problema de satisfacció de restriccions (Constraint Satisfaction Problem) es defineix mitjançant variables, dominis de valors i restriccions. No interessa la seqüència d'accions amb què s'arriba a la solució; interessa trobar una assignació final vàlida.

- `X = {X1, ..., Xn}`: variables.
- `D(Xi)`: conjunt de valors possibles de cada variable.
- `C`: restriccions que han de complir-se.
- **Assignació parcial:** només s'han assignat algunes variables.
- **Assignació completa:** totes les variables tenen valor.
- **Solució:** assignació completa que satisfà totes les restriccions.
- **Optimització:** si hi ha una funció objectiu, es busca també el millor valor entre les solucions vàlides.

Per exemple, en pintar un mapa, cada regió és una variable, els colors possibles formen el domini i dues regions frontereres no poden tenir el mateix color.

### 1.1. Graf de restriccions (diapositiva 4)

Els nodes representen variables i les arestes, restriccions binàries. L'exemple d'Austràlia té WA (Western Australia), NT (Northern Territory), SA (South Australia), Q (Queensland), NSW (New South Wales), V (Victoria) i T (Tasmania).

```mermaid
graph LR
 WA --- NT
 WA --- SA
 NT --- SA
 NT --- Q
 SA --- Q
 SA --- NSW
 SA --- V
 Q --- NSW
 NSW --- V
 T[Tasmania]
```

Si els dominis són {vermell, verd, blau}, una assignació vàlida és WA=vermell, NT=verd, SA=blau, Q=vermell, NSW=verd, V=vermell i T=verd. T és independent perquè no té cap frontera al graf. Els colors es poden permutar globalment i continuar obtenint solucions vàlides.

## 2. Backtracking

És una cerca en profunditat que construeix assignacions parcials consistents. A diferència d'un DFS que genera totes les assignacions sense verificar-les, el backtracking detecta conflictes abans de completar una branca i retrocedeix immediatament.

### 2.1. Funcionament

1. Començar amb una assignació buida.
2. Seleccionar una variable no assignada.
3. Provar un valor del seu domini.
4. Verificar les restriccions amb les variables ja assignades.
5. Si és consistent, continuar recursivament.
6. Si la branca no té solució, desfer l'assignació i provar un altre valor.
7. Si no queden valors, retornar fracàs al nivell anterior.
8. Si totes les variables tenen valors consistents, retornar la solució.

L'ordre d'assignació no modifica què és una solució, però sí el cost de trobar-la. Fixar una variable a cada nivell evita explorar permutacions redundants de l'ordre d'assignació.

### 2.2. Pseudocodi (diapositiva 6)

```text
BACKTRACKING(assig, CSP):
    si assig és completa: retorna assig
    var = SELECT_UNASSIGNED_VARIABLE(CSP, assig)
    per valor en ORDER_DOMAIN_VALUES(var, assig, CSP):
        si valor és consistent amb assig:
            afegeix var = valor
            resultat = BACKTRACKING(assig, CSP)
            si resultat != fracàs: retorna resultat
            elimina var de assig
    retorna fracàs
```

### 2.3. Exemple Python: mapa d'Austràlia

```python
veins = {
    'WA': ['NT', 'SA'], 'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q': ['NT', 'SA', 'NSW'], 'NSW': ['Q', 'SA', 'V'],
    'V': ['SA', 'NSW'], 'T': []
}
colors = ['vermell', 'verd', 'blau']

def backtracking(assig):
    if len(assig) == len(veins):
        return assig.copy()
    var = next(v for v in veins if v not in assig)
    for color in colors:
        if all(assig.get(vei) != color for vei in veins[var]):
            assig[var] = color
            resultat = backtracking(assig)
            if resultat is not None:
                return resultat
            del assig[var]
    return None

print(backtracking({}))
```

El diccionari guarda els colors assignats. `all()` comprova que cap veí tingui el mateix color. `del` és imprescindible per desfer una decisió fallida.

### 2.4. Optimitzacions: Filtering i Ordering

**Filtering:** elimina valors incompatibles dels dominis de variables encara no assignades. Si WA és vermell, els seus veïns no poden triar vermell. Si algun domini queda buit, es detecta un fracàs abans de baixar més nivells. En retrocedir s'han de restaurar els dominis.

**Ordering:** decideix quina variable o valor convé provar primer.

- **MRV (Minimum Remaining Values):** seleccionar la variable amb menys valors disponibles; detecta abans els colls d'ampolla.
- **LCV (Least Constraining Value, nom habitual):** provar el valor que elimina menys opcions de les altres variables.

Per exemple, si X té un valor possible i Y en té tres, MRV prioritza X. Si un valor de X elimina tres possibilitats d'altres dominis i un altre només n'elimina una, LCV prefereix el segon.

Aquestes tècniques requereixen més càlcul per node, però poden reduir molt el nombre de nodes explorats. La diapositiva 8 compara gràficament DFS amb backtracking: aquest últim evita continuar pintant regions amb assignacions que ja incompleixen les fronteres.

**Ampliació de complexitat:** amb n variables i dominis de mida d, hi ha fins a d^n assignacions completes. El backtracking és complet en un CSP finit si prova totes les opcions consistents; no garanteix trobar la millor solució d'una funció objectiu si s'atura a la primera vàlida.

## 3. Cerca local

En comptes de construir solucions parcials, els algorismes de cerca local parteixen d'un estat complet, que pot ser invàlid o subòptim, i el modifiquen per millorar-lo. No interessa el camí seguit. Es defineix una funció objectiu o puntuació i una relació de veïnatge.

| Concepte | Significat |
|---|---|
| Estat actual | Solució candidata completa |
| Veí | Estat obtingut amb una modificació admissible |
| Màxim global | Millor puntuació de tot l'espai |
| Màxim local | Estat que no té veïns amb puntuació superior |
| Altiplà | Zona amb puntuacions iguals |
| Shoulder | Zona plana des de la qual es pot continuar millorant |

La gràfica de la diapositiva 9 mostra que un màxim local pot ser inferior al màxim global. En minimització s'utilitzen els conceptes simètrics de mínim local i mínim global.

### 3.1. Aplicacions empresarials

Disseny de circuits integrats, distribució física d'una fàbrica, planificació del treball (MRP), programació automàtica, optimització de xarxes de telecomunicacions i gestió de carteres de clients.

### 3.2. Problema de les N reines

Col·locar N reines en un tauler N×N de manera que cap parell s'amenaci. Podem representar l'estat amb una llista de N files, una per columna, i així evitar conflictes de columna per construcció. Es compten els parells en conflicte per fila o diagonal; la solució té score=0.

```python
def conflictes(estat):
    return sum(
        estat[i] == estat[j] or abs(estat[i] - estat[j]) == j - i
        for i in range(len(estat))
        for j in range(i + 1, len(estat))
    )

print(conflictes([0, 0, 0, 0]))  # 6
print(conflictes([1, 3, 0, 2]))  # 0
```

En un tauler de 8 reines el màxim de parells és 8·7/2=28. L'estat complet té una reina per columna; moure una reina dins de la mateixa columna genera un veí. La diapositiva 11 il·lustra una cerca de quatre reines que va seleccionant candidats amb menys conflictes.

### 3.3. Propietats generals

Les diapositives descriuen la cerca local com a generalment no completa ni òptima, pel risc de quedar atrapada en extrems locals. També destaquen el menor consum de memòria i un temps habitualment favorable respecte a la cerca exhaustiva.

**Matís tècnic:** no existeix una garantia general de temps lineal o logarítmic per a tots aquests algorismes. Depèn del nombre d'iteracions, veïns i cost de l'avaluació. La memòria constant es refereix al nombre d'estats guardats en variants que mantenen un únic estat; els algorismes genètics mantenen una població.

## 4. Hill-climbing

Tria el veí que proporciona la millora més gran i repeteix fins que no hi ha cap veí millor. Si maximitzem, ens aturem quan el millor veí té puntuació menor o igual que l'actual. Si minimitzem conflictes, la comparació és a l'inrevés.

```text
actual = estat inicial
repetir:
    vei = millor successor d'actual
    si valor(vei) <= valor(actual): retorna actual
    actual = vei
```

### 4.1. Exemple amb N reines (minimització)

```python
def veines(estat):
    for c in range(len(estat)):
        for f in range(len(estat)):
            if f != estat[c]:
                nou = estat.copy()
                nou[c] = f
                yield nou

def hill_climbing(estat):
    actual = estat.copy()
    while True:
        millor = min(veines(actual), key=conflictes, default=actual)
        if conflictes(millor) >= conflictes(actual):
            return actual
        actual = millor

sol = hill_climbing([0, 0, 0, 0])
print(sol, conflictes(sol))
```

El resultat no necessàriament és una solució. Segons l'exemple de les 8 reines de la diapositiva 15, el Hill-climbing bàsic només troba una solució en el 14% de les vegades en el cas estudiat. El dibuix mostra una posició inicial amb 17 parells en conflicte i un extrem local amb un únic parell que exigeix empitjorar abans de millorar. Aquest percentatge no és universal.

### 4.2. Variants

- Moviments laterals aleatoris en zones planes: permeten explorar altres estats amb el mateix valor. Cal limitar-los per evitar cicles.
- Random restart: executar l'algorisme des de diversos estats inicials aleatoris i conservar el millor resultat.

## 5. Simulated Annealing (recuita simulada)

A diferència de Hill-climbing, permet acceptar ocasionalment moviments que empitjoren la puntuació, especialment al principi. Això facilita sortir de màxims o mínims locals. La temperatura T disminueix durant les iteracions; al principi hi ha més exploració, al final es prioritzen les millores.

Per maximitzar, `ΔE = valor(nou) − valor(actual)`. Si ΔE > 0, s'accepta el moviment; si és negatiu, s'accepta amb probabilitat `exp(ΔE/T)`. Quan T=0, s'acaba.

Exemple: per ΔE=−4, amb T=10 la probabilitat és aproximadament 0,6703; amb T=1 és 0,0183. El mateix empitjorament és molt menys probable a baixa temperatura.

```python
import math
import random

def annealing(estat, temperatura=10.0, refredament=0.995, passos=10000):
    actual = estat.copy()
    millor = actual.copy()
    for _ in range(passos):
        if temperatura < 1e-8 or conflictes(millor) == 0:
            break
        candidat = random.choice(list(veines(actual)))
        delta = conflictes(candidat) - conflictes(actual)
        # En minimització, delta positiu significa empitjorament.
        if delta <= 0 or random.random() < math.exp(-delta / temperatura):
            actual = candidat
        if conflictes(actual) < conflictes(millor):
            millor = actual.copy()
        temperatura *= refredament
    return millor
```

L'exemple pressuposa almenys dues reines i una temperatura positiva. A la diapositiva 17, el problema del viatjant de comerç mostra que la distància pot fluctuar mentre la temperatura és elevada, però tendeix a millorar amb el refredament. En condicions teòriques específiques, un refredament prou lent pot convergir a l'òptim global; una execució finita habitual no el garanteix.

## 6. Algorismes genètics

S'inspiren en l'evolució: mantenen una població de candidats, avaluen la seva aptitud i creen noves generacions mitjançant selecció, creuament i mutació.

| Terme | Significat |
|---|---|
| Població | Conjunt de k individus |
| Individu o genoma | Codificació d'una solució candidata |
| Gen | Part de la codificació |
| Fitness | Funció que mesura la qualitat de l'individu |
| Selecció | Tria de pares, normalment ponderada per fitness |
| Crossover | Combinació de fragments dels pares |
| Mutació | Modificació aleatòria de gens |
| Generació | Població obtinguda després d'una iteració |

### 6.1. Exemple de la diapositiva 21

| Individu inicial | Fitness | Probabilitat aproximada |
|---|---:|---:|
| 24748552 | 24 | 31% |
| 32752411 | 23 | 29% |
| 24415124 | 20 | 26% |
| 32543213 | 11 | 14% |

La suma de fitness és 78. Per exemple, el primer té probabilitat 24/78. La selecció no tria necessàriament sempre el millor: un individu menys apte pot contenir una part útil de la solució. Un mateix pare pot seleccionar-se més d'una vegada.

Creuament d'un punt després del tercer gen:

```text
Pare A: 327 | 52411
Pare B: 247 | 48552
Fill A: 327 | 48552
Fill B: 247 | 52411
```

Una mutació pot modificar un únic gen, per exemple `32748552` → `32748152`. La mutació aporta diversitat i ajuda a evitar la convergència prematura.

### 6.2. Pseudocodi de la diapositiva 19

```text
poblacio = població inicial
repetir:
    nova = buida
    fins que nova tingui k individus:
        pare1 = selecció ponderada per fitness
        pare2 = selecció ponderada per fitness
        fill = crossover(pare1, pare2)
        amb probabilitat petita: mutar(fill)
        afegir fill a nova
    poblacio = nova
fins a trobar fitness suficient o esgotar el temps
retornar el millor individu de la poblacio
```

### 6.3. Exemple Python didàctic amb vuit reines

```python
def genetic(n=8, k=50, generacions=500, mutacio=0.1):
    poblacio = [[random.randrange(n) for _ in range(n)] for _ in range(k)]
    maxim_parells = n * (n - 1) // 2
    millor = min(poblacio, key=conflictes).copy()
    for _ in range(generacions):
        candidat = min(poblacio, key=conflictes)
        if conflictes(candidat) < conflictes(millor):
            millor = candidat.copy()
        if conflictes(millor) == 0:
            return millor
        pesos = [1 + maxim_parells - conflictes(x) for x in poblacio]
        nova = []
        for _ in range(k):
            a, b = random.choices(poblacio, weights=pesos, k=2)
            tall = random.randrange(1, n)
            fill = a[:tall] + b[tall:]
            if random.random() < mutacio:
                fill[random.randrange(n)] = random.randrange(n)
            nova.append(fill)
        poblacio = nova
    candidat = min(poblacio, key=conflictes)
    return min([millor, candidat], key=conflictes)
```

L'exemple requereix n>=2 i k>=1. Conserva el millor candidat històric, una ampliació respecte al pseudocodi de classe. No garanteix trobar score=0 en 500 generacions. Una població gran pot explorar més possibilitats però consumeix més recursos; una mutació excessiva pot destruir estructures útils i una massa baixa pot reduir diversitat.

## 7. Comparació i llibreries

| Algorisme | Estat inicial | Estratègia | Risc principal |
|---|---|---|---|
| Backtracking | Assignació parcial | Assignar, comprovar, retrocedir | Cost combinatori |
| Hill-climbing | Complet | Millor veí | Extrems locals |
| Simulated Annealing | Complet | Veí aleatori i acceptació probabilística | Refredament inadequat |
| Genètic | Població completa | Selecció, crossover, mutació | Convergència prematura |

Llibreries esmentades: `backtracker` (backtracking), `simanneal` (recuita simulada) i `PyGAD` (genètics). La presentació no proporciona versions ni exemples d'API.

## 8. Preguntes de repàs T2.4

1. Què diferencia una assignació completa d'una solució? La solució també compleix totes les restriccions.
2. Per què el backtracking evita branques? Perquè les assignacions parcials inconsistents no poden donar una solució.
3. Quina diferència hi ha entre filtering i ordering? El primer elimina valors; el segon modifica l'ordre de cerca.
4. Què fa MRV? Tria la variable amb menys opcions disponibles.
5. Per què Hill-climbing pot fallar? Perquè no accepta empitjoraments en la versió bàsica.
6. Què controla la temperatura? La probabilitat d'acceptar moviments desfavorables.
7. Per què la mutació és important? Per introduir diversitat genètica.

---

## Exercicis d’autoavaluació resolts

### Exercici 3. CSP

A, B i C tenen domini {1,2}; les restriccions són A≠B i B≠C. Una solució és A=1, B=2, C=1. Una altra és A=2, B=1, C=2. Si s'afegeix A≠C, no existeix solució amb dos valors perquè es necessiten tres valors diferents.

### Exercici 4. Simulated Annealing

Un moviment incrementa el cost de 10 a 13. Amb temperatura 2, la probabilitat d'acceptar-lo és exp(−3/2), aproximadament 0,223. Amb temperatura 0,5 és exp(−6), aproximadament 0,00248.

### Exercici 5. Algorismes genètics

Dos genomes són 123456 i 654321. Si el tall se situa després del tercer gen, els fills són 123321 i 654456. Si el problema exigeix que no hi hagi repeticions, aquest crossover simple pot generar individus invàlids: cal una codificació o operador adaptat al domini.

## Errors típics d’examen

- Confondre una assignació completa amb una solució vàlida d'un CSP.
- No desfer assignacions quan una branca de backtracking fracassa.
- Confondre MRV (variable) amb LCV (valor).
- Aplicar el signe incorrecte a l'exponencial de Simulated Annealing.
- Suposar que la cerca local sempre troba l'òptim global.

## Glossari ràpid

| Terme | Definició |
|---|---|
| CSP | Problema de satisfacció de restriccions |
| MRV | Variable amb menys valors disponibles |
| LCV | Valor que restringeix menys altres variables |
| Fitness | Aptitud d'un candidat |
| Crossover | Creuament de genomes |