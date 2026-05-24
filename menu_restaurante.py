# Nombre del estudiante: Ana maria giraldo 
# Grupo: 213022_689
# Programa: Ing de sistemas
# Codigo fuente: autoria propia
# Definición de la matriz: [Nombre, Categoría, Precio Base]
# # =============================================================================
# Fase 5 - Evaluación Final POA
# Problema 2: Gestión de Precios y Promociones del Menú de un Restaurante
# =============================================================================

def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    """
    Módulo (función) que calcula el precio final de un producto.
    Aplica un 15% de descuento si pertenece a la categoría objetivo
    y su precio base es estrictamente mayor al umbral definido.
    """
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    # Lógica de Negocio: 15% de descuento bajo condiciones
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base  # Se mantiene el precio base
        
    return precio_final


def ordenar_y_mostrar_menu():
    # 1. Matriz: Inicialización con 6 productos de diversas categorías
    # Estructura: [Nombre del Producto, Categoría, Precio Base]
    menu = [
        ["Hamburguesa Angus", "Comida Rápida", 15000],
        ["Pizza Familiar", "Comida Rápida", 25000],
        ["Limonada Cerezada", "Bebidas", 7000],
        ["Cerveza Artesanal", "Bebidas", 9500],
        ["Tres Leches", "Postres", 6000],
        ["Brownie con Helado", "Postres", 8500]
    ]
    
    # Definición de variables para la promoción (Modificables si se desea)
    categoria_promocion = "Comida Rápida"
    umbral_minimo = 16000
    
    print("=" * 65)
    print(f"   REPORTE DE MENÚ - PROMOCIÓN CATEGORÍA: '{categoria_promocion}'")
    print(f"   (Aplicable a precios mayores a: ${umbral_minimo:,})")
    print("=" * 65)
    print(f"{'Producto':<22} | {'Categoría':<15} | {'P. Base':<9} | {'P. Final':<9}")
    print("-" * 65)
    
    # 2. Salida: Iterar la matriz y mostrar los resultados aplicando el módulo
    for producto in menu:
        precio_base = producto[2]
        # Llamado al módulo de cálculo
        precio_final = calcular_precio_final(producto, categoria_promocion, umbral_minimo)
        
        # Formateo de salida para que se vea estético y ordenado
        print(f"{producto[0]:<22} | {producto[1]:<15} | ${precio_base:<8,} | ${precio_final:<8,}")
        
    print("=" * 65)

# Ejecución del programa principal
if __name__ == "__main__":
    ordenar_y_mostrar_menu()