from visual import *
from particula import *
from sistemaParticulas import *
from math import *


def generaCirculo(posicionInicial, masa, numCapas, separacion, velocidadInicial, radioParti, h):
    fuente = SistemaParticulas()
    fuente.setMasaParticula(masa)

    for capa in range(1, numCapas + 1):
        radio = capa * separacion
        circunferencia = 2 * pi * radio
        n = int(circunferencia / separacion)  

        angulo = 2 * pi / n  

        for i in range(n):
            pos = radio * vector(sin(i * angulo), 0.0, cos(i * angulo))
            particula = Particula(posicionInicial + pos, velocidadInicial, radioParti, masa)
            fuente.agregaParticula(particula)

    return fuente


def generaColumna(posicionInicial, masa, numParticulasX, numParticulasY, numParticulasZ, separacion,velocidadInicial, radio):

    fuenteColumna = SistemaParticulas()
    fuenteColumna.setMasaParticula(masa)
    velocidad = velocidadInicial

    fuenteColumna = SistemaParticulas()
    for i in range(numParticulasZ):
        #codigo
        pos_en_z = posicionInicial.z + separacion * i
           
        for j in range(numParticulasY):
            #codigo
            pos_en_y = posicionInicial.y + separacion * j
           
            for k in range(numParticulasX):
                #codigo
                pos_en_x = posicionInicial.x + separacion * k
                posicion = vector(pos_en_x, pos_en_y, pos_en_z)

                if j%2 == 0: #Para que salgan en distintas posiciones cuando la fila es par
                    posicion += vector(separacion/2, 0, 0)

                parti = Particula(posicion, velocidad, radio, masa)

                fuenteColumna.agregaParticula(parti)

        
    return fuenteColumna
