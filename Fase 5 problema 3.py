# Nikol Juliana Ramirez Osorio
# 213022A
# Ingenieria de Sistemas
# Codigo fuente: Autoria propia

#Problema 3:

# Matriz con 5 artículos
# [Código, Nombre, Stock Actual, Stock Mínimo]

inventario = [
    [101, "Camisas", 199, 350],
    [102, "Pantalones", 100, 200],
    [103, "Zapatos", 150, 250],
    [104, "Sacos", 95, 300],
    [105, "Gorras", 150, 150]
]

# Módulo (funcion) para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0
    
    # Salida: lista de pedidos
print("==========================")
print("    LISTA DE PEDIDOS")
print("==========================")

for articulo in inventario:

    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad solicitada:", cantidad)
    print("--------------------------")