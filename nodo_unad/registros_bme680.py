"""Consulta segura del mapa de registros del sensor BME680 (I2C)."""

from nodo_unad.parametros import MAX_CONSULTAS_BME680

mapa_bme680 = {
    "0x60": {
        "nombre": "FILTER_CONFIG",
        "descripcion": "Configuración de filtro",
        "status": True,
        "calib_val": 12,
        "limit": 100,
    },
    "0x61": {
        "nombre": "GAS_CONTROL",
        "descripcion": "Control de gas",
        "status": True,
        "calib_val": 55,
        "limit": 200,
    },
    "0x62": {
        "nombre": "HUMIDITY_DATA",
        "descripcion": "Datos de humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90,
    },
}

MAX_REGISTROS_BME680 = len(mapa_bme680)


def normalizar_direccion(texto):
    """Convierte '0x61', '0X61' o '61' en la clave '0x61'.

    Devuelve None si el texto no es una dirección hexadecimal de 8 bits.
    """
    texto = texto.strip().lower()
    if texto.startswith("0x"):
        texto = texto[2:]
    try:
        valor = int(texto, 16)
    except ValueError:
        return None
    if not 0x00 <= valor <= 0xFF:
        return None
    return f"0x{valor:02x}"


def buscar_por_nombre(nombre):
    """Busca la dirección de un registro por su nombre (ciclo acotado)."""
    nombre = nombre.strip().upper()
    for contador, (direccion, datos) in enumerate(mapa_bme680.items(),
                                                  start=1):
        if contador > MAX_REGISTROS_BME680:
            break
        if datos.get("nombre", "").upper() == nombre:
            return direccion
    return None


def resolver_consulta(entrada):
    """Devuelve la dirección del registro pedido por dirección o nombre."""
    direccion = normalizar_direccion(entrada)
    if direccion in mapa_bme680:
        return direccion
    return buscar_por_nombre(entrada)


def describir_registro(direccion):
    """Devuelve las líneas de texto que describen un registro."""
    registro = mapa_bme680.get(direccion)
    if registro is None:
        return [f"[ERROR] La dirección {direccion} no existe en el mapa."]
    estado = "ACTIVO" if registro.get("status") else "INACTIVO"
    margen = registro.get("limit", 0) - registro.get("calib_val", 0)
    return [
        f"Registro    : {direccion} ({registro.get('nombre', 'N/D')})",
        f"Descripción : {registro.get('descripcion', 'N/D')}",
        f"Estado      : {estado}",
        f"Calibración : {registro.get('calib_val', 'N/D')}",
        f"Límite      : {registro.get('limit', 'N/D')}",
        f"Margen      : {margen} unidades por debajo del límite",
    ]


def consultar_registros(entradas, mostrar=True):
    """Atiende una secuencia de consultas con un máximo de intentos."""
    resultados = []
    for intento, entrada in enumerate(entradas, start=1):
        if intento > MAX_CONSULTAS_BME680:
            break
        direccion = resolver_consulta(entrada)
        if direccion is None:
            lineas = [f"[ERROR] '{entrada}' no es una dirección ni un "
                      "nombre de registro válido."]
        else:
            lineas = describir_registro(direccion)
        resultados.append((entrada, direccion))
        if mostrar:
            print(f"Consulta {intento}: {entrada}")
            for linea in lineas:
                print(f"  {linea}")
    return resultados


def consultar_interactivo():
    """Pide consultas por teclado hasta 'salir' o el máximo permitido."""
    for intento in range(1, MAX_CONSULTAS_BME680 + 1):
        try:
            entrada = input(f"[{intento}/{MAX_CONSULTAS_BME680}] "
                            "Dirección hex o nombre ('salir'): ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if entrada.lower() == "salir":
            break
        if not entrada:
            print("  [ERROR] Entrada vacía.")
            continue
        consultar_registros([entrada])
