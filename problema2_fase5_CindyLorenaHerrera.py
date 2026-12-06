def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral_precio):
    # Aplica 15% de descuento (multiplicar por 0.85) solo si coincide la categoría
    # y el precio base es mayor al umbral definido.
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        return round(precio_base * 0.85, 2)
    return round(precio_base, 2)


def mostrar_reporte_menu(menu, categoria_objetivo, umbral_precio):
    print(f"\nPromoción: 15% de descuento en '{categoria_objetivo}' con precio base > ${umbral_precio:,.0f}\n")
    print(f"{'Producto':<25} {'Categoría':<16} {'Precio base':>14} {'Precio final':>14}")
    print("-" * 73)

    for producto, categoria, precio_base in menu:
        precio_final = calcular_precio_final(
            precio_base, categoria, categoria_objetivo, umbral_precio
        )
        print(f"{producto:<25} {categoria:<16} ${precio_base:>13,.2f} ${precio_final:>13,.2f}")


def main():
    # Matriz: [Nombre del producto, Categoría, Precio base]
    menu = [
        ["Hamburguesa Clásica", "Platos Fuertes", 24000],
        ["Perro Caliente Especial", "Platos Fuertes", 16000],
        ["Limonada de Coco", "Bebidas", 9500],
        ["Jugo Natural en Agua", "Bebidas", 7000],
        ["Brownie con Helado", "Postres", 14500],
        ["Papas en Cascos", "Entradas", 11000],
    ]

    categoria_objetivo = "Platos Fuertes"
    umbral_precio = 18000

    mostrar_reporte_menu(menu, categoria_objetivo, umbral_precio)


if __name__ == "__main__":
    main()