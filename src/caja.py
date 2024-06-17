from visual import *
from contorno import *

#class Caja(Contorno):
class Caja:
    def __init__(self): # Importante lleva 2 _ delante y 2 _ detras en el init
       # self.__init__() # Crea objeto contorno llama constructor clase padre
        self.longitud = 0.0 
        self.anchura = 0.0
        self.altura = 0.0
        self.posicion = vector(0.0, 0.0, 0.0) # No es necesario pq ya esta definido en el contorno (clase padre)
             
###########################################
###########Metodos Consultores#############
###########################################
    
    def getLongitud(self): #x
        return (self.longitud)
    
    def getAltura(self): #y
        return (self.altura)

    def getAnchura(self): #z
        return (self.anchura)
    
    
        
    #Limites de la caja
    def getLimInfX(self):
        return (self.posicion.x - 0.5 * self.longitud)

    def getLimSupX(self):
        return (self.posicion.x + 0.5 * self.longitud)  

    def getLimInfY(self):
        return (self.posicion.y - 0.5 * self.altura)

    def getLimSupY(self):
        return (self.posicion.y + 0.5 * self.altura)

    def getLimInfZ(self):
        return (self.posicion.z - 0.5 * self.anchura)

    def getLimSupZ(self):
        return (self.posicion.z + 0.5 * self.anchura)
    

    #Metodo que representa la caja
    def representaCaja(self, opacidad):
        caja = box(pos=self.posicion, length=self.longitud, height=self.altura, width=self.anchura)
        caja.opacity = opacidad


###########################################
###########Metodos Modificadores###########
###########################################
    
    def setLongitud(self, nLongitud):
        self.longitud = nLongitud

    def setAnchura(self, nAnchura):
        self.anchura = nAnchura
    
    def setAltura(self, nAltura):
        self.altura = nAltura

###########################################
###########Metodos CONTORNO###########
###########################################
    def setPosicion(self, nPosicion):
        self.posicion = nPosicion
    
    def getPosicion(self):
        return self.posicion
