import heapq
from itertools import count
from red_monterrey.estacion import Estacion
from red_monterrey.conexion import Conexion
from red_monterrey.red import Red
from red_monterrey.heuristica import Heuristica

# Archivo: a_estrella.py
# Grupo 117: Santiago Perez Dos Anjos (Coordinador)
#            Laura Maria Perez Nuñez
#            Douae Imaalitan
#            Samuel Muñoz-Guerra Gomez
#            Gonzalo Aroca Alvarez-Palencia
# Contiene el algoritmo completo de busqueda de grafos de la red de Monterrey, asi como las funciones auxiliares

# Algoritmo A*(origen, destino, red, h)
def a_estrella(origen : Estacion, destino : Estacion, red : Red, h : Heuristica):
    # Datos
    abiertos    = [] 
    cerrados    = set()
    g           = {} 
    padres      = {} 
    contador    = count()
    
    # Inicializacion
    inicio      = (origen,None)                 # Estado origen
    g[inicio]   = 0                             # Coste inicial
    h_inicio    = h.funcionH(origen,destino)    # Calculamos su heuristica

    heapq.heappush(abiertos, (h_inicio, h_inicio, next(contador), inicio))
    
    while abiertos:
        # Nodo con menor f
        f_actual, h_actual, _, actual = heapq.heappop(abiertos) 
        
        # Caso nodo actual es el destino -> Fin búsqueda -> return de camino + coste
        if actual[0] == destino: return reconstruir_camino(padres, actual), g[actual] 
        cerrados.add(actual) 
        
        for conexion in red.conexiones[actual[0]]:
            # Datos del estado
            extremo = conexion.est2
            linea   = conexion.linea
            tiempo  = conexion.tiempo
            vecino  = (extremo, linea)
            peso    = g[actual] + tiempo
            
            # Caso de transbordo -> sumamos el tiempo de transbordo al peso
            if actual[1] is not None and linea != actual[1]:
                clave   = (actual[0], actual[1], linea)
                peso    = peso + red.trasbordos[clave]
                
            # Analizamos los costes y las listas de abiertos y cerrados: vemos si el coste es menor
            if peso < g.get(vecino, float("inf")): 
                g[vecino]       = peso
                padres[vecino]  = actual
                valor_h         = h.funcionH(extremo, destino)
                f               = peso + valor_h
                
                # Se vuelve a poner en abiertos y se elimina de cerrados
                heapq.heappush(abiertos, (f, valor_h, next(contador), vecino)) 
                cerrados.discard(vecino)
                
    # Caso no se encontró camino posible -> None con coste infinito
    return None, float("inf") 

# Funcion para reconstruir el camino
def reconstruir_camino(padres,actual):
    ruta = []
    
    # Mientras no se llego a la raiz, se ejecuta
    while actual is not None: 
        ruta.append(actual[0])
        actual = padres.get(actual)
        
    # Se invierte para tener la ruta correcta
    ruta.reverse() 
    return ruta