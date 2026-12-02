import sys 
from pathlib import Path
from red_init import construirred
from red_monterrey.estacion import Estacion
from red_monterrey.red import Red
from red_monterrey.heuristica import Heuristica, calcular_vel_max
from coordenadas import COORDENADAS
from a_estrella import a_estrella
from PySide6.QtWidgets import (QApplication, QComboBox, QPushButton, QTextEdit)
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import (QFile, QObject)

# Archivo: main.py
# Grupo 117: Santiago Perez Dos Anjos (Coordinador)
#            Laura Maria Perez Nuñez
#            Douae Imaalitan
#            Samuel Muñoz-Guerra Gomez
#            Gonzalo Aroca Alvarez-Palencia
#            Daniela Arango Montes
# Prueba principal. Carga los botones de la interfaz, se configura la misma, y se hace la prueba

app = QApplication(sys.argv)

# Cargamos la interfaz, que en nuestro caso, se llama metro.ui
ruta_mapa = Path(__file__).resolve().parent / "metro.ui"
fich = QFile(str(ruta_mapa))

# Si el fichero no se encuentra, es un error
if not fich.open(QFile.ReadOnly): 
    raise RuntimeError("No se pudo abrir fichero")
ventana = QUiLoader().load(fich)
fich.close()

# Diccionario de botones asociados a una estacion
estaciones = {
    "boton_Talleres" : "TALLERES",
    "boton_SanBernabe" : "SAN BERNABÉ",
    "boton_UnidadModelo" : "UNIDAD MODELO",
    "boton_Aztlan" : "AZTLÁN",
    "boton_Penitenciaria" : "PENITENCIARÍA",
    "boton_AlfonsoReyes" : "ALFONSO REYES",
    "boton_Mitras" : "MITRAS",
    "boton_SimonBolivar" : "SIMÓN BOLÍVAR",
    "boton_Hospital" : "HOSPITAL",
    "boton_Edison" : "EDISON",
    "boton_Central" : "CENTRAL",
    "boton_Cuauhtemoc" : "CUAUHTÉMOC",
    "boton_DelGolfo" : "DEL GOLFO",
    "boton_FelixUGomez" : "FÉLIX U. GÓMEZ",
    "boton_YGriega" : "Y GRIEGA",
    "boton_ParqueFundidora" : "PARQUE FUNDIDORA",
    "boton_EloyCavazos" : "ELOY CAVAZOS",
    "boton_LerdoDeTejeda" : "LERDO DE TEJEDA",
    "boton_Exposicion" : "EXPOSICIÓN",
    "boton_Sendero" : "SENDERO",
    "boton_SantiagoTapia" : "SANTIAGO TAPIA",
    "boton_SanNicolas" : "SAN NICOLÁS",
    "boton_Anahuac" : "ANÁHUAC",
    "boton_Universidad" : "UNIVERSIDAD",
    "boton_NinosHeroes" : "NIÑOS HÉROES",
    "boton_Regina" : "REGINA",
    "boton_GralAnaya" : "GENERAL ANAYA",
    "boton_Alameda" : "ALAMEDA",
    "boton_Fundadores" : "FUNDADORES",
    "boton_PadreMier" : "PADRE MIER",
    "boton_GralIZaragoza" : "GENERAL I. ZARAGOZA",
    "boton_SantaLucia" : "SANTA LUCÍA",
    "boton_ColObrera" : "COLONIA OBRERA",
    "boton_Metalurgicos" : "METALÚRGICOS",
    "boton_ColModerna" : "COLONIA MODERNA",
    "boton_RuizCortines" : "RUIZ CORTINES",
    "boton_LosAngeles" : "LOS ÁNGELES",
    "boton_HospitalMetropolitano" : "HOSPITAL METROPOLITANO"
}

# Conectamos componentes de los botones
boton_calcular = ventana.findChild(QPushButton, "boton_Calcular")
boton_limpiar = ventana.findChild(QPushButton, "boton_Limpiar")
est_origen = ventana.findChild(QComboBox, "est_Origen")
est_destino = ventana.findChild(QComboBox, "est_Destino")
combo_criterio = ventana.findChild(QComboBox,"boton_Criterio")
result = ventana.findChild(QTextEdit, "txt_Resultado")

