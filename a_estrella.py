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
    abiertos = [] # Paso 1: Cola de prioridad para guardar los estados de los nodos (estacion, linea de llegada) ordenados por f(n), h(n) y un contador
    cerrados = set() # Paso 2: Conjunto de nodos ya visitados
    g = {} # Diccionario para guardar los costes al llegar a un nodo
    padres = {} # Diccionario de nodos para construir el camino final
    hijos = {} # Diccionario de hijos de nodos para actualizar sus costes
    contador= count() # Contador de desempate de f(n) y h(n)
    inicio=(origen,None) # Estado origen (sin linea predefinida, pues todavia no sabe que conexion usar)
    g[inicio]=0 # Coste inicial
    h_inicio= h.funcionH(origen,destino) # Calculamos su heuristica

    heapq.heappush(abiertos, (h_inicio, h_inicio, next(contador), inicio)) # Se introduce f(n) = g(n) + h(n), h(n) y el contador (aumenta +1)
    while abiertos: # Paso 3: Mientras la lista siga abierta, se ejecuta. Si no, se termina
        f_actual, h_actual, _, actual = heapq.heappop(abiertos) # Paso 4: Se extrae el estado en el que estamos ahora, de abiertos
        
        if actual[0] == destino: # Paso 5: Si llegamos al final, se termina y reconstruimos el camino
            ruta = _reconstruir_camino(padres, actual)
            return ruta, g[actual] # Devolvemos el camino con el coste acumulado
        cerrados.add(actual) # Ponemos el estado en cerrados
        for conexion in red.conexiones[actual[0]]: # Paso 6: Revisamos cada uno de sus descendientes 
            # Obtenemos todas las componentes del estado
            extremo = conexion.est2
            linea = conexion.linea
            tiempo = conexion.tiempo
            vecino = (extremo, linea) # El posible nuevo estado
            peso=g[actual] + tiempo # Nuevo posible coste
            if actual[1] is not None and linea != actual[1]: # Si no es origen ni la linea de la conexion es distinta, sumamos el trasbordo
                clave= (actual[0], actual[1], linea)
                peso= peso+ red.trasbordos[clave]

            if peso < g.get(vecino, float("inf")): # Paso 7: Analizamos los costes y las listas de abiertos y cerrados: vemos si el coste es menor
                # Comprobar si el vecino estaba en cerrados para actualizar sus descendientes 
                # (luego lo quito de cerrados y por eso está tan arriba)
                estaba_en_cerrados = vecino in cerrados
                padre_anterior = padres.get(vecino)
                # Paso 7.1: Eliminar a vecino de los hijos del padre anterior (si es que estaba siquiera), ya que tiene mejor coste (se actualiza el padre
                if padre_anterior is not None and padre_anterior != actual:
                    hijos.get(padre_anterior, set()).discard(vecino)
                # Actualizamos los costes y los direccionadores al nodo padre nuevo
                g[vecino] = peso
                padres[vecino] = actual
                # Se añade como hijo a vecino siempre y si no tenia hijos actual, se crea un set vacío antes
                hijos.setdefault(actual, set()).add(vecino)
                valor_h = h.funcionH(extremo, destino)
                f = peso + valor_h

                heapq.heappush(abiertos, (f, valor_h, next(contador), vecino)) # Se vuelve a poner en abiertos (es un estado distinto, y se debe analizar otra vez)
                cerrados.discard(vecino) # Se elimina el estado que esta desactualizado
                # Paso 7.2: si el descendiente esta cerrado, se actualiza todos sus descendientes
                if estaba_en_cerrados:
                    _actualizar_descendientes(vecino, g, padres, hijos, red, abiertos, cerrados,
                                              contador,destino, h)
                # Paso 8: como es una cola de prioridad, se ordena con O(1)
                # Paso 9: se vuelve al paso 3
    return None, float("inf") # En el caso en el que no se encontro el camino: None con coste infinito

# Funcion para reconstruir el camino
def _reconstruir_camino(padres,actual):
    # Construimos la ruta
        ruta = []
        while actual is not None: # Mientras no se llego a la raiz, se ejecuta
            ruta.append(actual[0]) # Lo añadimos a la ruta
            actual= padres.get(actual) # Actualizamos el padre

        ruta.reverse() # Se invierte para tener la ruta correcta
        return ruta

# Funcion tiempo del tramo entre dos estaciones, incluyendo el tiempo de trasbordo si es necesario
def _coste_directo(padre_estado, hijo_estado, red):
    # Obtenemos las componentes de los estados
    est_p, linea_p = padre_estado
    est_h, linea_h = hijo_estado
    for conex in red.conexiones[est_p]: # Se ejecuta hasta que se alcance el nodo hijo
        if conex.est2 == est_h and conex.linea == linea_h:
            coste = conex.tiempo
            if linea_p is not None and linea_p != linea_h: # Se comprueba si hay que hacer un trasbordo
                clave = (est_p, linea_p, linea_h)
                coste += red.trasbordos[clave]
            return coste
    return float("inf")  # Si no hay conexión directa

# Funcion recorre uno a uno los descendientes de nodo_raiz y actualiza su coste si es menor que el anterior,
# y si es así, añade a los descendientes a la pila para seguir comprobando sus descendentes, así recursivamente.
def _actualizar_descendientes(nodo_raiz, g, padres, hijos, red, abiertos, cerrados,
                              contador,destino, h):
    pila = list(hijos.get(nodo_raiz, ())) # Hijos del nodo que ha cambiado el coste
    while pila: # Hasta que la pila este vacia, se ejecuta
        desc = pila.pop() # Se obtiene uno de los hijos y su padre
        padre = padres.get(desc)
        if padre is None: # Si no tiene un padre asignado, se continua
            continue
        nuevo_g = g[padre] + _coste_directo(padre, desc, red) # Actualizamos g
        if nuevo_g < g.get(desc, float("inf")): # Si el coste nuevo es mejor, se debe actualizar
            g[desc] = nuevo_g
            h_desc = h.funcionH(desc[0], destino)
            f_desc = nuevo_g + h_desc

            heapq.heappush(abiertos, (f_desc, h_desc, next(contador), desc)) # Se pone en abiertos (s ereabre el nodo actualizado)
            cerrados.discard(desc) # Se olvida del nodo que ya no sirve
            pila.extend(hijos.get(desc, ())) # Seguimos explorando descendientes (se añade los descendientes, si es que hay)
