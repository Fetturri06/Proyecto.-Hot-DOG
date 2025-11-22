from gestion_ingredientes import Ingredientes

class Inventario:
    stock = {}  

    @classmethod
    def inicializar(cls):
        for categoria, tipos in Ingredientes.categorias.items():
            for tipo, productos in tipos.items():
                for producto in productos:
                    if producto not in cls.stock:
                        cls.stock[producto] = 0

    @classmethod
    def ver_inventario(cls):
        return cls.stock

    @classmethod
    def buscar_producto(cls, producto):
        if producto in cls.stock:
            return (f"{producto}: {cls.stock[producto]} unidades")
        else:
            return (f"{producto} no está registrado en ingredientes.")

    @classmethod
    def listar_categoria(cls, categoria):
        if categoria not in Ingredientes.categorias:
            return (f"La categoría {categoria} no existe.")
        
        resultado = {}
        for tipo, productos in Ingredientes.categorias[categoria].items():
            for producto in productos:
                resultado[producto] = cls.stock.get(producto, 0)
        return resultado

    @classmethod
    def actualizar_producto(cls, producto, cantidad):
        if Ingredientes.existe_ingrediente(producto):
            cls.stock[producto] = cantidad
            return (f"Inventario actualizado: {producto} → {cantidad} unidades")
        else:
            return (f"El producto {producto} no existe en la lista de ingredientes.")