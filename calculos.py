    return monto_total_general
def obtener_estadisticas_clientes(nombre_archivo):
            estadisticas = {}
            whith open(nombre_archivo, 'r' ,encoding= 'utf-8') as archivo:
for linea in archivo:
    if "Data Recibida:" in linea:
        partes = linea.split("Data Recibida :")
        json_puro = partes [1].strip()
        try:
            compras = json.loads(json_puro)
            for compras in compras:
                nombre = compra["cliente"]
                monto_total_general += float(compra["monto"])
            