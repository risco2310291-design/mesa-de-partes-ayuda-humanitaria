"""
Genera gráficos estadísticos para el proyecto Mesa de Partes Digital.
Los registros de datos_prueba.csv son completamente simulados.
Ejecución: python graficos.py
"""
import csv
import os
from collections import Counter

import matplotlib.pyplot as plt

ARCHIVO_DATOS = "datos_prueba.csv"
CARPETA_SALIDA = "graficos"

def cargar_datos():
    with open(ARCHIVO_DATOS, "r", newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))

def guardar_grafico(nombre):
    ruta = os.path.join(CARPETA_SALIDA, nombre)
    plt.tight_layout()
    plt.savefig(ruta, dpi=200, bbox_inches="tight")
    plt.close()
    print(f"Gráfico generado: {ruta}")

def generar_graficos():
    datos = cargar_datos()
    if not datos:
        print("No hay registros para graficar.")
        return

    os.makedirs(CARPETA_SALIDA, exist_ok=True)
    plt.rcParams.update({"font.size": 10})

    # 1. Cantidad de solicitudes por nivel de emergencia
    niveles = ["Baja", "Media", "Alta"]
    conteo_niveles = Counter(fila["Emergencia"] for fila in datos)
    plt.figure(figsize=(8, 5))
    plt.bar(niveles, [conteo_niveles[n] for n in niveles])
    plt.title("Solicitudes por nivel de emergencia")
    plt.xlabel("Nivel de emergencia")
    plt.ylabel("Número de solicitudes")
    guardar_grafico("solicitudes_por_emergencia.png")

    # 2. Recursos solicitados
    recursos = Counter(fila["Recurso"] for fila in datos)
    plt.figure(figsize=(8, 5))
    plt.bar(recursos.keys(), recursos.values())
    plt.title("Solicitudes por tipo de recurso")
    plt.xlabel("Recurso")
    plt.ylabel("Número de solicitudes")
    plt.xticks(rotation=15)
    guardar_grafico("solicitudes_por_recurso.png")

    # 3. Personas damnificadas por solicitud
    codigos = [fila["Codigo"] for fila in datos]
    personas = [int(fila["Damnificados"]) for fila in datos]
    plt.figure(figsize=(9, 5))
    plt.bar(codigos, personas)
    plt.title("Personas damnificadas por solicitud")
    plt.xlabel("Código de solicitud")
    plt.ylabel("Número de personas")
    guardar_grafico("damnificados_por_solicitud.png")

    # 4. Puntaje de prioridad por solicitud
    ordenados = sorted(datos, key=lambda fila: int(fila["Puntaje"]))
    codigos = [fila["Codigo"] for fila in ordenados]
    puntajes = [int(fila["Puntaje"]) for fila in ordenados]
    plt.figure(figsize=(9, 5))
    plt.barh(codigos, puntajes)
    plt.title("Puntaje de prioridad por solicitud")
    plt.xlabel("Puntaje")
    plt.ylabel("Código de solicitud")
    guardar_grafico("prioridad_por_solicitud.png")

    print("\nSe generaron 4 gráficos usando datos simulados.")

if __name__ == "__main__":
    generar_graficos()
