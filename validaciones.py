"""Funciones de validación de datos ingresados por el usuario."""

import math
from colorama import Fore


def validar_numero(mensaje, minimo=None, maximo=None):
    """Solicita un número y verifica que respete los límites establecidos."""
    while True:
        try:
            numero = float(input(mensaje))

            if not math.isfinite(numero):
                print(Fore.RED + "Error: Debes ingresar un número finito")
                continue

            if minimo is not None and numero < minimo:
                print(Fore.RED + f"Error: El número debe ser mayor o igual a {minimo}")
                continue

            if maximo is not None and numero > maximo:
                print(Fore.RED + f"Error: El número debe ser menor o igual a {maximo}")
                continue

            return numero

        except ValueError:
            print(Fore.RED + "Error: Debes ingresar un número válido")