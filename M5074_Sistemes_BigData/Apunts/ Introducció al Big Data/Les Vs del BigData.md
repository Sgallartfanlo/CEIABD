# Les Vs del BigData

**Mòdul:** M5074 — Sistemes de BigData  

> Apunts d’estudi amb síntesi, exemples complementaris i contingut textual del PDF reorganitzat per pàgines. Les dades numèriques i les previsions històriques del material no s’han actualitzat.

## Les cinc V explicades

El volum és la quantitat de dades; la velocitat indica la freqüència d'arribada i les necessitats de processament; la varietat descriu la diversitat de formats; la veracitat representa la confiança i qualitat; el valor és el benefici que s'obté amb decisions basades en la informació.

| V | Com es pot avaluar | Exemple de problema | Resposta possible |
|---|---|---|---|
| Volum | GB/dia, TB totals | Disc insuficient | Distribució i compressió |
| Velocitat | Esdeveniments/s, latència | Cua creixent | Ingesta i processament de fluxos |
| Varietat | Nombre de formats i esquemes | Camps incompatibles | Transformació i metadades |
| Veracitat | Errors, duplicats, valors absents | Sensor avariat | Validació i neteja |
| Valor | Indicadors de negoci | Dades sense ús | Definir objectius |

### Formats de dades

Una taula relacional té camps definits; un document JSON té claus i valors que proporcionen estructura flexible; una gravació d'àudio necessita processament específic per extreure'n informació semàntica.

```json
{"sensor": "A1", "temperatura": 23.5, "unitat": "C"}
```

### Dels esdeveniments al valor

```mermaid
flowchart LR
 A[Esdeveniment] --> B[Dades] --> C[Informació] --> D[Coneixement] --> E[Saviesa] --> F[Valor]
```

Exemple: un pagament és un esdeveniment; el registre amb import i data és una dada; agrupar pagaments per client genera informació; un model de patrons aporta coneixement; saber quan revisar una operació aporta criteri; reduir pèrdues mitjançant una decisió adequada genera valor.

## Repàs actiu

- JSON és necessàriament una taula? No, és un format semiestructurat habitual.
- Per què la veracitat condiciona el valor? Perquè dades errònies poden produir decisions equivocades.
- És suficient tenir un model predictiu per generar valor? No, cal aplicar-lo de manera útil.


---

## Desenvolupament extens del material original

Aquesta part conserva el contingut textual de la font per facilitar el repàs detallat; els exemples de la síntesi anterior són ampliacions didàctiques.


## Pàgina 2 del PDF

V’sl  BigData

### Índex

Les Vs del BigData Volum Velocitat Varietat Dades estructurades Dades no estructurades Dades semiestructurades Veracitat Valor Des dels esdeveniments al valor


## Pàgina 3 del PDF

V’sl  BigData

### Les Vs del BigData

Volum

Quantitat de dades generades i emmagatzemades. Aquesta quantitat determina si es considera Big Data i el valor que podria aportar. A quina escala de dades s'està operant?

Quin ordre de magnitud? GB o PB?

D'on venen totes aquestes dades?

- Dades d'usuaris i clients d'institucions i empreses.

- Dades generades per transaccions (compres, transferències...).

