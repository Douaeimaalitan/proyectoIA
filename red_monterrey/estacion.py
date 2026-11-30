# Archivo: estacion.py
# Grupo 117: Santiago Perez Dos Anjos (Coordinador)
#            Laura Maria Perez Nuñez
#            Douae Imaalitan
#            Samuel Muñoz-Guerra Gomez
#            Gonzalo Aroca Alvarez-Palencia
#            Daniela Arango Montes
# Contiene la clase Estacion. Contiene su propio nombre.

class Estacion:
    def __init__(self, nombre : str): # Recibe el nombre de la estacion
        self.nombre = nombre

    def __eq__(self, otro): # Funcion equals: se comparan los nombres
        return isinstance(otro, Estacion) and self.nombre == otro.nombre

    def __hash__(self): # Funcion hash: utilizado para los diccionarios y sets
        return hash(self.nombre)

    def __str__(self): # Funcion str: imprime el string del nombre
        return self.nombre
