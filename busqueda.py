busquedas = dict()
from media_markt import busqueda_media_markt
from amazon import busqueda_amazon
from game import busqueda_game

while True:
    juego_a_buscar = str(input('Introduce el nombre del juego (sin plataforma): '))
    if juego_a_buscar == 'stop':
        break
    resultados_busqueda_media_markt = busqueda_media_markt(juego_a_buscar)
    resultados_busqueda_amazon = busqueda_amazon(juego_a_buscar)
    resultados_busqueda_game = busqueda_game(juego_a_buscar)
    busquedas[juego_a_buscar] = resultados_busqueda_media_markt + resultados_busqueda_amazon + resultados_busqueda_game
