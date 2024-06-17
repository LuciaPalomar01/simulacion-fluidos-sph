from visual import *
from particula import *
 
def detectaColisiones(particula, LimitesX, LimitesY, LimitesZ, espesor, radioEsfera, posEsfera):
    vectorNormal = vector(0.0,0.0,0.0)
    vectorNormal = detectaCaja(LimitesX, LimitesY, LimitesZ, espesor, particula)
    if particula.getColision():
        v_normal = norm(vectorNormal)
        respuestaColisionLimites(particula, v_normal, espesor)

    vectorNormal = detectaEsfera(particula, radioEsfera, posEsfera, espesor)
    if particula.getColision():
        v_normal = norm(vectorNormal)
        respuestaColisionLimites(particula, v_normal, espesor)



def detectaCaja(LimitesX, LimitesY, LimitesZ, espesor, particula):

    posicionPart = particula.getPosicion()
    LimX_inf = LimitesX[0] + espesor
    LimX_sup = LimitesX[1] - espesor

    LimY_inf = LimitesY[0] + espesor
    LimY_sup = LimitesY[1] - espesor
    
    LimZ_inf = LimitesZ[0] + espesor
    LimZ_sup = LimitesZ[1] - espesor

    normal_x = vector(1.0,0.0,0.0)
    normal_y = vector(0.0,1.0,0.0)
    normal_z = vector(0.0,0.0,1.0)
    
    v_normal = vector(0.0,0.0,0.0)

    if (posicionPart.x < LimX_inf or posicionPart.x > LimX_sup):  
        if (posicionPart.x < LimX_inf):
            v_normal = v_normal + normal_x
            particula.setColision(True)
        else:
            normal_x  = -1.0*normal_x
            v_normal = v_normal + normal_x
            particula.setColision(True)

    if (posicionPart.y < LimY_inf): 
        v_normal = v_normal + normal_y
        particula.setColision(True)

    if (posicionPart.z < LimZ_inf or posicionPart.z > LimZ_sup): 
        if (posicionPart.z < LimZ_inf):
            v_normal = v_normal + normal_z
            particula.setColision(True)
        else:
            normal_z  = -1.0*normal_z
            v_normal = v_normal + normal_z
            particula.setColision(True)

    return v_normal


def detectaEsfera(particula, radioEsfera, posEsfera, espesor):
    
    posicionPart = particula.getPosicion()
    v_normal = vector(0.0,0.0,0.0)

    # Calcular la distancia entre la posicion de la particula y el centro de la esfera
    distancia = mag(posicionPart - posEsfera)

    # Si la distancia es menor o igual al radio, hay colision
    if distancia <= radioEsfera + espesor:
        # Calcular la normal en el punto de colision
        v_normal = norm(posicionPart - posEsfera)
        particula.setColision(True)

    return v_normal




def respuestaColisionLimites(particula, v_normal, espesor):
        
    tasaRebote = 0.8
    tasaRozamiento = 0.9
    tolerancia = espesor*0.09 #0.0008 #0.01
    
    velocidad = particula.getVelocidad()
    mod_velocidad_normal = dot(velocidad,v_normal)
    v_norm_inc = mod_velocidad_normal * v_normal        

    if( mod_velocidad_normal < 0.0):
        tasaRebote = -1.0 * tasaRebote

    v_tang_inc = velocidad - v_norm_inc

    v_norm_inc = tasaRebote * v_norm_inc

    v_tang_resp = tasaRozamiento * v_tang_inc

    v_resp = v_norm_inc + v_tang_resp
    particula.setVelocidad(v_resp)

    #pos = particula.getPosicion() + tolerancia* v_normal
    pos = particula.getPosicion() + 0.0008* v_normal
    particula.setPosicion(pos)
    


