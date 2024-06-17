from particula import *

class SistemaParticulas:

    def __init__(self):
        self.sistemaParticulas = []
        self.masa = 0.0
        self.radioParticula = 0.0

    def agregaParticula(self,particula):
        self.sistemaParticulas.append(particula)
        
    def agregaSistemaParticulas(self, nuevoSistemaParticulas):
        numSubSistema = nuevoSistemaParticulas.getNumeroParticulas()
        for i in range(numSubSistema):
            self.sistemaParticulas.append(nuevoSistemaParticulas.getParticula(i))
        

    def setMasaParticula(self, masa):
        self.masa = masa


    def getParticula(self,indice):
        return self.sistemaParticulas[indice]
    
    def getIndiceParticula(self, particula):
        return self.sistemaParticulas.index(particula)
      
    def getNumeroParticulas(self):
        return len(self.sistemaParticulas)
    
    def getMasaParticula(self):
        return self.masa
    
    def getVecinos(self):
        return self.sistemaParticulas
        
