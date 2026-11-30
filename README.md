# Segmentador de hashtags y URLs sin espacios

Proyecto grupal de **Análisis de Algoritmos y Estrategias de Programación**. Compara una solución por **fuerza bruta recursiva** con una solución por **programación dinámica** para segmentar cadenas sin espacios y encontrar una división válida de costo mínimo.

## Integrantes

- Carrasco Marin, Jose Cristian
- Rey Saldaña, Boris Igor
- Roman Tito, Carlos Jhojan
- Silva Alcalde, Marco Antonio
- Sulca Portocarrero, Andry Jareh
- Quispe Huaman, Erick Edison

## Estructura del repositorio

```text
EF_G10/
├── README.md
├── python/
│   ├── segmentador.py
│   ├── segmentadorFB.py
│   ├── buscador_hashtags.py
│   └── benchmark.py
└── pseint/
    ├── FuerzaBruta.psc
    └── SegmentadorDP.psc
```

Esta estructura coincide con lo mostrado en la presentación final.

## 1. Programación Dinámica

`python/segmentador.py` contiene la solución principal mediante programación dinámica bottom-up.

- `dp[i]`: costo mínimo para segmentar el texto hasta la posición `i`.
- `anterior[i]`: posición del último corte que produjo ese costo.
- Al final se reconstruye la solución retrocediendo mediante `anterior`.

## 2. Fuerza Bruta

`python/segmentadorFB.py` implementa una solución recursiva sin memoización.

Desde una posición inicial prueba todos los finales posibles del siguiente segmento, resuelve recursivamente el resto y conserva la alternativa de menor costo.

Fuerza bruta y programación dinámica utilizan la **misma limpieza y las mismas reglas de costo**, de modo que la comparación es justa.

## 3. Pseudocódigos PSeInt

- `pseint/FuerzaBruta.psc`: pseudocódigo de búsqueda exhaustiva/recursiva.
- `pseint/SegmentadorDP.psc`: pseudocódigo de programación dinámica bottom-up.

Los pseudocódigos trabajan sobre una cadena ya limpia para concentrarse en la estrategia algorítmica principal.

## 4. Limpieza de hashtags y URLs

La función `limpiar()` permite trabajar con hashtags y URLs sencillas.

Ejemplos:

```text
#clasesdearteperu
-> clasesdearteperu
-> clases | de | arte | peru

https://www.tienda.com/cursosdeprogramacion
-> cursosdeprogramacion
-> cursos | de | programacion

www.universidad.com
-> universidad
```

En una URL con ruta se segmenta la parte ubicada después del dominio.

## 5. Buscador de hashtags

`python/buscador_hashtags.py` es una **demostración de aplicación**. Simula una pequeña colección de publicaciones y muestra cómo la segmentación permite buscar palabras completas dentro de hashtags.

No es un algoritmo distinto: usa el segmentador por programación dinámica como componente.

## 6. Comparación experimental

`python/benchmark.py` compara ambas estrategias con los mismos datos.

Escenarios usados en la presentación:

| Escenario | Fuerza Bruta | Programación Dinámica |
|---|---:|---:|
| `clasesdearteperu` (n=16) | 706 operaciones | 136 operaciones |
| `diadeplayaconfamiliaenlima` (n=26) | 5713 operaciones | 351 operaciones |

Los tiempos pueden variar según el equipo; el número de operaciones permanece estable para las mismas entradas.

## Ejecución

Desde la carpeta `python`:

```bash
python segmentador.py
python segmentadorFB.py
python buscador_hashtags.py
python benchmark.py
```

## Ejemplos esperados

```text
#clasesdearteperu
-> clases | de | arte | peru
-> costo 4

https://www.tienda.com/cursosdeprogramacion
-> cursos | de | programacion
-> costo 3
```

## Limitaciones

- La segmentación depende de las palabras disponibles en el diccionario `COSTOS`.
- La versión de fuerza bruta puede crecer rápidamente al aumentar la longitud de la cadena porque recalcula subproblemas.
- La versión dinámica evita esas repeticiones almacenando el mejor resultado para cada posición.
