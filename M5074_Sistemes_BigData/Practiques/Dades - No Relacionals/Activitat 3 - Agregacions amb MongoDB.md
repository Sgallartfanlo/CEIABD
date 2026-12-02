# Activitat 3: Agregacions amb MongoDB

**Mòdul:** M5074 – Sistemes de BigData · **Curs:** 2026/2027  

> Guia ampliada i transcripció del contingut textual de la pràctica. Les captures originals no s’incrusten; els resultats llegibles es recullen a la guia. Les ampliacions són explicatives i no representen una nova execució.


## Guia de la pràctica

La base de dades és `sample_mflix`. La col·lecció `movies` conté títols, gèneres, dates, durades i qualificacions; `comments` referencia les pel·lícules mitjançant `movie_id`.

```mermaid
flowchart LR
 A[Documents] --> B[match] --> C[unwind] --> D[group] --> E[project] --> F[sort]
```

| Fase | Paper en els exercicis |
|---|---|
| `$match` | Seleccionar Drama, Romance, dates i llindars |
| `$project` | Mostrar només els camps requerits |
| `$unwind` | Crear una entrada per gènere o pel·lícula relacionada |
| `$group` | Agrupar per classificació o gènere |
| `$avg`, `$max`, `$sum` | Mitjana, màxim i recompte |
| `$first` | Seleccionar la primera pel·lícula després d'ordenar |
| `$lookup` | Relacionar comentaris i pel·lícules |
| `$out` | Escriure el resultat en una col·lecció |

En l'exercici 1.d, popularitat significa nota mitjana, no nombre de visualitzacions. Els 12 minuts s'afegeixen a la durada màxima. En 1.e el filtre de durada i nota s'aplica abans de calcular les estadístiques: per tant, les estadístiques descriuen les pel·lícules elegibles. El límit de 218 minuts s'aplica a `runtime`, no a la durada amb tràilers. En 1.f es conserva el nom `movies_most_commented` emprat a la solució, tot i que l'exemple de l'enunciat utilitza un altre nom. La captura de la pàgina 18 confirma cinc documents. `$out` substitueix la col·lecció de sortida si ja existeix.

En l'optimització final cal filtrar els documentals abans del límit: seleccionar primer les 20 pel·lícules més premiades podria descartar documentals que pertanyen al top 3 del seu gènere. No s'han executat novament les consultes.


## Desenvolupament original per pàgines

Es conserva l’ordre dels exercicis i les explicacions de la font. Les comandes llargues poden aparèixer repartides entre pàgines; no s’han inventat sortides de les captures.


### Pàgina 3 del PDF


Activitat 3: Agregacions amb MongoDB
Nom i cognoms: Sergi Gallart Fanlo
1. (3p) Utilitzant el framework d’agregació i el shell de MongoDB, resol les següents
consultes:
a. (0.5) Troba totes les pel·lícules que entre els seus gèneres (genres) es
troba el Drama. Només volem recuperar el títol i la qualificació (rating) de
IMDB..
Nota: La captura mostra només una part dels resultats obtinguts, ja que
la consulta retorna un nombre elevat de pel·lícules. La resta de resultats
continuen més avall a la consola de MongoDB.
Comanda:


```javascript
db.movies.aggregate([
  {
    $match: {
      genres: "Drama"
    }
  },
  {
```


### Pàgina 4 del PDF


```javascript
    $project: {
      _id: 0,
      title: 1,
      "imdb.rating": 1
    }
  }
])
```


b. (0.5) Troba els títols de les tres pel·lícules romàntiques (Romance) amb
qualificació més gran a IMDB que es van llançar (released) abans del
2001.
Comanda:


```javascript
db.movies.aggregate([
```


### Pàgina 5 del PDF


```javascript
  {
    $match: {
      genres: "Romance",
      released: { $lt: ISODate("2001-01-01T00:00:00Z") }
    }
  },
  {
    $sort: {
      "imdb.rating": -1
    }
  },
  {
    $limit: 3
  },
  {
    $project: {
      _id: 0,
      title: 1
    }
  }
])
```


