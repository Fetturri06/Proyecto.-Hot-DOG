import json

class ArchivoCargado:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def cargar_json(self):
        try:
            with open(self.file_path, "r") as file:
                datos = json.load(file)
                return datos
        except (FileNotFoundError, json.JSONDecodeError) as error:
            print(f"Error al cargar los datos: {error}")
            return None