from .conexion import Conexion
from .estacion import Estacion

# Archivo: red.py
# Grupo 117: Santiago Perez Dos Anjos (Coordinador)
#            Laura Maria Perez Nuñez
#            Douae Imaalitan
#            Samuel Muñoz-Guerra Gomez
#            Gonzalo Aroca Alvarez-Palencia
#            Daniela Arango Montes
# Contiene la clase Red. Recibe todas las estaciones y las distintas conexiones que hay, asi como los trasbordos

class Red:
    def __init__(self): # Se crea un conjunto de estaciones, y dos diccionarios para las conexiones y trasbordos
        self.estaciones = set()
        self.conexiones = {}
        self.trasbordos = {}

    # Funcion añadir estacion. Se añade una nueva estacion a la red
    def agregarEstacion(self, estacion):
        self.estaciones.add(estacion)
        
        #Case: si la estacion no tiene conexiones, inicializamos su conjunto de conexiones
        if estacion not in self.conexiones: 
            self.conexiones[estacion] = set()

    # Funcion añadir conexion. Añade una nueva conexion entre dos estaciones, y su tiempo
    def agregarConexion(self, est1 : Estacion, est2 : Estacion, linea : str, tiempo : float):
        if not isinstance(tiempo, (int,float)) or tiempo <= 0:
            raise ValueError(f"Tiempo suministrado debe ser positivo, no {tiempo}")
            
        # Se agregan las nuevas estaciones
        self.agregarEstacion(est1)
        self.agregarEstacion(est2)

        # Se agregan las conexiones en ambos sentidos
        self.conexiones[est1].add(Conexion(est1, est2, linea, tiempo))
        self.conexiones[est2].add(Conexion(est2, est1, linea, tiempo))

    # Funcion añadir trasbordo. Se añade el tiempo de cambiar de linea
    def agregarTrasbordo(self, estacion, linea1, linea2, tiempo):
        self.trasbordos[(estacion, linea1, linea2)] = tiempo
        self.trasbordos[(estacion, linea2, linea1)] = tiempo
