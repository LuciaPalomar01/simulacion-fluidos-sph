from visual import *
from particula import *
from sistemaParticulas import *

def calculaVecinas(sistemaParticulas,distancia):

    numeroParticulas = sistemaParticulas.getNumeroParticulas()
    
    for i in range(numeroParticulas):

        particula_i = sistemaParticulas.getParticula(i)
        posicion_i = particula_i.getPosicion()
        misVecinas = []

        for j in range (numeroParticulas):

            if (i != j): #Para que no se compare con ella misma
                particula_j = sistemaParticulas.getParticula(j)
                posicion_j = particula_j.getPosicion()
                distancia_ij = mag(posicion_j - posicion_i)

                #Comprobar distancia en el caso de ser menor es vecina
                if distancia_ij < distancia:
                    #se anade vecina
                    misVecinas.append(particula_j)

        #A la particula se le anaden sus vecinas.
        particula_i.setVecinos(misVecinas) #Anade la lista de vecinas a la particula i.
                

