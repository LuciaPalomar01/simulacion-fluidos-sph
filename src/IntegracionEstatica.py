from visual import *
import numpy as np

def MetodoEuler(posicion, velocidad, aceleracion, pasoTiempo):
    nueva_velocidad = velocidad + (aceleracion * pasoTiempo)
    if nueva_velocidad.y > 4.5:
       nueva_velocidad.y = 0.8*nueva_velocidad.y

    nueva_posicion = posicion + (nueva_velocidad * pasoTiempo)
    nueva_posicion = nueva_posicion + (0.5 * aceleracion * pasoTiempo**2) #Buscar que es ** 

    return [nueva_posicion, nueva_velocidad]
