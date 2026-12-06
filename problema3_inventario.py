# Universidad Nacional Abierta y a Distancia (UNAD)
# Curso: Fundamentos de Programación (213022) - Grupo: 213022_510
# Estudiante: Yeiny Alejandra Suárez Rodríguez
# Fase 5 - Evaluación Final POA - Problema 3: Reabastecimiento de inventario


# 1. Función que calcula la cantidad exacta a pedir para un artículo
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


# 2. Función que recorre la matriz y muestra el reporte de reabastecimiento
def mostrar_reporte(inventario):
    print("=== INFORME DE REABASTECIMIENTO DE INVENTARIO ===\n")

    total_articulos_pedir = 0
    total_unidades_pedir = 0

    # Estructura repetitiva for para recorrer cada fila de la matriz
    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        # Llamado a la función de cálculo
        cantidad_a_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        # Estructura de control para mostrar el estado y acumular totales
        if cantidad_a_pedir > 0:
            estado = "Requiere reabastecimiento"
            total_articulos_pedir = total_articulos_pedir + 1
            total_unidades_pedir = total_unidades_pedir + cantidad_a_pedir
        else:
            estado = "Stock suficiente"

        print("Artículo:", nombre, "| Código:", codigo)
        print("  Stock actual:", stock_actual, "| Stock mínimo:", stock_minimo)
        print("  Cantidad exacta a pedir:", cantidad_a_pedir, "-", estado)
        print("-" * 55)

    print("\nResumen final:")
    print("Total de artículos a reabastecer:", total_articulos_pedir)
    print("Total de unidades a solicitar:", total_unidades_pedir)


# 3. Matriz de inventario con 5 artículos
# Formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
inventario = [
    ["A01", "Teclado", 4, 10],
    ["A02", "Mouse", 15, 15],
    ["A03", "Monitor", 12, 8],
    ["A04", "Cable HDMI", 0, 20],
    ["A05", "Memoria USB", 7, 25],
]

# 4. Ejecución del programa
mostrar_reporte(inventario)
