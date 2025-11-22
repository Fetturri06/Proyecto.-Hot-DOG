from gestion_ingredientes import Ingredientes

class Menu(Ingredientes):
    Hot_Dog = {}  # {nombre_hotdog: {"pan":..., "salchicha":..., "toppings":[...], "salsas":[...], "acompanante":...}}

    @classmethod
    def listar_hotdogs(cls):
        return cls.Hot_Dog

    @classmethod
    def verificar_inventario(cls, nombre_hotdog):
        if nombre_hotdog not in cls.Hot_Dog:
            print("Hot dog no encontrado.")
            return False

        ingredientes = cls.Hot_Dog[nombre_hotdog]
        faltantes = []
        for grupo, items in ingredientes.items():
            if isinstance(items, list):
                for i in items:
                    if not cls._hay_stock(i):
                        faltantes.append(i)
            else:
                if not cls._hay_stock(items):
                    faltantes.append(items)

        if faltantes:
            print(f"⚠️ No hay inventario suficiente para: {faltantes}")
            return False
        return True

    @classmethod
    def agregar_hotdog(cls, nombre, pan, salchicha, toppings, salsas, acompanante=None):
        
        for ingrediente in [pan, salchicha] + toppings + salsas + ([acompanante] if acompanante else []):
            if not cls._existe_ingrediente(ingrediente):
                print(f"Ingrediente {ingrediente} no registrado. Seleccione otro o cancele.")
                return

        
        if not all(cls._hay_stock(i) for i in [pan, salchicha] + toppings + salsas):
            print("Algún ingrediente no tiene inventario suficiente.")
            return

        
        cls.Hot_Dog[nombre] = {
            "pan": pan,
            "salchicha": salchicha,
            "toppings": toppings,
            "salsas": salsas,
            "acompanante": acompanante
        }
        print(f"Hot dog '{nombre}' agregado al menú.")

    @classmethod
    def eliminar_hotdog(cls, nombre, confirmar=False):
        if nombre not in cls.Hot_Dog:
            print("Hot dog no encontrado.")
            return

        if cls.verificar_inventario(nombre):
            print("Aún hay inventario para este hot dog. ¿Desea eliminarlo de todas formas?")
            if not confirmar:
                return

        del cls.Hot_Dog[nombre]
        print(f"Hot dog '{nombre}' eliminado.")

    
    @staticmethod
    def _existe_ingrediente(ingrediente):
        for categoria in Ingredientes.categorias.values():
            for tipo in categoria.values():
                if ingrediente in tipo:
                    return True
        return False

    @staticmethod
    def _hay_stock(ingrediente):
        return Menu._existe_ingrediente(ingrediente)