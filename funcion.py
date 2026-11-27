def con_descuento(precio: float, descuento: int) -> float:
    """Aplica un descuento porcentual (0-100)."""
    return round(precio * (100 - descuento) / 100, 2)
print(con_descuento(50.0, 20))