# T2.3 — Problemes de cerca amb adversari

**M5071 — Models d’Intel·ligència Artificial**

## 1. Idea general

En la cerca tradicional, un agent intenta trobar una seqüència d'accions que el porti des d'un estat inicial fins a un objectiu. En la cerca amb adversari, el resultat també depèn de les decisions d'altres agents, que poden tenir objectius incompatibles amb els nostres.

Per tant, no és suficient identificar un camí favorable: cal anticipar les respostes de l'oponent i decidir quina acció proporciona el millor resultat davant d'aquestes respostes. Una jugada aparentment excel·lent pot ser dolenta si permet una rèplica decisiva.

### 1.1. Tipus de jocs

| Criteri | Tipus | Significat | Exemple de la presentació |
|---|---|---|---|
| Resultat de les accions | Determinista | Una acció en un estat té un resultat determinat | Escacs |
| Resultat de les accions | Probabilístic | Hi intervenen esdeveniments aleatoris | Monopoly |
| Informació | Perfecta | Els jugadors coneixen tota la informació rellevant de l'estat | Escacs |
| Informació | Imperfecta | Part de la informació està oculta | Enfonsar la flota |
| Competició | Suma zero | El guany d'un jugador és la pèrdua de l'altre | Joc competitiu amb utilitats oposades |
| Competició | No suma zero | Pot existir cooperació o benefici mutu | — |
| Ordre | Per torns | Els jugadors actuen successivament | Escacs |
| Ordre | Simultani | Els jugadors decideixen al mateix temps | — |

El tema se centra en jocs **deterministes, d'informació perfecta, de suma zero i per torns**. No tots els jocs tenen aquestes propietats; altres combinacions poden requerir altres algorismes.

### 1.2. Modelització d'un joc

- **Estat:** configuració actual del joc i informació necessària per determinar les accions legals.
- **Acció:** moviment que pot realitzar el jugador actiu.
- **Successor:** estat resultant d'aplicar l'acció.
- **Estat terminal:** estat en què el joc ha acabat.
- **Funció d'utilitat:** valor numèric del resultat terminal des del punt de vista de MAX.
- **MAX:** agent que vol maximitzar la puntuació.
- **MIN:** adversari que vol minimitzar la mateixa puntuació.

Una funció d'utilitat senzilla pot donar +1 a una victòria de MAX, −1 a una derrota i 0 a un empat. També pot representar beneficis o costos finals. En un joc de suma zero, la utilitat de MIN és l'oposada a la de MAX.

### 1.3. Arbre de joc

L'arrel representa l'estat actual. Cada branca és una acció possible i els nivells alternen els torns dels jugadors. Les fulles terminals tenen utilitats conegudes. El factor de ramificació `r` indica el nombre de successors per estat (o una cota màxima); la profunditat `p` indica el nombre de nivells explorats.

## 2. Algorisme Minimax (Minmax)

Minimax calcula el valor d'una posició assumint que tots dos jugadors actuen òptimament. MAX tria el successor de valor més gran; MIN, el de valor més petit. Els valors es propaguen recursivament des de les fulles fins a l'arrel. El recorregut és semblant a DFS (cerca en profunditat).

Formalment:

- Si `s` és terminal: `V(s) = U(s)`.
- Si juga MAX: `V(s) = max(V(fill))`.
- Si juga MIN: `V(s) = min(V(fill))`.

MAX no intenta maximitzar una fulla qualsevol, sinó el resultat que pot garantir davant d'un adversari òptim. Si l'oponent comet errors, el resultat real pot ser més favorable.

### 2.1. Exemple resolt de la diapositiva 8

```mermaid
flowchart TD
 A["A MAX = 4"] --> B["B MIN = 4"]
 A --> C["C MIN = -3"]
 B --> D["D MAX = 4"]
 B --> E["E MAX = 6"]
 C --> F["F MAX = -3"]
 C --> G["G MAX = 7"]
 D --> H["-1"]
 D --> I["4"]
 E --> J["2"]
 E --> K["6"]
 F --> L["-3"]
 F --> M["-5"]
 G --> N["0"]
 G --> O["7"]
```

| Node | Operació | Valor |
|---|---|---:|
| D | max(−1, 4) | 4 |
| E | max(2, 6) | 6 |
| F | max(−3, −5) | −3 |
| G | max(0, 7) | 7 |
| B | min(4, 6) | 4 |
| C | min(−3, 7) | −3 |
| A | max(4, −3) | 4 |

