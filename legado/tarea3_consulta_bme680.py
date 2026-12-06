"""
Consulta segura del mapa de registros del sensor BME680 (Escenario 1).
Curso: Lenguajes Interpretados (202037696) - Tarea 3
Autora: Yuly Vanessa Arenas Romero
"""
# Diccionario anidado corregido: una clave única por dirección hexadecimal
mapa_bme680 = {
    "0x60": {
        "nombre": "FILTER_CONFIG",
        "descripcion": "Configuración de Filtro",
        "status": True,
        "calib_val": 12,
        "limit": 100,
    },
    "0x61": {
        "nombre": "GAS_CONTROL",
        "descripcion": "Control de Gas",
        "status": True,
        "calib_val": 55,
        "limit": 200,
    },
    "0x62": {
        "nombre": "HUMIDITY_DATA",
        "descripcion": "Datos de Humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90,
    },
}
MAX_INTENTOS = 5  # control numérico del ciclo de consultas
MAX_REGISTROS = len(mapa_bme680)  # tope del ciclo de búsqueda por nombre


def normalizar_direccion(texto):
    """Convierte '0x61', '0X61' o '61' a la clave '0x61'. Devuelve None si no es hexadecimal."""
    texto = texto.strip().lower()
    if texto.startswith("0x"):
        texto = texto[2:]
    try:
        valor = int(texto, 16)
    except ValueError:
        return None
    if not 0x00 <= valor <= 0xFF:  # el mapa del sensor usa direcciones de 8 bits
        return None
    return f"0x{valor:02x}"


def buscar_por_nombre(nombre):
    """Busca la dirección de un registro por su nombre, con un ciclo acotado."""
    nombre = nombre.strip().upper()
    for contador, (direccion, datos) in enumerate(mapa_bme680.items(), start=1):
        if contador > MAX_REGISTROS:  # evita recorridos fuera del tamaño del mapa
            break
        if datos.get("nombre", "").upper() == nombre:
            return direccion
    return None


def mostrar_registro(direccion):
    registro = mapa_bme680.get(direccion)  # acceso seguro: None si no existe
    if registro is None:
        print(f" [ERROR] La dirección {direccion} no existe en el mapa del BME680.")
        return False
    estado = "ACTIVO" if registro.get("status") else "INACTIVO"
    print(f" Registro : {direccion} ({registro.get('nombre', 'N/D')})")
    print(f" Descripción : {registro.get('descripcion', 'N/D')}")
    print(f" Estado : {estado}")
    print(f" Calibración : {registro.get('calib_val', 'N/D')}")
    print(f" Límite : {registro.get('limit', 'N/D')}")
    margen = registro.get("limit", 0) - registro.get("calib_val", 0)
    print(f" Margen : {margen} unidades por debajo del límite")
    return True


def main():
    print("=" * 52)
    print(" CONSULTA DE REGISTROS - SENSOR BME680 (I2C)")
    print("=" * 52)
    print("Registros disponibles:", ", ".join(
        f"{d} ({r.get('nombre')})" for d, r in mapa_bme680.items()))
    intentos = 0
    while intentos < MAX_INTENTOS:
        intentos += 1
        try:
            entrada = input(f"\n[{intentos}/{MAX_INTENTOS}] Dirección hex o nombre (salir para terminar): ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if entrada.lower() == "salir":
            break
        if not entrada:
            print(" [ERROR] Entrada vacía.")
            continue
        direccion = normalizar_direccion(entrada)
        if direccion is None or direccion not in mapa_bme680:
            por_nombre = buscar_por_nombre(entrada)
            if por_nombre is not None:
                direccion = por_nombre
        if direccion is None:
            print(f" [ERROR] '{entrada}' no es una dirección hexadecimal válida ni un nombre de registro.")
            continue
        mostrar_registro(direccion)
    else:
        print(f"\nSe alcanzó el máximo de {MAX_INTENTOS} consultas. Fin del programa.")
        return
    print("\nPrograma finalizado por el usuario.")


if __name__ == "__main__":
    main()
