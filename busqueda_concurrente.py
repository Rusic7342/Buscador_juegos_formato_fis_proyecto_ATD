from concurrent.futures import ThreadPoolExecutor
import time
from media_markt import busqueda_media_markt
from amazon import busqueda_amazon
from game import busqueda_game

ini = time.time()

def buscar_en_tiendas(juego: str):
    with ThreadPoolExecutor(max_workers=3) as executor:
        futuro_media_markt = executor.submit(busqueda_media_markt, juego)
        # futuro_amazon = executor.submit(busqueda_amazon, juego)
        futuro_game = executor.submit(busqueda_game, juego)

        # result() espera a que cada búsqueda termine y devuelve su resultado.
        resultados_media_markt = futuro_media_markt.result()
        # resultados_amazon = futuro_amazon.result()
        resultados_game = futuro_game.result()

    return (
        resultados_media_markt
        # + resultados_amazon
        + resultados_game
    )


def main():
    busquedas = {}
    juego = input("Introduce el nombre del juego (sin plataforma): ").strip()
    try:
        busquedas[juego] = buscar_en_tiendas(juego)
        print(f"Búsqueda completada para: {juego}")
    except Exception as error:
        print(error)

    print("\nResultados:")
    print(busquedas)


if __name__ == "__main__":
    main()
    print(time.time()-ini)
