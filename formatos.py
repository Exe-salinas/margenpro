"""Funciones para dar formato a los valores monetarios."""

def formatear_moneda(importe):
    
    """Convierte un importe al formato monetario argentino."""

    resultado = f"{abs(importe):,.2f}"
    resultado = resultado.replace(",", "x")
    resultado = resultado.replace(".",",")
    resultado = resultado.replace("x",".")
    
    if importe < 0:
        return f"-$ {resultado}"
    
    return f"$ {resultado}"
            