La decisió òptima és anar cap a B. Tot i que a la branca dreta hi ha una fulla amb valor 7, MIN pot impedir que MAX hi arribi escollint F. Aquesta és la diferència essencial respecte a buscar simplement la puntuació màxima de l'arbre.

### 2.2. Pseudocodi (diapositiva 9)

```text
VALUE(estat):
    si estat és terminal: retorna UTILITAT(estat)
    si torn = MAX: retorna MAX_VALUE(estat)
    si torn = MIN: retorna MIN_VALUE(estat)

MAX_VALUE(estat):
    v = -infinit
    per cada successor:
        v = max(v, VALUE(successor))
    retorna v

MIN_VALUE(estat):
    v = +infinit
    per cada successor:
        v = min(v, VALUE(successor))
    retorna v
```

Els infinits inicials garanteixen que el primer successor actualitzi el valor. El cas base evita que la recursivitat continuï després d'un estat terminal. Per obtenir la jugada, a més del valor, es guarda l'acció associada al millor successor de l'arrel.

### 2.3. Implementació didàctica en Python

Representem cada node intern amb una llista de fills i cada fulla amb un nombre. Aquest exemple pressuposa alternança estricta de torns.

```python
def minimax(node, maximitza=True):
    if isinstance(node, (int, float)):
        return node
    valors = (minimax(fill, not maximitza) for fill in node)
    return max(valors) if maximitza else min(valors)

arbre = [[[-1, 4], [2, 6]], [[-3, -5], [0, 7]]]
print(minimax(arbre))  # 4
print(max(range(len(arbre)), key=lambda i: minimax(arbre[i], False)))  # 0
```

### 2.4. Propietats i complexitat

| Propietat | Minimax |
|---|---|
| Completitud | Sí, en un arbre finit i amb exploració completa |
| Optimalitat | Sí, amb utilitats correctes i joc òptim |
| Temps | O(r^p) |
| Espai | O(r·p) en la formulació DFS de les diapositives |

La quantitat de fulles d'un arbre regular és `r^p`. Si r=10 i p=6, hi pot haver un milió de fulles. Això explica la lentitud dels jocs amb moltes accions possibles. **Aclariment:** amb generació de successors d'un en un, l'espai auxiliar pot reduir-se a O(p); no s'ha de confondre el cost espacial amb l'exponencial temporal.

## 3. Poda Alpha-Beta

És una optimització de Minimax que evita explorar branques que no poden modificar la decisió final. No altera el valor minimax de l'arrel si l'exploració i la poda són correctes.

### 3.1. Significat d'alpha i beta

- `α`: millor límit inferior que MAX ja pot assegurar al llarg del camí.
- `β`: millor límit superior que MIN ja pot assegurar al llarg del camí.
- Inicialment `α = −∞` i `β = +∞`.
- En nodes MAX s'actualitza alpha: `α = max(α, v)`.
- En nodes MIN s'actualitza beta: `β = min(β, v)`.
- Quan `α >= β`, es poden deixar d'explorar els fills pendents.

En MAX es poda si `v >= β`: algun MIN anterior ja disposa d'una alternativa igual o millor per a ell. En MIN es poda si `v <= α`: algun MAX anterior ja té una alternativa igual o millor per a ell. Els límits es transmeten a les crides recursives; la funció retorna el valor, no els límits (diapositiva 15).

### 3.2. Exemple de les diapositives 13–14

```text
                 A (MAX)
              /          \
          B (MIN)       C (MIN)
          /    \         /    \
       D MAX  E MAX    F MAX  G MAX
       2  3   5  9     0  1   7  5
```

1. D calcula max(2,3)=3. B actualitza beta a 3.
2. E rep beta=3 i examina la fulla 5. Com que 5 >= 3, es poda la fulla 9. MIN no preferirà E a D.
3. B retorna 3. A actualitza alpha a 3.
4. F calcula max(0,1)=1. C actualitza beta a 1.
5. Com que alpha=3 >= beta=1, C no necessita visitar G. Es poden podar 7 i 5.
6. A selecciona B, amb valor 3.

S'han visitat 5 de les 8 fulles. E només necessita establir una cota suficient per podar: el seu valor exacte és 9, però no cal conèixer-lo durant aquesta cerca.

### 3.3. Python

```python
def alphabeta(node, maximitza=True, alpha=float('-inf'), beta=float('inf')):
    if isinstance(node, (int, float)):
        return node
    if maximitza:
        v = float('-inf')
        for fill in node:
            v = max(v, alphabeta(fill, False, alpha, beta))
            alpha = max(alpha, v)
            if alpha >= beta:
                break
    else:
        v = float('inf')
        for fill in node:
            v = min(v, alphabeta(fill, True, alpha, beta))
            beta = min(beta, v)
            if alpha >= beta:
                break
    return v

arbre = [[[2, 3], [5, 9]], [[0, 1], [7, 5]]]
assert alphabeta(arbre) == minimax(arbre) == 3
```

