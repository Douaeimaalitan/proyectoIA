from red_monterrey.estacion import Estacion
from math import sqrt

# Archivo: heuristica.py
# Grupo 117: Santiago Perez Dos Anjos (Coordinador)
#            Laura Maria Perez Nuñez
#            Douae Imaalitan
#            Samuel Muñoz-Guerra Gomez
#            Gonzalo Aroca Alvarez-Palencia
#            Daniela Arango Montes
# Contiene la clase Heuristica. Permite conocer la heuristica de un nodo hasta el destino. Hemos optado por la linea recta euclidea

# Funcion distancia: permite conocer la distancia entre dos puntos, conociendo sus coordenadas
def distancia(c1, c2):
    latit1, long1 = c1
    latit2, long2 = c2
    return sqrt((latit1-latit2)**2 + (long1-long2)**2) # Distancia mas corta, una linea recta

# Funcion velocidad maxima. Se escoge la velocidad maxima a la que puede ir la red (la mas alta posible entre todas las conexiones, asi se cumple que sea admisible)
def calcular_vel_max(red, coords):
    vel_max = 0
    for conexiones in red.conexiones.values(): # Recorremos cada conexion
        for c in conexiones:
            vel = distancia(coords[c.est1],coords[c.est2]) / c.tiempo # Velocidad = distancia / tiempo
            if vel > vel_max: # Actualizamos la velocidad si es mayor
                vel_max = vel
    return vel_max

class Heuristica: # Clase Heuristica: contiene la funcion h(n) que se usa en el algoritmo

    def __init__(self, coords, vel_max): # Recibe las coordenadas y la velocidad maxima de la red
        self.coords = coords 
        self.vel_max = vel_max

# Funcion heuristica, la h(n): permite conocer el tiempo que tarda entre origen y destino en linea recta usando la velocidad maxima
    def funcionH(self, origen : Estacion, destino : Estacion):
        if origen == destino:
            return 0
        return distancia(self.coords[origen],self.coords[destino]) / self.vel_max # Obtenemos el tiempo en linea recta con la maxima velocidad
