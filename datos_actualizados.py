import json

class Datos_Actualizados:
    def __init__(self, file_path: str):
        self.file_path = file_path
    
    def agregar_info(self, datos_nuevos: dict):
        try:
            with open(self.file_path, "r") as file:
                try:
                    data = json.load(file)
                    if not isinstance(data, list):
                        print("El archivo no contiene una lista, Se reescribira")
                        data = []
                except json.JSONDecodeError:
                    print("Archivo vacio. Se creara una nueva lista")
                    data = []
        except FileNotFoundError:
            print("Archivo no encontrado, Se creara uno nuevi")
            data= []

        data.append(datos_nuevos)
        with open (self.file_path, "w") as file:
            json.dump(data, file)
            print(f"Datos añadidos a {self.file_path}")