### 3.4. Propietats, ordenació i memòria cau

| Propietat | Alpha-Beta |
|---|---|
| Completitud | Sí, amb arbre finit |
| Optimalitat | Mateixa decisió òptima que Minimax (pot triar un empat diferent) |
| Pitjor temps | O(r^p) |
| Millor temps | O(r^(p/2)) amb ordenació ideal |
| Espai | O(r·p) amb successors materialitzats |

L'ordre dels successors és determinant. És útil prioritzar moviments prometedors mitjançant coneixement del domini, com les captures en escacs. També es poden guardar estats repetits en una memòria cau o diccionari.

**Aclariment tècnic:** en Alpha-Beta, els valors obtinguts després d'una poda poden ser només cotes. Una memòria cau de transposicions ha de distingir valors exactes, cotes inferiors i superiors, i tenir en compte el torn i la profunditat.

## 4. Minimax amb profunditat limitada

Fins i tot amb poda, hi ha arbres massa grans per arribar sempre a estats terminals. S'estableix una profunditat màxima i, quan s'hi arriba sense acabar el joc, s'utilitza una **funció d'avaluació** que estima la qualitat de l'estat. És anàloga a una heurística, però estima la utilitat de la posició.

La diapositiva 19 proposa per a dames:

`Faval(s) = 2·r_agent(s) + d_agent(s) − 2·r_oponent(s) − d_oponent(s)`

Interpretant r com les peces de més valor i d com les altres peces (la diapositiva no defineix explícitament els símbols), es dona pes doble a les primeres. Si els recomptes són 3 i 4 per a l'agent i 2 i 5 per a l'oponent, la puntuació és 6+4−4−5=1.

```text
MINIMAX_LIMITAT(estat, profunditat):
    si estat terminal: retorna utilitat real
    si profunditat = 0: retorna avaluació estimada
    si juga MAX: retorna màxim dels fills amb profunditat - 1
    si juga MIN: retorna mínim dels fills amb profunditat - 1
```

La cerca limitada retorna una decisió quan hi ha accions legals, però no garanteix trobar una solució terminal ni una jugada globalment òptima. El temps és O(r^p), amb p ara limitat, i l'espai segueix el patró DFS. La qualitat de l'avaluació i la profunditat condicionen el resultat.

## 5. Llibreria indicada

La presentació cita **easyAI**, una llibreria educativa de Python per a jocs amb adversari. No especifica una API concreta ni una versió.

## 6. Preguntes de repàs T2.3

1. Per què MAX no tria simplement la fulla de valor més alt? Perquè MIN controla part de les decisions.
2. Què diferencia utilitat i avaluació? La primera és el resultat terminal; la segona estima una posició no terminal.
3. Quan es poda? Quan alpha >= beta.
4. Canvia Alpha-Beta el valor minimax? No, si s'aplica correctament.
5. Què passa amb una ordenació dolenta? Pot no produir gairebé cap poda i tenir el mateix cost que Minimax.
6. Per què limitar la profunditat perd optimalitat? Perquè les estimacions poden no coincidir amb el resultat final.

---

## Exercicis d’autoavaluació resolts

### Exercici 1. Minimax

MAX té dos successors MIN: el primer té fulles 5 i 2; el segon, 4 i 3. El primer val min(5,2)=2 i el segon min(4,3)=3. MAX escull el segon successor, valor 3.

### Exercici 2. Poda Alpha-Beta

Si MAX ja disposa d'una alternativa amb valor 6 i un successor MIN examina una primera fulla amb valor 4, beta=4 i alpha=6. Es pot podar la resta de successors de MIN perquè el seu valor final no serà superior a 4.

## Errors típics d’examen

- Confondre el millor valor d'una fulla amb el valor Minimax.
- Actualitzar beta en MAX o alpha en MIN en comptes de fer-ho al revés.
- Considerar que un valor retornat després d'una poda sempre és exacte.

## Glossari ràpid

| Terme | Definició |
|---|---|
| DFS | Cerca en profunditat |
| MAX / MIN | Jugadors que maximitzen o minimitzen la utilitat |
| Alpha / Beta | Límits de cerca per descartar branques |
| Heurística | Estimació que ajuda a dirigir la cerca |