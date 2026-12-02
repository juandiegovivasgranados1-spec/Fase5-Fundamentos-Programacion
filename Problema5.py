# Universidad Nacional Abierta y a Distancia - UNAD
# Fundamentos de Programacion - Fase 5
# Estudiante: Juan Diego Vivas
# Problema 5 - Clasificacion de jornada laboral

# Matriz de trabajadores y horas de lunes a viernes
TRABAJADORES = [
    ["Ana Garcia", 8, 8, 8, 8, 8],
    ["Luis Perez", 9, 9, 9, 9, 9],
    ["Marta Lopez", 7, 7, 7, 7, 7],
    ["Carlos Ruiz", 8, 9, 8, 9, 8]
]

# Funcion para calcular y clasificar la jornada
def calcular_jornada(horas):
    total = 0

    for hora in horas:
        total += hora

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total, clasificacion


# Funcion para mostrar el informe
def generar_informe(trabajadores):
    print("=" * 45)
    print("INFORME DE HORAS LABORALES")
    print("=" * 45)

    for trabajador in trabajadores:
        nombre = trabajador[0]
        horas = trabajador[1:]

        total, clasificacion = calcular_jornada(horas)

        print(f"Trabajador: {nombre}")
        print(f"Horas semanales: {total}")
        print(f"Jornada: {clasificacion}")
        print("-" * 45)


# Ejecucion del programa
generar_informe(TRABAJADORES)
