# =====================================================================
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema Seleccionado: Problema 3 - Auditoría de Inventario
# Estudiante: Diego Sebastián Celi Montoya
# =====================================================================

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Módulo (función) para determinar la cantidad exacta a pedir para un artículo.
    Lógica:
    - Si Stock Actual < Stock Mínimo -> Cantidad = Mínimo - Actual
    - Si Stock Actual >= Stock Mínimo -> Cantidad = 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

def generar_informe_pedidos(matriz_inventario):
    """
    Módulo para recorrer la matriz de inventario, invocar el cálculo
    e imprimir la lista de pedidos solicitada.
    """
    print("\n=============================================")
    print("      LISTA DE PEDIDOS - REABASTECIMIENTO    ")
    print("=============================================")
    print(f"{'ARTÍCULO':<20} | {'CANTIDAD A PEDIR':<15}")
    print("-" * 45)
    
    # Recorrer cada fila de la matriz
    for articulo in matriz_inventario:
        # Estructura: [Código, Nombre, Stock Actual, Stock Mínimo]
        nombre_articulo = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        # Calcular la cantidad exacta usando el módulo requerido
        cantidad_final = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        
        # Imprimir los resultados tabulados
        print(f"{nombre_articulo:<20} | {cantidad_final:<15}")
    print("=============================================\n")

# --- Bloque Principal de Ejecución ---
if __name__ == "__main__":
    # Matriz con 5 artículos iniciales (Datos de prueba conformes al problema)
    # Formato: [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
    inventario_productos = [
        ["ART01", "Cuadernos", 12, 20],
        ["ART02", "Bolígrafos", 45, 30],
        ["ART03", "Marcadores", 4, 15],
        ["ART04", "Borradores", 8, 8],
        ["ART05", "Reglas", 2, 10]
    ]
    
    # Ejecución del programa
    generar_informe_pedidos(inventario_productos)