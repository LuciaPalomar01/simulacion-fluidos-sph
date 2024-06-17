from visual import *
from particula import *
import math
pi = math.pi
import numpy as np

class Dinamica:

    def __init__(self, sistemaParticulas, h): # constructor
        self.sistemaParticulas = sistemaParticulas
        self.numeroParticulas = sistemaParticulas.getNumeroParticulas()
        self.h = h

    def CalculoDinamica(self, K, viscosisdad):
        
        self.calculoDensidadMasa()
        self.CalculoFuerzas(K,viscosisdad)
        
        
    def calculoDensidadMasa(self): #rho
        aux = self.sistemaParticulas.getNumeroParticulas()

        for i in range(aux):
            particula_i = self.sistemaParticulas.getParticula(i)
            listaVecinas = particula_i.getVecinos()
            densidad = 0.0
            
            for p in listaVecinas:
                masa = p.getMasa()
                r = particula_i.getPosicion() - p.getPosicion()
                modulo_r = mag(r)
                densidad += masa * self.funcion_kernel(modulo_r)

            particula_i.setDensidad(densidad)


    def CalculoFuerzas(self,K, viscosisdad):

        aux = self.sistemaParticulas.getNumeroParticulas()
        mu = viscosisdad

        for i in range(aux):
            particula_i = self.sistemaParticulas.getParticula(i) 
            densidad_i = particula_i.getDensidad()#
            vel_i = particula_i.getVelocidad()#
            listaVecinas = particula_i.getVecinos()

            fuerzaViscosidad = vector(0.0,0.0,0.0)
            fuerzaPresion = vector(0.0,0.0,0.0)

            sum1 = vector(0.0,0.0,0.0)
            sum2 = vector(0.0,0.0,0.0)

            for p in listaVecinas:
                r = particula_i.getPosicion() - p.getPosicion()
                densidad_j = p.getDensidad()
                masa_j = p.getMasa()
                vel_j = p.getVelocidad()
                denMax = self.maximo(densidad_i, densidad_j)
            
                gradiente = self.gradiente_kernel(r)
                r_1 = mag(r)
                laplaciano = self.laplaciano_kernel(r_1)
                

                #Gradiente de la presion
                a1 = (densidad_i + densidad_j)/2
                a2 = a1/(2*denMax)
                a3 = a2 * masa_j
                sum1 = a3 * gradiente

                fuerzaPresion += K * sum1

                #Fuerza de viscosidad
                b1 = masa_j * laplaciano
                b2 = (vel_i - vel_j)/2
                sum2 = b1 * b2
                fuerzaViscosidad += mu * sum2

                #Con las funciones separadas no me va bien, no se si es por el orden de las operaciones
                #fuerzaPresion = self.calculoGradientePresion(K,  particula_i)
                #fuerzaViscosidad = self.calculoFuezaViscosidad(r, particula_i, viscosidad)

            fuerzaTotal = fuerzaPresion + fuerzaViscosidad
            particula_i.setfuerzaInterna(fuerzaTotal)



    def calculaFuerzasInternas(self,K):
    
        #Calculamos fuerza dependiente de la distancia.
        for i in range(self.numeroParticulas):
            particula_i = self.sistemaParticulas.getParticula(i)
            listaVecinas = particula_i.getVecinos()
            numVecinas = len(listaVecinas)
            fuerzaInterna = vector(0.0,0.0,0.0)

            for j in range(numVecinas):
                #print('tengo ', numVecinas, 'vecinas')
                particula_j = listaVecinas[j] 
                vectorDistancia = particula_j.getPosicion() - particula_i.getPosicion()
                distancia_ij = mag(vectorDistancia)
                vector_ij = norm(vectorDistancia)

                fuerza = K * (distancia_ij-self.h) * vector_ij
                fuerzaInterna = fuerzaInterna + fuerza

            particula_i.setfuerzaInterna(fuerzaInterna)


##################################  SPH  ########################################

    def maximo(self, a,b):
        if a > b:
            return a
        else:
            return b
        
    def funcion_kernel(self, r): #Wij
        alpha = 1.08 * self.h * self.h
        p1 = alpha*315/(64*pi*math.pow(self.h,7))
        p2 = p1 * math.pow(self.h*self.h - r*r,3)
        return p2
    
    def gradiente_kernel(self,r): #nabla Wij
        beta = 1.768 
        p1 = beta*15/(pi*math.pow(self.h,5))
        p2 = self.h*self.h - np.dot(r, r)
        p3 = p1*p2**2
        p4 = p3 * norm(r)

        return p4
        
    def laplaciano_kernel(self,r): #nabla^2 Wij
        sigma = 31.16
        p1 = sigma*318/(7*pi*math.pow(self.h,2))
        p2 = p1 * (self.h*self.h - r*r)
        return p2


    '''
    def calculoFuezaViscosidad(self, r, particula_i, visosidad): #Fviscosidad
        mu =  0.86  
        # mu = viscosidad     
        listaVecinas = particula_i.getVecinos()
        v_i = particula_i.getVelocidad()
        sumatorio = vector(0.0,0.0,0.0)

        for p in listaVecinas:
            masa_j = p.getMasa()
            v_j = p.getVelocidad()
            LK = Dinamica.laplaciano_kernel(self,r)
            sumatorio += masa_j*((v_i-v_j)/2) * LK
            Fviscosidad += mu * sumatorio

        return Fviscosidad
    
    
    def calculoGradientePresion(self,K, particula_i):
        
        listaVecinas = particula_i.getVecinos()
        aux = self.sistemaParticulas.getNumeroParticulas()
        #print('Entro en calcular gradiente presion')

        for i in range(aux):
            densidad_i = particula_i.getDensidad()
            sumatorio = vector (0.0, 0.0, 0.0)
            
            for p in listaVecinas:
                r = particula_i.getPosicion() - p.getPosicion()
                densidad_j = p.getDensidad()
                masa_j = p.getMasa()
                iterador = masa_j * ((densidad_i + densidad_j)/2) * self.maximo(densidad_i, densidad_j) * self.gradiente_kernel(r)
                sumatorio += iterador
                Fpresion += -K * sumatorio  

        return Fpresion
    
    '''
  




  




              



                    
                    
