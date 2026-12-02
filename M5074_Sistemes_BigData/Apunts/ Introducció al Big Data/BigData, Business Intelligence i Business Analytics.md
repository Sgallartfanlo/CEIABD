# BigData, Business Intelligence i Business Analytics

**Mòdul:** M5074 — Sistemes de BigData  

> Apunts d’estudi amb síntesi, exemples complementaris i contingut textual del PDF reorganitzat per pàgines. Les dades numèriques i les previsions històriques del material no s’han actualitzat.

## Diferències entre les disciplines

| Disciplina | Objectiu principal | Pregunta típica | Resultat |
|---|---|---|---|
| BigData | Capturar i processar dades massives o complexes | Com podem gestionar totes les dades? | Infraestructura i dades processades |
| Business Intelligence (BI) | Informar i descriure el negoci | Què ha passat? | Informes, KPI i dashboards |
| Business Analytics (BA) | Analitzar causes i anticipar resultats | Per què passa i què pot passar? | Prediccions i recomanacions |
| Data Science | Extreure coneixement amb mètodes científics | Quin model explica o prediu les dades? | Models i conclusions |
| IA | Automatitzar tasques associades a la intel·ligència | Com pot actuar el sistema? | Classificació, decisió o generació |

El diagrama de la pàgina 1 contraposa dades distribuïdes de BigData, BI orientada al passat i BA orientada al futur. És una simplificació didàctica: BI també pot usar dades distribuïdes, i BA pot incloure anàlisi descriptiva. No cal que tots els projectes d'IA utilitzin BigData.

### Quatre tipus d'analítica (ampliació)

- Descriptiva: què ha passat? Total de vendes mensuals.
- Diagnòstica: per què ha passat? Estudi de factors associats a una caiguda.
- Predictiva: què pot passar? Estimació de vendes futures.
- Prescriptiva: què convé fer? Selecció d'una acció sota restriccions.

### Cas integrat: comerç electrònic

```mermaid
flowchart TD
 A[Comandes i clics] --> B[BigData: ingesta i processament]
 B --> C[BI: informes de vendes]
 B --> D[BA i Data Science: previsió de demanda]
 D --> E[IA: recomanador]
 C --> F[Decisions de negoci]
 E --> F
```

Suposem que les vendes han passat de 1.000 a 1.200 unitats: BI mostra un creixement del 20%. BA investiga els factors i estima les vendes següents. Data Science desenvolupa i valida models; una aplicació d'IA pot recomanar productes. BigData és útil si el volum o la velocitat ho requereixen, però no és imprescindible per calcular el percentatge.

## Preguntes d'examen resoltes

1. **Un dashboard de facturació és BigData?** No necessàriament; és un ús de BI i pot funcionar amb dades petites o grans.
2. **Una predicció de demanda correspon a BI o BA?** Principalment BA segons la classificació del material.
3. **Ciència de dades i IA són idèntiques?** No. La ciència de dades inclou estadística, preparació i comunicació; la IA té altres aplicacions i tècniques.
4. **Quin és el propòsit comú?** Convertir informació en decisions o accions útils.


---

## Desenvolupament extens del material original

Aquesta part conserva el contingut textual de la font per facilitar el repàs detallat; els exemples de la síntesi anterior són ampliacions didàctiques.


## Pàgina 1 del PDF

### BigData, Business Intelligence i Business Analytics

- DATA SCIENCE - CIÈNCIA DE DADES - És una ciència interdisciplinària

basada en l'anàlisi de dades. El seu objectiu és generar valor a partir de la recopilació, classificació, visualització i interpretació de dades.

- BIG DATA - fa referència a un volum de dades tan ampli i complex de

dades que les tècniques tradicionals no poden abordar sent necessària una aproximació específica per a aquest tipus de problemes.

- BUSINESS INTELLIGENCE - abasta totes les tecnologies, aplicacions i

pràctiques per recollir, integrar i analitzar la informació mitjançant una anàlisi descriptiva per millorar la presa de decisions.

- BUSINESS ANALYTICS - recol·lecta, integra i analitza dades però varia

l'enfocament. Introdueix models predictius per establir tendències, esbrinar per què succeeixen les coses i fer una estimació de com es desenvoluparan les coses en el futur.

- INTEL·LIGÈNCIA ARTIFICIAL - són els sistemes o màquines que

imiten la intel·ligència humana per realitzar tasques i poden millorar iterativament a partir de la informació que recopilen.

---

*Font: material docent indicat a la capçalera. Adaptació per a estudi personal.*
