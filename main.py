
"""Versión de terminal de la calculadora de precios MargenPro."""

# 1. Librerías externas (instaladas mediante pip)
from colorama import Fore, init

# 2. Módulos propios del proyecto
from calculos import (
    calcular_descuento,
    calcular_ganancia,
    calcular_precio_venta,
    calcular_valor_descuento
)
from formatos import formatear_moneda
from validaciones import validar_numero


def opcion_precio_venta():
    """Calcula y muestra el precio de venta y la ganancia por unidad."""

    print("-" * 40)
    print(Fore.CYAN + "CALCULADORA DE PRECIO DE VENTA")
    print(
        Fore.LIGHTWHITE_EX
        + "Ingresá el costo de tu producto y cuánto querés ganar."
    )
    print("-" * 40)

    # Entrada y validación de datos
    costo_producto = validar_numero(
        "Costo del producto (ARS): $ ",
        minimo=0.01
    )

    margen_ganancia = validar_numero(
        "Margen de ganancia (%): ",
        minimo=0
    )

    while margen_ganancia >= 100:
        print(Fore.RED + "Error: el margen debe ser menor al 100%")

        margen_ganancia = validar_numero(
            "Margen de ganancia (%): ",
            minimo=0
        )

    # Cálculos
    precio_venta = calcular_precio_venta(
        costo_producto,
        margen_ganancia
    )

    ganancia_unidad = calcular_ganancia(
        precio_venta,
        costo_producto
    )

    # Presentación de resultados
    print("\nRESULTADOS DE LA CALCULADORA")
    print("-" * 40)

    print(
        Fore.LIGHTBLUE_EX + "Precio de venta: "
        + Fore.GREEN + formatear_moneda(precio_venta)
    )

    print(
        Fore.LIGHTBLUE_EX + "Ganancia por unidad: "
        + Fore.GREEN + formatear_moneda(ganancia_unidad)
    )

    print(
        Fore.LIGHTBLUE_EX + "Margen sobre precio de venta: "
        + Fore.GREEN + f"{margen_ganancia:.2f}%\n"
    )


def opcion_descuento():
    """Calcula y muestra el precio final y el valor del descuento."""

    print("-" * 40)
    print(Fore.CYAN + "CALCULADORA DE DESCUENTOS")
    print(
        Fore.LIGHTWHITE_EX
        + "Ingresá el precio de venta y el descuento que querés aplicar."
    )
    print("-" * 40)

    # Entrada y validación de datos
    precio_venta = validar_numero(
        "Precio de venta (ARS): $ ",
        minimo=0.01
    )

    descuento = validar_numero(
        "Descuento (%): ",
        minimo=0,
        maximo=100
    )

    # Cálculos
    precio_final = calcular_descuento(
        precio_venta,
        descuento
    )

    valor_descuento = calcular_valor_descuento(
        precio_venta,
        precio_final
    )

    # Presentación de resultados
    print("\nRESULTADOS DE LA CALCULADORA")
    print("-" * 40)

    print(
        Fore.LIGHTBLUE_EX + "Precio final: "
        + Fore.GREEN + formatear_moneda(precio_final)
    )

    print(
        Fore.LIGHTBLUE_EX + "Valor del descuento: "
        + Fore.GREEN + formatear_moneda(valor_descuento)
    )

    print(
        Fore.LIGHTBLUE_EX + "Descuento aplicado: "
        + Fore.GREEN + f"{descuento:.2f}%\n"
    )


def main():
    """Gestiona el menú principal de MargenPro en la terminal."""

    init(autoreset=True)

    while True:
        print("=" * 40)
        print(Fore.CYAN + "              MARGENPRO")
        print(Fore.LIGHTWHITE_EX + "       Calculá. Aprendé. Crecé.")
        print("=" * 40)

        # Menú principal
        print("1. Precio de venta")
        print("2. Descuentos")
        print("3. Salir")

        # Validación de la opción seleccionada
        try:
            opcion = int(input("\nSeleccioná una opción: "))

        except ValueError:
            print(Fore.RED + "Error: ingresá un número del 1 al 3.\n")
            continue

        # Navegación
        if opcion == 1:
            opcion_precio_venta()

        elif opcion == 2:
            opcion_descuento()

        elif opcion == 3:
            print(Fore.CYAN + "\n¡Gracias por utilizar MargenPro!")
            print("¡Hasta pronto!")
            break

        else:
            print(Fore.RED + "Opción no válida. Elegí 1, 2 o 3.\n")


# Punto de entrada del programa
if __name__ == "__main__":
    main()
