# Simulación de fluidos con SPH en Python 💧

Simulador de fluidos por partículas basado en **SPH** (*Smoothed Particle Hydrodynamics*), escrito en **Python** con **VPython**. Una fuente circular va soltando el fluido capa a capa. El fluido cae por gravedad, choca con una **esfera** y con las paredes de una **caja**, y termina asentándose en el fondo. La simulación se puede **exportar fotograma a fotograma en formato binario de RealFlow** para renderizarla después.

| | |
|---|---|
| **Asignatura** | Mecánica de Fluidos (2º cuatrimestre) |
| **Curso académico** | 2023-2024 |
| **Titulación** | Grado en Ingeniería Informática y Tecnologías Virtuales, Universidad Loyola |
| **Autora** | Lucía Palomar Sánchez (trabajo individual) |
| **Fechas** | Del 12 al 17 de junio de 2024 (entrega final) |
| **Tecnologías** | Python 2.7 · VPython (`visual`) · NumPy · RealFlow (exportación) · Maxwell Render (vídeo) |

---

## Vídeos

En [`videos/`](videos) están las grabaciones entregadas con el trabajo:

- [video1.mp4](videos/video1.mp4)
- [video2.mp4](videos/video2.mp4): render de la simulación exportada.
- [video3.mp4](videos/video3.mp4)

## Cómo funciona

En cada paso de tiempo (Δt = 0,005 s) el bucle principal de [`main.py`](src/main.py) hace lo siguiente:

1. **Emisión:** cada ~0,046 s la fuente genera una nueva capa circular de partículas, hasta 14 capas.
2. **Vecinas:** busca las partículas vecinas de cada una dentro del radio de soporte *h* con una **tabla hash espacial** (`vecinosHash.py`). También hay una versión por fuerza bruta (`vecinas.py`) para comparar.
3. **Dinámica SPH:** calcula la densidad y las fuerzas internas de presión y viscosidad con los núcleos SPH (`dinamicaEstable.py`). En `dinamica.py` queda la versión SPH clásica, con la función núcleo, su gradiente y su laplaciano.
4. **Colisiones:** comprueba si cada partícula choca con la caja o con la esfera y, si choca, hace que rebote: la componente normal de la velocidad se invierte con un coeficiente de rebote de 0,8 y la tangencial se frena con un rozamiento de 0,9 (`GestorColisiones.py`).
5. **Integración:** aplica la gravedad y avanza posición y velocidad con el método de Euler (`IntegracionEstatica.py`).
6. **Exportación:** cada 30 pasos guarda un fotograma `.bin` para RealFlow (`ExportadorBin.py`).

## Extras implementados (6 de 8)

1. **Modelo versátil:** se pueden cambiar los parámetros iniciales (masa, viscosidad, *h*, velocidad…) y el sistema se sigue estabilizando.
2. **Columna circular:** las partículas de cada capa se colocan en circunferencias concéntricas, calculando el ángulo entre partículas según el radio de cada anillo.
3. **Fuente capa a capa:** la primera capa se crea antes del bucle, y las demás van apareciendo dentro del bucle con la separación calculada y desplazadas de forma alterna.
4. **Exportador binario para RealFlow.**
5. **Colisión múltiple:** con las paredes de la caja y con una esfera, usando como límite el radio más un espesor de tolerancia.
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

El código usa **VPython clásico** (`from visual import *`), que solo funciona con **Python 2.7** (VPython 5/6):

```bash
cd src
python main.py
```

Se abre una ventana 3D con la caja, la esfera y el fluido. Los fotogramas para RealFlow se guardan en `src/archivosBIN/`.

**Probado** (diciembre de 2026) con Python 3.10, sustituyendo el módulo `visual` por uno sin ventana que implementa solo los vectores, y sin modificar el código del proyecto. En 600 pasos (3 s de simulación):

- se generan las 3.330 partículas;
- todos los valores se mantienen finitos;
- ninguna partícula sale de la caja ni atraviesa la esfera;
- el fluido termina asentado en el fondo;
- se exportan los fotogramas `.bin`.

## Créditos

La estructura de clases (`Particula`, `SistemaParticulas`, caja…), la búsqueda de vecinas con tabla hash y la plantilla del exportador binario de RealFlow parten del material de las prácticas de la asignatura. El resto (la fuente circular capa a capa, las colisiones múltiples, el ajuste de la dinámica SPH y la escena) es trabajo propio.

---

*Proyecto académico de la asignatura de Mecánica de Fluidos, Grado en Ingeniería Informática y Tecnologías Virtuales (Universidad Loyola).*
