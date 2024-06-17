from visual import *

class Particula:

    def __init__(self, posicion, velocidad, radio, masa):
        self.particula = sphere(pos=posicion, radius = radio, color=color.red)
        self.particula.pos = posicion
        self.particula.velocity = velocidad 
        self.particula.radius = radio
        self.vecinas = []
        self.fuerzaInterna = vector(0.0,0.0,0.0)
        self.colision = False
        self.masa = masa
        self.densidad = 0.0

    #Metodos modificadores.
    #------------------

    def setPosicion(self, nPosicion):
        self.particula.pos = nPosicion
		
    def setVelocidad(self, nVelocidad):
        self.particula.velocity = nVelocidad

    def setColor(self, nColor):
        self.particula.color = nColor 
        
    def setRadio(self, nRadio):
        self.particula.radius = nRadio
        
    def setVecinos(self,arrayVecinas):
        #no se pone particula pq es un atrib propio de la particula no de la particula en si
        self.vecinas = arrayVecinas
    
    def setfuerzaInterna(self,nuevafuerzaInterna):
        self.fuerzaInterna = nuevafuerzaInterna

    def setColision(self,estado):
        self.colision = estado

    def setMasa(self,masa):
        self.masa = masa

    def setDensidad(self,densidad):
        self.densidad = densidad
    
        
    #Metodos consultores.
    #------------------
        
    def getVelocidad(self):
        return self.particula.velocity  

    def getPosicion(self):
        return self.particula.pos
    
    def getColor(self):
        return self.particula.color
    
    def getRadio(self):
        return self.particula.radius
    
    def getVecinos(self):
        return self.vecinas
    
    def getfuerzaInterna(self):
        return self.fuerzaInterna
    
    def getColision(self):
        return self.colision
    
    def getMasa(self):
        return self.masa
    
    def getDensidad(self):
        return self.densidad
    
    
    #------------------

        
		

