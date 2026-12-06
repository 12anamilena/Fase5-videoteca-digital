# PROBLEMA 4: VIDEOTECA DIGITAL
# Fase 5 - Evaluacion Final POA
# Curso: Fundamentos de Programacion

# Matriz con informacion de los titulos
videoteca = [
    ["Horizonte", 2022, 9.0, "Drama"],
    ["Codigo Final", 2021, 8.5, "Accion"],
    ["La Ultima Ruta", 2019, 9.2, "Suspenso"],
    ["Mundo Digital", 2023, 7.5, "Ciencia ficcion"],
    ["Destino", 2020, 8.0, "Aventura"],
    ["Zona Cero", 2018, 7.0, "Accion"],
    ["Nueva Era", 2024, 9.5, "Ciencia ficcion"]
]

# Funcion para contar los titulos que cumplen los criterios
def contar_titulos(matriz, calificacion_minima, anio_limite):
    contador = 0

    for titulo in matriz:
        if titulo[2] >= calificacion_minima and titulo[1] >= anio_limite:
            contador += 1

    return contador


# Criterios de evaluacion
calificacion_minima = 8.0
anio_limite = 2020

# Llamada a la funcion
total = contar_titulos(
    videoteca,
    calificacion_minima,
    anio_limite
)

# Presentacion de resultados
print("========================================")
print("       INFORME DE VIDEOTECA DIGITAL")
print("========================================")

print("Calificacion minima:", calificacion_minima)
print("Anio minimo de lanzamiento:", anio_limite)

print("----------------------------------------")
print("TOTAL DE TITULOS QUE CUMPLEN LOS CRITERIOS:", total)
print("----------------------------------------")
