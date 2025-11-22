import random
from gestion_ingredientes import Ingredientes
from inventario import Inventario
from menu import Menu
from api import Archivo
from datos_actualizados import Datos_Actualizados
from datos import Datos

PRECIOS = {
    "Simple": 3.0,
    "Queso": 3.5,
    "Completo": 4.0,
    "Veggie": 3.2
}

def setup_ingredientes_y_inventario():
    Ingredientes("Pan", "PanBlando", "pan")
    Ingredientes("Proteinas", "SalchichaClasica", "salchicha")
    Ingredientes("Proteinas", "SalchichaVeggie", "salchicha")
    Ingredientes("Toppings", "Queso", "topping")
    Ingredientes("Toppings", "Cebolla", "topping")
    Ingredientes("Toppings", "Tomate", "topping")
    Ingredientes("Salsas", "Ketchup", "salsa")
    Ingredientes("Salsas", "Mostaza", "salsa")
    Ingredientes("Acompanantes", "Papas", "acompanante")
    Inventario.inicializar()
    Inventario.stock["PanBlando"] = 100
    Inventario.stock["SalchichaClasica"] = 80
    Inventario.stock["SalchichaVeggie"] = 40
    Inventario.stock["Queso"] = 50
    Inventario.stock["Cebolla"] = 40
    Inventario.stock["Tomate"] = 30
    Inventario.stock["Ketchup"] = 60
    Inventario.stock["Mostaza"] = 60
    Inventario.stock["Papas"] = 50

def setup_menu():
    Menu.agregar_hotdog("Simple", "PanBlando", "SalchichaClasica", toppings=[], salsas=["Ketchup"])
    Menu.agregar_hotdog("Queso", "PanBlando", "SalchichaClasica", toppings=["Queso"], salsas=["Mostaza", "Ketchup"])
    Menu.agregar_hotdog("Completo", "PanBlando", "SalchichaClasica", toppings=["Queso", "Cebolla", "Tomate"], salsas=["Ketchup", "Mostaza"], acompanante="Papas")
    Menu.agregar_hotdog("Veggie", "PanBlando", "SalchichaVeggie", toppings=["Tomate", "Cebolla"], salsas=["Mostaza"])

def ingredientes_para_hotdog(hotdog_def):
    req = []
    for grupo, items in hotdog_def.items():
        if items is None:
            continue
        if isinstance(items, list):
            req.extend(items)
        else:
            req.append(items)
    return req

def puede_atender_con_inventario(hotdog_name):
    if hotdog_name not in Menu.Hot_Dog:
        return False, []
    hotdog_def = Menu.Hot_Dog[hotdog_name]
    req = ingredientes_para_hotdog(hotdog_def)
    faltantes = []
    for ing in req:
        cantidad = Inventario.stock.get(ing, 0)
        if cantidad < 1:
            faltantes.append(ing)
    return (len(faltantes) == 0, faltantes)

def consumir_ingredientes(hotdog_name):
    hotdog_def = Menu.Hot_Dog[hotdog_name]
    req = ingredientes_para_hotdog(hotdog_def)
    for ing in req:
        Inventario.stock[ing] = max(0, Inventario.stock.get(ing, 0) - 1)

def simular_dia(n_clientes=50, seed=123):
    random.seed(seed)
    ventas = []
    hotdogs_disponibles = list(Menu.Hot_Dog.keys())
    for cliente in range(1, n_clientes + 1):
        elegido = random.choice(hotdogs_disponibles)
        ok, faltantes = puede_atender_con_inventario(elegido)
        if ok:
            consumir_ingredientes(elegido)
            total = PRECIOS.get(elegido, 0.0)
            ventas.append({"cliente": cliente, "producto": elegido, "total": total, "atendido": True})
        else:
            ventas.append({"cliente": cliente, "producto": elegido, "total": 0.0, "atendido": False, "faltantes": faltantes})
    return ventas

def reporte_final(ventas):
    atendidas = sum(1 for v in ventas if v["atendido"])
    rechazadas = len(ventas) - atendidas
    ingresos = sum(v["total"] for v in ventas if v["atendido"])
    print("=== Reporte final del día ===")
    print(f"Clientes totales: {len(ventas)}")
    print(f"Ventas atendidas: {atendidas}")
    print(f"Pedidos rechazados: {rechazadas}")
    print(f"Ingresos totales: {ingresos:.2f}\n")
    print("Inventario restante (algunos items):")
    for producto, qty in Inventario.stock.items():
        print(f"- {producto}: {qty}")
    print("\nVentas detalladas (primeras 10):")
    for v in ventas[:10]:
        if v["atendido"]:
            print(f"Cliente {v['cliente']} - OK - {v['producto']} - {v['total']:.2f}")
        else:
            print(f"Cliente {v['cliente']} - RECHAZADO - {v['producto']} - faltantes: {v.get('faltantes', [])}")

if __name__ == "__main__":
    setup_ingredientes_y_inventario()
    setup_menu()
    ventas = simular_dia(n_clientes=50, seed=2025)
    reporte_final(ventas)