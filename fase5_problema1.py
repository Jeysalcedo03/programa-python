# ==========================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 1
# Tema: Clasificación del nivel de compromiso de sesiones
# Autor: Jasson Jesús Salcedo Vivero
# Grupo: (escriba aquí su número de grupo)
# ==========================================================

# ----------------------------------------------------------
# 1. CONSTANTES (umbrales de la lógica de negocio)
#    Se escriben en MAYÚSCULAS para indicar que no cambian.
# ----------------------------------------------------------
DURACION_ALTA = 180   # segundos: más de esto puede ser "Alto"
CLICS_ALTOS = 8       # clics: más de esto puede ser "Alto"
DURACION_BAJA = 60    # segundos: menos de esto es "Bajo"
CLICS_BAJOS = 3       # clics: menos de esto es "Bajo"

# ----------------------------------------------------------
# 2. DATOS INICIALES: matriz de sesiones (lista de listas)
#    Formato de cada fila: [ID del cliente, duración (s), clics]
# ----------------------------------------------------------
sesiones = [
    ["C001", 200, 10],   # Alto: 200 > 180 y 10 > 8
    ["C002", 180, 10],   # Caso límite: 180 NO es > 180 -> Medio
    ["C003", 250, 8],    # Caso límite: 8 NO es > 8 -> Medio
    ["C004", 60, 5],     # Caso límite: 60 NO es < 60 -> Medio
    ["C005", 59, 12],    # Bajo: 59 < 60
    ["C006", 120, 3],    # Caso límite: 3 NO es < 3 -> Medio
    ["C007", 300, 2],    # Bajo: 2 < 3 (aunque la duración es alta)
    ["C008", 181, 9],    # Alto: 181 > 180 y 9 > 8 (justo encima del límite)
]


# ----------------------------------------------------------
# 3. FUNCIÓN: clasificar_compromiso
#    Recibe la duración y los clics de UNA sesión
#    y devuelve (return) el texto "Alto", "Medio" o "Bajo".
# ----------------------------------------------------------
def clasificar_compromiso(duracion, clics):
    # Primero se evalúa "Alto": deben cumplirse LAS DOS condiciones (and)
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        clasificacion = "Alto"
    # Si no es "Alto", se evalúa "Bajo": basta con UNA condición (or)
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        clasificacion = "Bajo"
    # Si no cumple ninguna de las anteriores, es "Medio"
    else:
        clasificacion = "Medio"
    return clasificacion


# ----------------------------------------------------------
# 4. PROCEDIMIENTO: mostrar_informe
#    Recorre la matriz, clasifica cada sesión e imprime el informe.
#    No devuelve ningún valor, solo muestra resultados en pantalla.
# ----------------------------------------------------------
def mostrar_informe(matriz):
    # Contadores para el resumen final
    total_alto = 0
    total_medio = 0
    total_bajo = 0

    print("==============================================")
    print("   INFORME DE COMPROMISO DE SESIONES")
    print("==============================================")
    print("ID Cliente | Duración (s) | Clics | Compromiso")
    print("----------------------------------------------")

    # Estructura repetitiva: se recorre cada fila de la matriz
    for fila in matriz:
        id_cliente = fila[0]   # columna 0: ID del cliente
        duracion = fila[1]     # columna 1: duración en segundos
        clics = fila[2]        # columna 2: número de clics

        # Se llama a la función para obtener la clasificación
        resultado = clasificar_compromiso(duracion, clics)

        # Se muestra la fila del informe.
        # str() convierte el número a texto y ljust(n) lo rellena
        # con espacios hasta n caracteres para que las columnas queden alineadas.
        print(id_cliente.ljust(10), "|", str(duracion).ljust(12), "|",
              str(clics).ljust(5), "|", resultado)

        # Se actualiza el contador que corresponda
        if resultado == "Alto":
            total_alto = total_alto + 1
        elif resultado == "Medio":
            total_medio = total_medio + 1
        else:
            total_bajo = total_bajo + 1

    print("----------------------------------------------")
    print("Total de sesiones analizadas:", len(matriz))
    print("Sesiones con compromiso Alto: ", total_alto)
    print("Sesiones con compromiso Medio:", total_medio)
    print("Sesiones con compromiso Bajo: ", total_bajo)
    print("==============================================")


# ----------------------------------------------------------
# 5. PROGRAMA PRINCIPAL
# ----------------------------------------------------------
mostrar_informe(sesiones)
