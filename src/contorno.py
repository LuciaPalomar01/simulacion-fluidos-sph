from visual import *

class Contorno(object):

    def __init__(self):
        self.posicion = vector(0.0, 0.0, 0.0)
        
        
###########################################
###########Metodos Consultores#############
###########################################    
    
    def setPosicion(self, nPosicion):
        self.posicion = nPosicion
    
    

###########################################
##########Metodos Modificadores############
###########################################

    def getPosicion(self):
        return self.posicion

