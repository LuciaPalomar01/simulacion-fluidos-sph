from visual import *
from particula import *
from sistemaParticulas import *
import math

'''
Este template de clase estatica es posible calcular la fuerza interna en un
modelo SPH estabilizado y simplificado. 
'''
'''
 import dinamicaEstable
 
'''
def calculaFuerzas(sistemaParticulas,K,h,viscosidad):

    calculaDensidad(sistemaParticulas,h)
    calculaFuerzasPSPH(sistemaParticulas,K,h,viscosidad)


def calculaDensidad(sistemaParticulas,h):
    #aqui calculas las densidades de las particulas
    n = sistemaParticulas.getNumeroParticulas()

    for i in range(n):
        #para cada particula i
        particula_i = sistemaParticulas.getParticula(i)
        vecinas = particula_i.getVecinos()
        numVecinas = len(vecinas)
        rho_i = 0.0

        for j in range(numVecinas):
        #rho_i = \sum_{N(i)}m_j Wij
            #masa de particula j
            masa = vecinas[j].getMasa()
            #calculas kernel {kernel(h,distancia)}
            distancia = vecinas[j].getPosicion() - particula_i.getPosicion()
            distancia = mag(distancia)
            #h = self.h
            calculaKernel = kernel(h,distancia)
            rho_j = masa * calculaKernel 
            rho_i = rho_i + rho_j
        particula_i.setDensidad(rho_i)

def calculaFuerzasPSPH(sistemaParticulas,K,h,viscosidad):
    n = sistemaParticulas.getNumeroParticulas()

    for i in range(n):
        fuerzaTotal = vector(0.0,0.0,0.0)
        particula_i = sistemaParticulas.getParticula(i)
        vecinas = particula_i.getVecinos()
        numVecinas = len(vecinas)
        posicion_i = particula_i.getPosicion()
        densidad_i = particula_i.getDensidad()
        fuerzaPresion = vector(0.0,0.0,0.0)
        fuerzaViscosidad = vector(0.0,0.0,0.0)

        for j in range(numVecinas):
            particula_j = vecinas[j]
            posicion_j = particula_j.getPosicion()
            densidad_j = particula_j.getDensidad()
            direccion = posicion_j - posicion_i
            distancia = mag(direccion)             
            direccion = norm(direccion)   

            if distancia < h:
                fPresion = vector(0.0,0.0,0.0)  
                incremento = distancia - h
                gradienteKernel = gradKernel(h,distancia)
                
                rho_max = densidad_i
                if(densidad_j > rho_max):
                    rho_max = densidad_j
                modulo_densidad = 0.5 * ((densidad_i+densidad_j)/rho_max)
                modulo_densidad = (K * modulo_densidad)
                
                modulo = modulo_densidad * incremento * gradienteKernel
                fPresion.x = (modulo*0.6) * direccion.x
                fPresion.y = (modulo*0.75) * direccion.y
                fPresion.z = (modulo*0.65) * direccion.z
                fuerzaPresion = fuerzaPresion + fPresion
            #///////////////////////
            #Ahora la viscosidad
            fViscosidad = vector(0.0,0.0,0.0)
            ''' '''
            #esta fuerza de viscosidad no requiere del laplaciano de la funcion kernel
            vrelativa = particula_i.getVelocidad() - particula_j.getVelocidad()
            modProyectado = vrelativa.dot(direccion)#producto escalar de vrelativa y direccion
            vrelativa = (modProyectado*direccion)#producto del escalar modProyectado por el vector direccion
            fViscosidad = viscosidad * vrelativa#producto del escalar viscosidad por el vector direccion
            
            fuerzaViscosidad = fuerzaPresion + fViscosidad
        fuerzaTotal = fuerzaPresion + fuerzaViscosidad
        #fuerzaTotal = fuerzaPresion - fuerzaViscosidad 
        #Si con esta no se gana estabilidad, 
        #comentadla y probar con la de la linea anterior
        particula_i.setfuerzaInterna(fuerzaTotal)



def kernel(h,distancia):
    # Wij = (alpha * 315 * (h^2 - r^2)) / (64*pi*h^7)  siendo alpha 1.08*h^2
    
    alpha = (1.08 * h * h) 
    form1 = alpha * 315 * (h*h - distancia*distancia)
    form2 = 64 * math.pi * pow(h,7)
    kernel = form1/form2
    return kernel
    
#este gradiente de funcion kernel es totalmente operativo y mas simplificado que 
#el usado anteriormente
def gradKernel(h,distancia):
    alpha = 3.18
    beta  = 2.12
    gamma = 0.85
    cota = h * 0.96

    inicial = (gamma + alpha)
    inicial = 2.0*(inicial - 2.0*beta)
    inicial = inicial / cota

    segundo = 2.0*((beta-alpha)/cota)
    segundo = segundo - ((0.5 * inicial)*cota)
        
    cuadratico = inicial * (distancia * distancia)
    lineal = segundo * distancia
    Wij = cuadratico + lineal
    Wij = Wij + alpha
    return Wij