### Pàgina 6 del PDF


c. (0.5) Troba la quantitat de pel·lícules que hi ha de cada categoria de
qualificació (rated).
Nota: La captura mostra només una part dels resultats obtinguts, ja que
la consulta retorna un nombre elevat de pel·lícules. La resta de resultats
continuen més avall a la consola de MongoDB.
Comanda:


```javascript
db.movies.aggregate([
  {
    $group: {
      _id: "$rated",
      total_pellicules: { $sum: 1 }
    }
  },
  {
    $sort: {
      total_pellicules: -1
    }
  }
```


### Pàgina 7 del PDF


```javascript
])
```


d. (0.5) Tenint en compte les pel·lícules anteriors a l’any 2001, per cada
gènere, recupera la mitjana i la màxima qualificació a IMDB així com el
temps ajustat (runtime) (amb trailers, els quals duren 12 minuts) de la
pel·lícula més llarga, ordenant els gèneres per popularitat.
El resultat serà similar a:
{
_id: 'Documentary',
nota_media: 7.53343653250774,
mejor_nota: 9.4,
tiempo_ajustado: 1152


```javascript
  },
  {
    _id: 'Film-Noir',
    nota_media: 7.401315789473684,
    mejor_nota: 8.4,
```


tiempo_ajustado: 157


```javascript
  },
  {
    _id: 'Short',
    nota_media: 7.399065420560748,
    mejor_nota: 8.6,
```


tiempo_ajustado: 58


```javascript
  },...
```


### Pàgina 8 del PDF


Comanda:


```javascript
db.movies.aggregate([
  {
    $match: {
```


### Pàgina 9 del PDF


```javascript
      released: {
        $lt: ISODate("2001-01-01T00:00:00Z")
      }
    }
  },
  {
    $unwind: "$genres"
  },
  {
    $group: {
      _id: "$genres",
      nota_media: { $avg: "$imdb.rating" },
      mejor_nota: { $max: "$imdb.rating" },
      durada_maxima: { $max: "$runtime" }
    }
  },
  {
    $project: {
      _id: 1,
      nota_media: 1,
      mejor_nota: 1,
      tiempo_ajustado: {
        $add: ["$durada_maxima", 12]
      }
    }
  },
```


### Pàgina 10 del PDF


```javascript
  {
    $sort: {
      nota_media: -1
    }
  }
])
```


e. (0.5) Sobre la consulta anterior, a més de la informació ja recuperada,
volem  buscar quina pel·lícula recomanar de cada categoria sempre i
quan durin un màxin de 218 minuts i tinguin al menys una qualificació de
7. (pista: necessites utilitzar $first)
El resultat serà similar a:
{ _id: 'Documentary',
titulo_recomendado: 'Cosmos',
nota_recomendado: 9.3,
tiempo_recomendado: 60,
popularidad: 7.69695945945946,
mejor_nota: 9.3,
tiempo_ajustado_maslargo: 212 }
{ _id: 'Sci-Fi',
titulo_recomendado: 'Blade Runner',
nota_recomendado: 8.2,
tiempo_recomendado: 117,
popularidad: 7.3999999999999995,
mejor_nota: 8.2,
tiempo_ajustado_maslargo: 209 }
...


### Pàgina 12 del PDF


Nota: La captura mostra només una part dels resultats obtinguts, ja que
la consulta retorna un nombre elevat de pel·lícules. La resta de resultats
continuen més avall a la consola de MongoDB.


### Pàgina 13 del PDF


Comanda:


```javascript
db.movies.aggregate([
  {
    $match: {
      released: {
        $lt: ISODate("2001-01-01T00:00:00Z")
      },
      runtime: {
        $lte: 218
      },
      "imdb.rating": {
        $gte: 7
      }
    }
  },
  {
    $unwind: "$genres"
  },
  {
    $sort: {
      "imdb.rating": -1,
      title: 1
    }
  },
  {
    $group: {
```


### Pàgina 14 del PDF


```javascript
      _id: "$genres",
      titulo_recomendado: {
        $first: "$title"
      },
      nota_recomendado: {
        $first: "$imdb.rating"
      },
      tiempo_recomendado: {
        $first: "$runtime"
      },
      popularidad: {
        $avg: "$imdb.rating"
      },
      mejor_nota: {
        $max: "$imdb.rating"
      },
      durada_maxima: {
        $max: "$runtime"
      }
    }
  },
  {
    $project: {
      _id: 1,
      titulo_recomendado: 1,
      nota_recomendado: 1,
      tiempo_recomendado: 1,
```


### Pàgina 15 del PDF


```javascript
      popularidad: 1,
      mejor_nota: 1,
      tiempo_ajustado_maslargo: {
        $add: ["$durada_maxima", 12]
      }
    }
  },
  {
    $sort: {
      popularidad: -1
    }
  }
])
```


f. (0.5) Recupera les 5 pel·lícules més comentades (els comentaris es
guarden a  la col·lecció comments), retornant el títol, el seu  gènere i la
quantitat de comentaris. A més, volem guardar el resultat a la
col·lecció movies_most_commented.
> db.most_commented_movies.findOne()
< { _id: ObjectId("573a13bff29313caabd5e91e"),
sumComments: 161,
movie: { imdb: { rating: 6.4 }, title: 'The Taking of Pelham 1 2 3' } }


### Pàgina 17 del PDF


Nota: La captura mostra només una part dels cinc resultats obtinguts, ja
que mostrar-los tots en una mateixa imatge en dificulta la lectura.
S'ha comprovat mitjançant la comanda `countDocuments()` que la
col·lecció
`movies_most_commented`
conté
els
cinc
documents
sol·licitats.


### Pàgina 18 del PDF


Comanda:


```javascript
db.comments.aggregate([
  {
    $group: {
      _id: "$movie_id",
      sumComments: { $sum: 1 }
    }
  },
  {
    $sort: {
      sumComments: -1
    }
  },
  {
    $limit: 5
  },
  {
    $lookup: {
      from: "movies",
      localField: "_id",
      foreignField: "_id",
      as: "movie"
    }
```


### Pàgina 19 del PDF


```javascript
  },
  {
    $unwind: "$movie"
  },
  {
    $project: {
      _id: 1,
      sumComments: 1,
      "movie.title": 1,
      "movie.genres": 1
    }
  },
  {
    $out: "movies_most_commented"
  }
])
```


### Pàgina 20 del PDF


2. (1p) Utilitzant MongoDBCompass, millora la següent consulta que obté els tres
documentals més premiats, sempre i quan hagin guanyat algún premi:
var pipeline = [
{ $sort: {"awards.wins": -1}}, // Ordenem per premis guanyats
{ $match: {"awards.wins": { $gte: 1}}},
{ $limit: 20}, // Obtenim les 20 pel·lícules que han guanyat més d’un premi.
{ $match: {
genres: {$in: ["Documentary"]}, // Ens quedem amb els documentals


```javascript
  }},
  { $project: { title: 1, genres: 1, awards: 1}},
  { $limit: 3},
];
db.movies.aggregate(pipeline)
Consulta Millorada:
db.movies.aggregate([
  {
    $match: {
      genres: "Documentary",
      "awards.wins": { $gte: 1 }
    }
  },
  {
    $sort: {
      "awards.wins": -1
    }
  },
  {
    $limit: 3
  },
  {
    $project: {
      _id: 0,
      title: 1,
      genres: 1,
      awards: 1
    }
  }
])
```


### Pàgina 22 del PDF


Explicació de l'optimització: S'ha millorat la consulta original aplicant primer
`$match` per filtrar els documentals que han guanyat almenys un premi.
Posteriorment, s'han ordenat amb `$sort` segons el nombre de premis
guanyats i s'han seleccionat els tres primers mitjançant `$limit`.
Finalment, amb `$project`, s'han recuperat únicament els camps necessaris.
Aquesta optimització redueix el nombre de documents que s'han d'ordenar i
elimina el límit intermedi de 20 pel·lícules, que podia excloure documentals
rellevants.