- Dades adquirides per sensors (de temperatura, d'humitat...).

- Dades pujades a xarxes socials (textos, imatges, vídeos...).

- Dades relacionades amb la salut (historials i proves realitzades a pacients).

- Dades de geolocalització (posicionament a cada moment segons GPS).

- Dades desades en logs (de tots els accessos que fem a pàgines web).

- Dades produïdes per Internet de les coses (dels diversos dispositius IoT).

- Dades produïdes per la genòmica (cada vegada que se seqüència un genoma).

- Dades de meteorologia (informació obtinguda per satèl·lits i les prediccions

realitzades a partir d'aquesta).

- Dades produïdes per càmeres (imatges estàtiques i vídeos produïts).

- Dades produïdes per micròfons (enregistraments de so produïts).

- Dades de RFID (aquelles amb què es tracten en realitzar identificació per

radiofreqüència).

- Dades produïdes pels sectors energètic i industrial (tota la informació que es genera

al voltant de l'energia i la indústria).

- Dades Open Data (totes les dades obertes alliberades governamental o no

governamental).

Velocitat

La ràtio a què es generen i es processen aquestes dades per complir els objectius.

Generalment, el Big Data es genera a una freqüència alta i de manera contínua. Quina és la freqüència dels esdeveniments que es processen?

Al món es generen cada 60 segons:

- 350.000 tweets.

- 300 hores de vídeo pujats a YouTube (més els que pugin a altres plataformes).

- 171 milions de correus electrònics.

- 330GB d'informació generats per sensors de motors d'avions comercials.

Any 2022: 7870 milions de persones al món.

Problema: obtenir-los i integrar-los amb els existents segons es van produint (sense cessar).

D'aquí neixen les estratègies de processament de tipus streaming.


## Pàgina 4 del PDF

V’sl  BigData

Varietat

La tipologia i naturalesa de les dades. La seva variació i diversitat. Es compon de dades estructurades, no estructurades i semiestructurades. Quantes fonts de dades hi ha al sistema? Si les dades són estructurades, el vostre esquema varia en el temps?

Dades estructurades

Les dades estructurades tenen definida la seva longitud, mida i format (tipus). Aquesta organització externa en facilita el processament i l'emmagatzematge en bases de dades.

L'exemple més senzill de dades estructurades són les emmagatzemades a les bases de dades relacionals en forma de taules.

Dades no estructurades

Les dades no estructurades es caracteritzen per no tenir un esquema fix, solen estar produïdes per fonts heterogènies. Aquestes dades no han estat organitzades en formats òptims per al seu processament i emmagatzematge.

Com a exemples de dades no estructurades podem considerar les categories següents:

- Documents

- Imatges

- Vídeos

- Àudio

Dades semiestructurades

Les dades semiestructurades són una barreja entre els dos tipus anteriors. Aquestes dades no tenen una estructura fixa com les dades estructurades, però, estan organitzades mitjançant metadades (informació associada) o mitjançant relacions simples entre elles.

A causa d'aquestes característiques, les dades semiestructurades són més fàcils de processar que les dades no estructurades. Sovint, les dades semiestructurades s'anomenen autodescriptives, ja que contenen les etiquetes o separadors necessaris per separar els seus camps i elements.

El marcatge implícit d'aquestes dades en facilita l'ús per a la comunicació entre aplicacions i la serialització. Un exemple de dades semiestructurades són les dades emmagatzemades a JSON o XML.


## Pàgina 5 del PDF

V’sl  BigData

Veracitat

Es refereix a l'origen i la confiança que es té a les dades. La qualitat de les dades és fonamental per determinar-ne el potencial valor i rellevància. Pots confiar en les dades?

S'han de fer operacions de neteja abans de manipular les dades?

Valor

Les dades han de ser útils i generar-ne un valor.

Operacions amb grans quantitats de dades

- Capturar-los des dels seus orígens.

- Integrar-los per poder-los emmagatzemar de manera unificada.

- Emmagatzemar-los d'una manera distribuïda i replicada, gràcies a això

aconseguim alts valors de

- disponibilitat.

- Tractar-los de forma distribuïda, emprant per a això un alt nombre de màquines

que els processen en paral·lel.

- Aplicar tècniques de mineria de dades (també anomenat ciència de dades quan

aquesta mineria de dades es realitza en ambients Big Data) per crear models predictius.

- Usar aquests models per fer prediccions a utilitzar en sistemes automàtics.

- Crear visualitzacions i quadres de comandament usant tant les mateixes dades

com els models creats per així donar suport a la presa de decisions.

Aportacions i beneficis

- Generar registres més detallats mitjançant la integració des de diverses fonts.

- Optimitzar les operacions d'institucions i empreses.

- Poder actuar de manera intel·ligent basant-nos en l'evidència de les dades.

- Identificar nous mercats.

- Realitzar prediccions basant-nos en models creats a partir de les dades.

- Detectar casos de frau i impagaments.

- Donar suport a la presa de decisions.

- Realitzar descobriments científics.

- Ajudar els metges a detectar malalties en funció de l'historial dels pacients i les

proves que se'ls realitzen.

- Crear nous fàrmacs més efectius i amb menys efectes secundaris.

Des dels esdeveniments al valor

Esdeveniments → Dades → Informació → Coneixement → Saviesa → Valor


## Pàgina 6 del PDF

V’sl  BigData

Esdeveniments

- Una estació meteorològica una mesura de temperatura, humitat, pressió

atmosfèrica, etc.

- Una càmera pren imatges dins d'una fàbrica.

- Algú demana un préstec.

- Algú fa una trucada telefònica.

- Algú fa un pagament amb targeta.

- Un hospital fa una prova mèdica a un pacient.

Dades Esdeveniments reflectits

- Registres de bases de dades.

- Fitxers (en diversos possibles formats).

Informació Dades amb context/organització

- Diferents registres referents a pagaments amb targeta queden emmagatzemats en

una mateixa taula.

- Fem servir jerarquies de carpetes per organitzar diferents fitxers en funció del seu

tipus o significat (fotografies, àudios, factures, ...) Coneixement Informació + significat

- Models mitjançant els quals es representa la realitat i que poden ser utilitzats per

realitzar prediccions Saviesa Afegint l'enteniment necessari per saber com fer servir els models.

Valor La saviesa per ella mateixa no genera cap valor. Prendre decisions basant-nos-hi sí.

Decisions sense ús de dades vs Decisions basades en saviesa des de les dades → Valor afegit.

---

*Font: material docent indicat a la capçalera. Adaptació per a estudi personal.*
