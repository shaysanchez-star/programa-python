# Universidad Nacional Abierta y a Distancia
# Curso: Fundamentos de Programación
# Fase 5 Evaluación Final
# Problema 3 - Auditoría de inventario
# Estudiante: Shayna Sanchez


def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        pedido = stock_minimo - stock_actual
    else:
        pedido = 0

    return pedido


inventario = [

    ["A001","Mouse",10,20],
    ["A002","Teclado",35,25],
    ["A003","Monitor",5,12],
    ["A004","Disco duro",7,15],
    ["A005","Memoria USB",20,20]

]


print("================================")
print("REPORTE DE REABASTECIMIENTO")
print("================================")


for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(
        stock_actual,
        stock_minimo
    )

    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad)
    print("---------------------------")