"""
Universidad Nacional Abierta y a Distancia (UNAD)
Curso: Fundamentos de Programación (Código: 213022)
Fase 5 - Evaluación Final POA
Estudiante: Yuliza Karolina Gomez Cueto
Grupo: 213022_291
Tutor: Fernando Rojas Rojas

Problema 4: Catálogo de Videoteca Digital (K-Dramas Populares)
Formato por fila: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
"""


def contar_titulos_criterios(catalogo, umbral_calificacion, anio_limite):
    """
    Cuenta cuántos títulos del catálogo cumplen simultáneamente con:
      1. Calificación mayor o igual a 'umbral_calificacion'.
      2. Año de lanzamiento mayor o igual a 'anio_limite'.

    Parámetros:
        catalogo (list[list]): Matriz con filas [Título, Año, Calificación, Género].
        umbral_calificacion (float): Calificación mínima requerida (1 a 10).
        anio_limite (int): Año mínimo de lanzamiento requerido.

    Retorna:
        int: Cantidad total de títulos que cumplen ambos criterios.
    """
    contador = 0

    for titulo in catalogo:
        anio_lanzamiento = titulo[1]
        calificacion = titulo[2]

        if calificacion >= umbral_calificacion and anio_lanzamiento >= anio_limite:
            contador += 1

    return contador


def mostrar_catalogo(catalogo):
    """Muestra en consola todos los títulos registrados en la matriz."""
    print("=" * 68)
    print("CATÁLOGO COMPLETO DE LA VIDEOTECA DIGITAL (K-DRAMAS)")
    print("=" * 68)
    print(f"{'Título':<39} {'Año':<6} {'Calif.':<7} {'Género'}")
    print("-" * 68)
    for fila in catalogo:
        nombre, anio, calificacion, genero = fila
        print(f"{nombre:<39} {anio:<6} {calificacion:<7.1f} {genero}")
    print("-" * 68)
    print(f"Total de títulos en catálogo: {len(catalogo)}\n")


def mostrar_resultados(catalogo, umbral_calificacion, anio_limite):
    """Ejecuta el conteo e imprime el informe de títulos que cumplen los criterios."""
    total_cumplen = contar_titulos_criterios(catalogo, umbral_calificacion, anio_limite)

    print(
        f"Criterios de evaluación -> Calificación >= {umbral_calificacion} "
        f"y Año de lanzamiento >= {anio_limite}"
    )
    print(f"Número total de títulos que cumplen ambos criterios: {total_cumplen}")

    print("Detalle de títulos que cumplen:")
    for fila in catalogo:
        nombre, anio, calificacion, genero = fila
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            print(f"  - {nombre} ({anio}) | Calificación: {calificacion} | Género: {genero}")
    print()


def main():
    # Matriz del catálogo con 10 K-dramas populares (supera el mínimo de 7)
    # Formato: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    catalogo_videoteca = [
        ["Goblin (El Guardián)", 2016, 8.6, "Fantasía / Romance"],
        ["Aterrizaje de emergencia en tu corazón", 2019, 8.7, "Romance / Drama"],
        ["El juego del calamar", 2021, 8.0, "Suspenso / Drama"],
        ["La gloria (The Glory)", 2022, 8.1, "Drama / Venganza"],
        ["Propuesta laboral", 2022, 8.1, "Comedia Romántica"],
        ["Woo, una abogada extraordinaria", 2022, 8.6, "Drama / Legal"],
        ["La reina de las lágrimas", 2024, 8.2, "Romance / Drama"],
        ["Belleza verdadera", 2020, 8.0, "Romance / Comedia"],
        ["Descendientes del sol", 2016, 8.2, "Acción / Romance"],
        ["Love Alarm", 2019, 7.0, "Romance / Juvenil"],
    ]

    # Mostrar catálogo inicial
    mostrar_catalogo(catalogo_videoteca)

    # Caso de prueba 1: Umbral de calificación = 8.0, Año límite = 2020
    mostrar_resultados(catalogo_videoteca, umbral_calificacion=8.0, anio_limite=2020)

    # Caso de prueba 2: Umbral de calificación = 8.5, Año límite = 2018
    mostrar_resultados(catalogo_videoteca, umbral_calificacion=8.5, anio_limite=2018)


if __name__ == "__main__":
    main()