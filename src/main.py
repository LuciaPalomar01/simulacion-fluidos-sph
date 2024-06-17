from visual import *
from particula import *
from sistemaParticulas import *
from dinamica import *
from caja import *
from math import *
 
#-------------------
import GestorColisiones 
import IntegracionEstatica 
import vecinosHash
import vecinas
import FuenteCircular as fuente 
import dinamicaEstable 
import ExportadorBin    


#print('inicio sistema')

#Implementacion de la ventana de simulacion

scene = display(title="SPH", width=500, height=500, x=0, y=0, center = (1./2.,1./2.,1./2.), forward = (129.620536, 3.904938, 123.748005), background=(0.8,0.8,0.8) )
scene.autoscale = False

scene.forward # position
scene.center # look up
#Canvas.ejes()

#Usando la clase caja
caja = Caja()
caja.setPosicion(vector(0.15, 0, 0.9))
caja.setLongitud(10.0)
caja.setAltura(8.0)
caja.setAnchura(10.0)

caja.representaCaja(0.1)

#Se genera un objeto de colision y a ese objeto se le pasa para como parametro la caja
#----------------------------- Limites de la caja -----------------------------
#Limites de X
#Usando la clase caja
LimInfX = caja.getLimInfX()
LimSupX = caja.getLimSupX()
LimitesX = [LimInfX,LimSupX]
#Limites de Y
#Usando la clase caja
LimInfY = caja.getLimInfY()
LimSupY = caja.getLimSupY()
LimitesY = [LimInfY,LimSupY]
#Limites de Z
#Usando la clase caja
LimInfZ = caja.getLimInfZ()
LimSupZ = caja.getLimSupZ()
LimitesZ = [LimInfZ,LimSupZ]
#----------------------------- Limites de la esfera -----------------------------
radioEsfera = 1.0
posEsfera = vector(0.0,-3.0,0.0)
esfera = sphere(pos= posEsfera, radius= radioEsfera, color=color.green)




#-----------------------------
#-----GeneraParticulas--------
#-----------------------------

viscosidad=0.2
#viscosidad=0
masa = 0.1
radio = 0.04
h = 0.18 #radio dominio soportado
separacion = 1.08 * h
posicionInicial = vector(0.0,2.0, 0.0) # vector(-0.5,0.0, 0.25)
velocidadInicial = vector(0.2,-4.0,0.5)

espesor = 0.0001+radio #cota de tolerancia a la colision


#Generar fuente de particulas
numParticulasX = 10
numParticulasY = 14#10 Num de estratos para fuente circular
numParticulasZ = 10
numCapas = 8
fluido = fuente.generaCirculo(posicionInicial, masa, numCapas, separacion, velocidadInicial, radio, h)
#fluido = fuente.generaColumna(posicionInicial, masa, numParticulasX, 1, numParticulasZ, separacion, velocidadInicial, radio)
numeroParticulas = fluido.getNumeroParticulas()
miDinamica = Dinamica(fluido,h)

#----------------------------------------------------------

#Calcular fuerza externa, en este caso solo hay gravedad
aceleracion = vector(0.0,-9.81, 0.0)
fuerzaExterna = vector(masa*aceleracion.x,    masa*aceleracion.y,    masa*aceleracion.z) 

#--------------------------------------------------------------
#Variables para el bucle de simulacion.

K = 50
pasoTiempo = 0.005
cont = 0
Frame = 0
contAux = 0
num_estrato = 1
aux =0


#Hasta aqui la inicializacion
#parte iterativa del bucle de simulacion

numeroParticulas = fluido.getNumeroParticulas()

while True:
    rate(100)
    #Generar fuente de columna cuadrada por capas cada 0.04595/pasotiempo iteraciones
    if cont % ceil(0.04595/pasoTiempo) == 0.0 and num_estrato < (numParticulasY + 1):
        
        #Como la primera capa se genera fuera del bucle, para generar la 2 hago otro if que compruebe el espacio entre capas
        if cont > cont% ceil(0.04595/pasoTiempo):

            #Para que las capas se generen en otra posicion
            if aux == 0:
                posicionInicial += vector(separacion/2, 0.0, 0.25)
                aux = 1
            else:
                posicionInicial -= vector(separacion/2, 0.0, 0.25)
                aux = 0
        NuevoFluido = fuente.generaCirculo(posicionInicial, masa, numCapas, separacion, velocidadInicial, radio, h)
        #NuevoFluido = fuente.generaColumna(posicionInicial, masa, numParticulasX, 1, numParticulasZ, separacion, velocidadInicial, radio)
        fluido.agregaSistemaParticulas(NuevoFluido)
        numeroParticulas = fluido.getNumeroParticulas()
        miDinamica = Dinamica(fluido,h)
        num_estrato += 1
    

    #Calculo de vecinas       
    vecinosHash.calculaVecinosHash(fluido,h) #Hash
    #vecinas.calculaVecinas(fluido, h) # Bruto

    #Dinamica
    #miDinamica.CalculoDinamica(K, viscosidad) # SPH
    dinamicaEstable.calculaFuerzas(fluido, h, K, viscosidad) #SPH estable

    
    for i in range(numeroParticulas):
        particula_i = fluido.getParticula(i)
        GestorColisiones.detectaColisiones(particula_i, LimitesX, LimitesY, LimitesZ, espesor, radioEsfera, posEsfera)

   
        if particula_i.getColision():
            particula_i.setColision(False)

        else:
            posicion_i = particula_i.getPosicion()
            velocidad_i = particula_i.getVelocidad()
            fuerzaInterna = particula_i.getfuerzaInterna()

            fuerza = fuerzaInterna + fuerzaExterna
            aceleracion = fuerza/masa
            nDinamica = IntegracionEstatica.MetodoEuler(posicion_i,velocidad_i,aceleracion,pasoTiempo)
            particula_i.setPosicion(nDinamica[0])
            particula_i.setVelocidad(nDinamica[1])
        
    
    #Exportar a binario
    ''' '''
    if(cont%30 == 0.0): 
      ExportadorBin.exportar('archivosBIN/Frame_', contAux, fluido, radio)
      contAux+=1
   
    cont += 1
     






    
