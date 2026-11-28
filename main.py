import sys 
from pathlib import Path
from red_init import construirred
from red_monterrey.estacion import Estacion
from red_monterrey.red import Red
from red_monterrey.heuristica import Heuristica
from a_estrella import a_estrella
from PySide6.QtWidgets import (QApplication, QComboBox, QPushButton, QTextEdit)
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import (QFile, QObject)

app = QApplication(sys.argv)
# cargamos interfaz
ruta_mapa = Path(__file__).resolve().parent / "metro.ui"
fich = QFile(str(ruta_mapa))
if not fich.open(QFile.ReadOnly):
    raise RuntimeError("No se pudo abrir fichero")
ventana = QUiLoader().load(fich)
fich.close()
#cargamos estaciones

estaciones = {
    "boton_Talleres": "TALLERES",
    "boton_SanBernabe": "SAN BERNABÉ",
    "boton_UnidadModelo": "UNIDAD MODELO",
    "boton_Aztlan": "AZTLÁN",
    "boton_Penitenciaria": "PENITENCIARÍA",
    "boton_AlfonsoReyes": "ALFONSO REYES",
    "boton_Mitras": "MITRAS",
    "boton_SimonBolivar": "SIMÓN BOLÍVAR",
    "boton_Hospital": "HOSPITAL",
    "boton_Edison": "EDISON",
    "boton_Central": "CENTRAL",
    "boton_Cuauhtemoc": "CUAUHTÉMOC",
    "boton_DelGolfo": "DEL GOLFO",
    "boton_FelixUGomez": "FÉLIX U. GÓMEZ",
    "boton_YGriega": "Y GRIEGA",
    "boton_ParqueFundidora": "PARQUE FUNDIDORA",
    "boton_EloyCavazos": "ELOY CAVAZOS",
    "boton_LerdoDeTejeda": "LERDO DE TEJEDA",
    "boton_Exposicion": "EXPOSICIÓN",
    "boton_Sendero": "SENDERO",
    "boton_SantiagoTapia": "SANTIAGO TAPIA",
    "boton_SanNicolas": "SAN NICOLÁS",
    "boton_Anahuac": "ANÁHUAC",
    "boton_Universidad": "UNIVERSIDAD",
    "boton_NinosHeroes": "NIÑOS HÉROES",
    "boton_Regina": "REGINA",
    "boton_GralAnaya": "GENERAL ANAYA",
    "boton_Alameda": "ALAMEDA",
    "boton_Fundadores": "FUNDADORES",
    "boton_PadreMier": "PADRE MIER",
    "boton_GralIZaragoza": "GENERAL I. ZARAGOZA",
    "boton_SantaLucia": "SANTA LUCÍA",
    "boton_ColObrera": "COLONIA OBRERA",
    "boton_Metalurgicos": "METALÚRGICOS",
    "boton_ColModerna": "COLONIA MODERNA",
    "boton_RuizCortines": "RUIZ CORTINES",
    "boton_LosAngeles": "LOS ÁNGELES",
    "boton_HospitalMetropolitano": "HOSPITAL METROPOLITANO"
}

#conectamos componentes
boton_calcular = ventana.findChild(QPushButton, "boton_Calcular")
boton_limpiar = ventana.findChild( QPushButton, "boton_Limpiar")
est_origen = ventana.findChild(QComboBox, "est_Origen")
est_destino = ventana.findChild(QComboBox, "est_Destino")
result = ventana.findChild(QTextEdit, "txt_Resultado")

def calcular_ruta():
    if (est_origen.currentIndex() == 0 or est_destino.currentIndex() == 0):
        result.setPlainText("Selecciona origen y destino.")
        return
    origen = est_origen.currentText()
    destino = est_destino.currentText()
    if (origen == destino):
        result.setPlainText("Coincide el destino con el origen")
        return
    o = Estacion(origen)
    d = Estacion(destino)
    ruta, tiempo = a_estrella(o, d, red, h)
    result.setPlainText(f"Origen: {origen}\n"   f"Destino: {destino}\n\n"
        f"Ruta: {' -> '.join(str(e) for e in ruta)}\n\n"   f"Tiempo: {tiempo} minutos")
#rellenamos los botones
nombres_est = list(estaciones.values())
nombres_est.sort()
est_origen.clear()
est_destino.clear()
est_origen.addItem("Seleccionar origen")
est_origen.addItems(nombres_est)
est_destino.addItem("Seleccionar destino")
est_destino.addItems(nombres_est)

def seleccionar_estacion(est):
    if (est_origen.currentIndex() == 0):
        est_origen.setCurrentText(est)

    elif (est_destino.currentIndex() == 0):
        est_destino.setCurrentText(est)

    else:
        est_origen.setCurrentText(est)
        est_destino.setCurrentIndex(0)

class ReceptorBotones(QObject):
    def pulsar_boton(self):
        boton = self.sender() #sender permite saber que componente ha provocado una accion
        nombre_boton = boton.objectName()
        nombre_estacion = estaciones[nombre_boton]
        seleccionar_estacion(nombre_estacion)

recep = ReceptorBotones()
for nombre_boton in estaciones:
    boton = ventana.findChild(QPushButton, nombre_boton)
    if boton is not None:
        boton.clicked.connect(recep.pulsar_boton)

def limpiar():
    est_origen.setCurrentIndex(0)
    est_destino.setCurrentIndex(0)
    result.clear()
#
boton_calcular.clicked.connect(calcular_ruta)
boton_limpiar.clicked.connect(limpiar)
#iniciamos red
red = construirred()
coords_prueba = {
    Estacion(nombre): (0, 0)
    for nombre in estaciones.values()
}
h = Heuristica(coords_prueba, vel_max=1.0)


ventana.show()
sys.exit(app.exec())