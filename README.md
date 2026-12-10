# Simulación de fluidos con SPH en Python

Simulador de fluidos basado en partículas mediante el método *Smoothed Particle Hydrodynamics* (SPH), desarrollado en Python con VPython. En la escena, una fuente circular emite el fluido capa a capa; las partículas caen por efecto de la gravedad, colisionan con una esfera y con las paredes de una caja y terminan asentándose en el fondo. Además, la simulación puede exportarse fotograma a fotograma en el formato binario de RealFlow para su posterior renderizado.

| | |
|---|---|
| **Asignatura** | Mecánica de Fluidos |
| **Titulación** | Grado en Ingeniería Informática y Tecnologías Virtuales, Universidad Loyola |
| **Autor** | Lucía Palomar Sánchez |
| **Año** | 2024 |
| **Tecnologías** | Python 2.7 · VPython (`visual`) · NumPy · RealFlow (exportación) · Maxwell Render (vídeo) |

---

## Vídeos

En la carpeta [`videos/`](videos) se encuentran las grabaciones entregadas con el trabajo:

- [video1.mp4](videos/video1.mp4)
- [video2.mp4](videos/video2.mp4): render de la simulación exportada.
- [video3.mp4](videos/video3.mp4)

## Funcionamiento

La simulación avanza con un paso de tiempo de 0,005 s, y en cada paso el bucle principal de [`main.py`](src/main.py) ejecuta las siguientes fases:

1. **Emisión:** cada 0,046 s aproximadamente, la fuente genera una nueva capa circular de partículas, hasta un total de 14 capas.
2. **Búsqueda de vecinas:** para cada partícula se buscan sus vecinas dentro del radio de soporte *h* mediante una tabla *hash* espacial (`vecinosHash.py`). Se incluye también una versión por fuerza bruta (`vecinas.py`) para comparar ambos métodos.
3. **Dinámica SPH:** se calculan la densidad y las fuerzas internas de presión y viscosidad a partir de los núcleos SPH (`dinamicaEstable.py`). En `dinamica.py` se conserva la versión SPH clásica, con la función núcleo, su gradiente y su laplaciano.
4. **Colisiones:** se comprueba si cada partícula choca con la caja o con la esfera y, en ese caso, se resuelve el rebote: la componente normal de la velocidad se invierte con un coeficiente de restitución de 0,8 y la componente tangencial se reduce con un rozamiento de 0,9 (`GestorColisiones.py`).
5. **Integración:** se aplica la gravedad y se actualizan la posición y la velocidad mediante el método de Euler (`IntegracionEstatica.py`).
6. **Exportación:** cada 30 pasos se guarda un fotograma `.bin` para RealFlow (`ExportadorBin.py`).

## Extras implementados

1. **Modelo versátil:** los parámetros iniciales (masa, viscosidad, *h*, velocidad, etc.) pueden modificarse y el sistema sigue estabilizándose.
2. **Columna circular:** las partículas de cada capa se colocan en circunferencias concéntricas, calculando el ángulo entre partículas en función del radio de cada anillo.
3. **Fuente capa a capa:** la primera capa se crea antes del bucle y las siguientes se van generando dentro de él, con la separación calculada y desplazadas de forma alterna.
4. **Exportador binario para RealFlow.**
5. **Colisión múltiple:** con las paredes de la caja y con una esfera, utilizando como límite el radio más un espesor de tolerancia.
6. **Vídeo renderizado con Maxwell.**

## Estructura del repositorio

```
src/
├── main.py                 # escena, parámetros y bucle de simulación
├── particula.py            # clase Particula (posición, velocidad, masa, vecinas, fuerzas…)
├── sistemaParticulas.py    # conjunto de partículas
├── FuenteCircular.py       # generación de capas circulares (y columna rectangular)
├── vecinosHash.py          # búsqueda de vecinas con tabla hash espacial
├── vecinas.py              # búsqueda de vecinas por fuerza bruta
├── dinamica.py             # SPH clásico (densidad, presión, viscosidad)
├── dinamicaEstable.py      # SPH estable (el que usa main.py)
├── GestorColisiones.py     # colisiones con la caja y la esfera
├── IntegracionEstatica.py  # integrador de Euler
├── caja.py, contorno.py    # caja contenedora y su representación
├── ExportadorBin.py        # exportación de fotogramas a .bin de RealFlow
└── archivosBIN/            # aquí se guardan los fotogramas exportados
videos/                     # vídeos de la simulación
```

## Cómo ejecutarlo

El código utiliza la versión clásica de VPython (`from visual import *`), que solo funciona con Python 2.7 (VPython 5/6):

```bash
cd src
python main.py
```

Al ejecutarlo se abre una ventana 3D con la caja, la esfera y el fluido, y los fotogramas para RealFlow se guardan en `src/archivosBIN/`.

Para comprobar que la simulación sigue funcionando, se ha ejecutado con Python 3.10 sustituyendo el módulo `visual` por uno sin ventana que solo implementa los vectores, sin modificar el código del proyecto. En 600 pasos (3 s de simulación) se generan las 3.330 partículas, todos los valores se mantienen finitos, ninguna partícula sale de la caja ni atraviesa la esfera, el fluido termina asentado en el fondo y se exportan correctamente los fotogramas `.bin`.

## Créditos

La estructura de clases (`Particula`, `SistemaParticulas`, la caja, etc.), la búsqueda de vecinas con tabla *hash* y la plantilla del exportador binario de RealFlow parten del material de las prácticas de la asignatura. El resto, es decir, la fuente circular capa a capa, las colisiones múltiples, el ajuste de la dinámica SPH y la escena, es trabajo propio.

---

*Proyecto académico de la asignatura de Mecánica de Fluidos, Grado en Ingeniería Informática y Tecnologías Virtuales (Universidad Loyola).*