# Funcion calcular la ruta. Se ejecuta el algoritmo A*
def calcular_ruta():
    # Si no se ha seleccionado el origen o el destino, se reinicia
    if (est_origen.currentIndex() == 0 or est_destino.currentIndex() == 0):
        result.setPlainText("Selecciona origen y destino.")
        return
    origen = est_origen.currentText()
    destino = est_destino.currentText()
    
    # Si el origen y el destino son el mismo, se muestra por pantalla
    if (origen == destino):
        result.setPlainText("Coincide el destino con el origen.")
        return
    o = Estacion(origen.upper())
    d = Estacion(destino.upper())
    
    # Si no se cumple ninguna de las dos, ponemos las variables
    
    # Si se ha seleccionado menos transbordos, se realiza el calculo de la penalizacion y del numero de trasbordos
    if combo_criterio.currentText() == "Menos transbordos":
        ruta,coste = a_estrella(o, d, red_transbordos, h)
        num_transb = int(coste // PENALIZACION)
        tiempo = coste - num_transb * (PENALIZACION - TIEMPO_TRANSBORDO)
        
    # Si no es asi, el tiempo menor por defecto
    else:
        ruta, tiempo = a_estrella(o, d, red, h)
        num_transb = None
        
    # Si no existe la ruta, se avisa
    if ruta is None:
        result.setPlainText("No hay ruta entre esas estaciones.")
        return
    
    # Se muestra el resultado obtenido
    texto_result= (f"Origen: {origen}\nDestino: {destino}\n\n" f"Ruta: {' -> '.join(str(estacion).title() for estacion in ruta)}\n\n" f"Tiempo: {tiempo} minutos.\n")
    
    # Si se uso la version de menos trasbordos, se añade el numero al texto
    if num_transb is not None:
        texto_result += f"Transbordos: {num_transb}"
    result.setPlainText(texto_result)
    
# Rellenamos los botones para cada estacion
nombres_est = [n.title() for n in estaciones.values()]
nombres_est.sort()

est_origen.clear()
est_destino.clear()

est_origen.addItem("Seleccionar origen")
est_origen.addItems(nombres_est)

est_destino.addItem("Seleccionar destino")
est_destino.addItems(nombres_est)

# Funcion seleccionar estacion. Selecciona la estacion pedida en la lista de la interfaz
def seleccionar_estacion(est):
    if (est_origen.currentIndex() == 0):
        est_origen.setCurrentText(est)

    elif (est_destino.currentIndex() == 0):
        est_destino.setCurrentText(est)

    else:
        est_origen.setCurrentText(est)
        est_destino.setCurrentIndex(0)

# Clase ReceptorBotones. Permite configurar la accion de botones con sender
class ReceptorBotones(QObject):
    def pulsar_boton(self):
        boton = self.sender() # Sender permite saber que componente ha provocado una accion
        nombre_boton = boton.objectName()
        nombre_estacion = estaciones[nombre_boton]
        seleccionar_estacion(nombre_estacion.title())

# Configuramos el receptor 
recep = ReceptorBotones()
for nombre_boton in estaciones:
    boton = ventana.findChild(QPushButton, nombre_boton)
    # Case: si el boton no existe, no conectamos
    if boton is not None:
        boton.clicked.connect(recep.pulsar_boton)

# Funcion limpiar. Reinicia al estado predeterminado
def limpiar():
    est_origen.setCurrentIndex(0)
    est_destino.setCurrentIndex(0)
    result.clear()

boton_calcular.clicked.connect(calcular_ruta)
boton_limpiar.clicked.connect(limpiar)

# Inicializamos redes
TIEMPO_TRANSBORDO = 2 # Tiempo promedio de trasbordo
PENALIZACION = 1000 # Tiempo puesto para calcular el numero de trasbordos

# Dos redes: una para el menor tiempo general, y otra para menos trasbordos
red = construirred(TIEMPO_TRANSBORDO)
red_transbordos = construirred(PENALIZACION)

# La heuristica de la red
h = Heuristica(COORDENADAS, calcular_vel_max(red, COORDENADAS))

# Mostramos la ventana de la interfaz
ventana.show()
sys.exit(app.exec())
