import datetime

def saludar(nombre):
    """Función para saludar a un usuario."""
    if not nombre:
        return "¡Saludos, desconocido!"
    return f"¡Saludos, {nombre}!"

def mostrar_fecha():
    """Función para mostrar la fecha actual."""
    return f"La fecha actual es: {datetime.date.today()}"

if __name__ == "__main__":
    print("--- Inicio de la aplicación ---")
    print(saludar("Usuario Final"))
    print(mostrar_fecha())
    print("--- Fin de la aplicación ---")