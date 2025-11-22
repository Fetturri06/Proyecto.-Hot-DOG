from api import Archivo
from archivo_json import ArchivoCargado
from datos_actualizados import Datos_Actualizados

class Datos:
    def __init__(self, url: str, local_path: str):
        self.descargado = Archivo(url, local_path)
        self.cargado = ArchivoCargado(local_path)
        self.actualizado = Datos_Actualizados(local_path)

    def iniciar(self):
        self.descargado.descargar()
        return self.cargado.cargar_json()
    
    def actualizar(self, nuevo: dict):
        self.actualizado.agregar_info(nuevo)