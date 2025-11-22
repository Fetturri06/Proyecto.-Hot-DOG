import requests

class Archivo:
    def __init__(self, url: str, local_path: str):
        self.url = url
        self.local_path = local_path

    def descargar(self):
        try:
            repositorio = requests.get(self.url)
            repositorio.raise_for_status()
            with open(self.local_path, "+bw") as a:
                a.write(repositorio.content)
            print(f"Archivo descargado: {self.local_path}")
        except requests.RequestException as error:
            print(f"Error al decargar {self.url}: {error}")