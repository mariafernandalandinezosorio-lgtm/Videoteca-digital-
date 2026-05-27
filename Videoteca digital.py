# Problema 4
# #Maria Fernanda Landines Osorio
# 213022_282
# Ingenieria de sistemas
print("------VIDEOTECA DIGITAL------")
# Matriz de la videoteca digital
# [Título, Año de Lanzamiento, Calificación, Género]
videoteca = [
    ["Inception", 2010, 8.8, "Ciencia Ficción"],
    ["The Godfather", 1972, 9.2, "Crimen"],
    ["Pulp Fiction", 1994, 8.9, "Crimen"],
    ["The Shawshank Redemption", 1994, 9.3, "Drama"],
    ["The Dark Knight", 2008, 9.0, "Acción"],
    ["Forrest Gump", 1994, 8.8, "Drama"],
    ["The Matrix", 1999, 8.7, "Ciencia Ficción"],
    ["Gladiator", 2000, 8.5, "Acción"],
    ["Titanic", 1997, 7.8, "Romance"],
    ["The Lion King", 1994, 8.5, "Animación"]
]
# Función para contar títulos que cumplen los criterios
def contar_titulos(videoteca):
    count = 0
    for pelicula in videoteca:
        año = pelicula[1]
        calificación = pelicula[2]
        género = pelicula[3]
        if año >= año_minimo and calificación > umbral_calificación and género in ["Ciencia Ficción", "Acción"]:
            count += 1
    return count
# Datos de prueba
umbral_calificación = 8.5
año_minimo = 2000
#llamada a la función
resultado = contar_titulos(videoteca)
# Resultados
print("\n--- RESULTADOS ---")
print(f"Cantidad de títulos que cumplen los criterios: {resultado}")