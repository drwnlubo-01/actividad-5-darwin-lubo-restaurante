def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto aplicando un 15% de descuento
    si cumple con la categoría objetivo y el precio supera el umbral definido.
    
    producto: Lista con [Nombre, Categoría, Precio Base]
    categoria_objetivo: String con la categoría a la que se aplica el descuento
    umbral_precio: Número con el valor mínimo para aplicar el descuento
    """
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    precio_final = precio_base
    
    # Lógica de Negocio: 15% de descuento si cumple las condiciones
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
        
    return precio_final

def main():
    # Matriz: [Nombre del Producto, Categoría, Precio Base]
    # Se crean al menos 6 productos de diversas categorías
    menu = [
        ["Hamburguesa Sencilla", "Comida Rapida", 15000],
        ["Pizza Familiar", "Comida Rapida", 45000],
        ["Ensalada Cesar", "Saludable", 20000],
        ["Jugo Natural", "Bebida", 8000],
        ["Limonada Cereza", "Bebida", 12000],
        ["Brownie con Helado", "Postre", 15000],
        ["Combo Perro Caliente", "Comida Rapida", 25000]
    ]
    
    # Definir los parámetros de la promoción
    categoria_promocion = "Comida Rapida"
    umbral_promocion = 20000
    
    print("==========================================")
    print("      GESTIÓN DE PRECIOS DEL RESTAURANTE  ")
    print("==========================================")
    print(f" PROMOCIÓN ACTIVA: 15% de descuento en la")
    print(f" categoría '{categoria_promocion}' para")
    print(f" productos con precio base mayor a ${umbral_promocion}")
    print("==========================================\n")
    
    # Salida: Mostrar cada producto, su precio base y precio final
    for producto in menu:
        nombre = producto[0]
        precio_base = producto[2]
        
        # Llamado al módulo para calcular el precio final
        precio_final = calcular_precio_final(producto, categoria_promocion, umbral_promocion)
        
        print(f"Producto: {nombre}")
        print(f"Precio Base:  ${precio_base:,.2f}")
        print(f"Precio Final: ${precio_final:,.2f}")
        if precio_final < precio_base:
            print(f"¡Descuento aplicado! Ahorro: ${(precio_base - precio_final):,.2f}")
        print("-" * 42)

if __name__ == "__main__":
    main()
