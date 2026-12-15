from functools import reduce
from typing import Callable, List, Dict, Any

# 1. INMUTABILIDAD: Uso de tuplas en lugar de listas para los registros base
ESTUDIANTES_CALIFICACIONES: tuple[tuple[str, float, float, float], ...] = (
    ("Lady", 90.0, 78.0, 85.0),
    ("Bob", 92.0, 88.0, 95.0),
    ("Dizon", 76.0, 82.0, 89.0)
)
ASISTENCIA: tuple[tuple[str, int, int, int], ...] = (
    ("Lady", 80, 74, 85),
    ("Bob", 98, 77, 90),
    ("Dizon", 75, 75, 80)
)

# 2. FUNCIONES PURAS: Misma entrada siempre produce misma salida, sin efectos secundarios

def calcular_promedio(calificaciones: tuple[float, ...]) -> float:
    if not calificaciones:
        raise ValueError("Se necesita al menos una calificación")
    return round(reduce(lambda aac, x: aac + x, calificaciones) / len(calificaciones), 2)

def determinar_estado(promedio: float, asistencia: int) -> str:
    return "Aprobado" if (promedio >= 70 and asistencia >= 75) else "Reprobado"

def obtener_asistencia(nombre: str, asistencia: tuple[tuple[str, int, int, int], ...]) -> int:
    coincidencias = tuple(filter(lambda registro: registro[0] == nombre, asistencia))
    return coincidencias[0][1] if coincidencias else 0

# 3. FUNCIONES DE PRIMERA CLASE: Funciones asignadas a variables o estructuras
criterio_excelencia: Callable[[float], bool] = lambda promedio: promedio >= 90

# 4. FUNCIONES DE ORDEN SUPERIOR: Reciben funciones como argumentos o devuelven funciones
def aplicar_criterio(estudiante: tuple[str, float, float, float], criterio: Callable[[float], bool]) -> bool:
    promedio = calcular_promedio(estudiante[1:4])
    return criterio(promedio)

def aplicar_regla_academica(estudiantes: tuple[tuple[str, float, float, float], ...], asistencia: tuple[tuple[str, int, int, int], ...]) -> List[Dict[str, Any]]:
    return list(map(lambda estudiante: {
        "nombre": estudiante[0],
        "promedio": calcular_promedio(estudiante[1:4]),
        "asistencia": obtener_asistencia(estudiante[0], asistencia),
        "estado": determinar_estado(
            calcular_promedio(estudiante[1:4]),
            obtener_asistencia(estudiante[0], asistencia)
        )
    }, estudiantes))

# Uso de ZIP para combinar estructuras inmutables sin índices ni bucles
def combinar_datos(estudiantes: tuple[tuple[str, float, float, float], ...], asistencia: tuple[tuple[str, int, int, int], ...]) -> List[Dict[str, Any]]:
    return list(map(lambda datos: {
        "nombre": datos[0][0],
        "promedio": calcular_promedio(datos[0][1:4]),
        "asistencia": datos[1][1],
        "estado": determinar_estado(calcular_promedio(datos[0][1:4]), datos[1][1])
    }, zip(estudiantes, asistencia)))

# Uso de MAP y LAMBDA para construir nuevos diccionarios (sin mutar los originales)
def generar_informe(estudiantes: tuple[tuple[str, float, float, float], ...], asistencia: tuple[tuple[str, int, int, int], ...]) -> List[Dict[str, Any]]:
    return aplicar_regla_academica(estudiantes, asistencia)

# Uso de FILTER con función de primera clase para obtener cuadro de honor
def obtener_cuadro_de_honor(estudiantes: tuple[tuple[str, float, float, float], ...]) -> List[Dict[str, Any]]:
    honor = filter(lambda estudiante: aplicar_criterio(estudiante, criterio_excelencia), estudiantes)
    return list(map(lambda estudiante: {
        "nombre": estudiante[0],
        "promedio": calcular_promedio(estudiante[1:4])
    }, honor))

# Uso de Función de Orden Superior para generar una nueva colección con puntos extra
def aplicar_puntos_extra(estudiantes: tuple[tuple[str, float, float, float], ...], puntos_extra: float) -> List[Dict[str, Any]]:
    return list(map(lambda estudiante: {
        "nombre": estudiante[0],
        "promedio": calcular_promedio(tuple(map(lambda calificacion: calificacion + puntos_extra, estudiante[1:4]))),
        "asistencia": obtener_asistencia(estudiante[0], ASISTENCIA),
        "estado": determinar_estado(
            calcular_promedio(tuple(map(lambda calificacion: calificacion + puntos_extra, estudiante[1:4]))),
            obtener_asistencia(estudiante[0], ASISTENCIA)
        )
    }, estudiantes))

# Uso de REDUCE para calcular el promedio general de todo el curso
def calcular_promedio_general(estudiantes: tuple[tuple[str, float, float, float], ...]) -> float:
    if not estudiantes:
        raise ValueError("Se necesita al menos un estudiante")
    promedios = list(map(lambda estudiante: calcular_promedio(estudiante[1:4]), estudiantes))
    return round(reduce(lambda aac, x: aac + x, promedios) / len(promedios), 2)

if __name__ == "__main__":
    print("Informe Académico:")
    print(generar_informe(ESTUDIANTES_CALIFICACIONES, ASISTENCIA))
    print("\nCuadro de Honor:")
    print(obtener_cuadro_de_honor(ESTUDIANTES_CALIFICACIONES))
    print("\nAplicando puntos extra (5 puntos):")
    print(aplicar_puntos_extra(ESTUDIANTES_CALIFICACIONES, 5.0))
    print("\nPromedio General del Curso:")
    print(calcular_promedio_general(ESTUDIANTES_CALIFICACIONES))