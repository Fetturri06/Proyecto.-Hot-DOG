from menu import Menu
class Ingredientes:
    categorias = {}
    

    def __init__(self, categoria, producto, tipo):
        self.categoria = categoria
        self.producto = producto
        self.tipo = tipo
        if categoria not in Ingredientes.categorias:
            Ingredientes.categorias[categoria] = {}

        if tipo not in Ingredientes.categorias[categoria]:
            Ingredientes.categorias[categoria][tipo] = []

       
        Ingredientes.categorias[categoria][tipo].append(self.producto)


    def productos_categoria(self):
        return Ingredientes.categorias.get(self.categoria, {})
    
    def productos_tipo(self):
        return Ingredientes.categorias.get(self.categoria, {}).get(self.tipo, [])

    def agregar_producto(self):
        Ingredientes.categorias[self.categoria][self.tipo].append(self.producto)

    def eliminar_producto(self, respuesta):
        if respuesta == "si":
            Ingredientes.categorias[self.categoria][self.tipo].remove(self.producto)
            if self.producto in Menu.Hot_Dog[self.tipo]:
                del Menu.Hot_Dog[self.tipo]