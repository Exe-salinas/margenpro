"""Funciones de cálculo de precios, márgenes, markup y descuentos."""

def calcular_precio_venta(costo_producto, margen_ganancia):
    """Calcula el precio de venta a partir del costo y el margen deseado."""
    return costo_producto / (1 - margen_ganancia / 100)

def calcular_markup(costo, markup):
    """Calcula el precio de venta aplicando un incremento porcentual sobre el costo."""
    return costo * (1 + markup / 100)


def calcular_descuento(precio_venta, descuento):
    """Calcula el precio final después de aplicar un descuento porcentual."""
    return precio_venta * (1 - descuento / 100)

def calcular_ganancia(precio_venta, costo_producto):
    """Calcula la diferencia entre el precio de venta y el costo."""
    return precio_venta - costo_producto


def calcular_margen_real(ganancia, precio_venta):
    """Calcula el porcentaje de ganancia respecto al precio de venta."""
    return (ganancia / precio_venta) * 100


def calcular_markup_real(ganancia, costo_producto):
    """Calcula el porcentaje de ganancia respecto al costo del producto."""
    return (ganancia / costo_producto) * 100

def calcular_valor_descuento(precio_venta, precio_final):
    """Calcula el importe que ahorra el cliente al aplicar un descuento."""
    return precio_venta - precio_final
