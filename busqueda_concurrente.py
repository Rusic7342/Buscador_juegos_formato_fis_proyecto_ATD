from concurrent.futures import ThreadPoolExecutor
import time
from media_markt import busqueda_media_markt
from amazon import busqueda_amazon
from game import busqueda_game

ini = time.time()

def buscar_en_tiendas(juego: str):
    tiendas = [busqueda_media_markt, busqueda_amazon, busqueda_game]
    resultados = []

    with ThreadPoolExecutor(max_workers=3) as executor:
        futuros = [executor.submit(tienda, juego) for tienda in tiendas]  # CAMBIO

        for tienda, futuro in zip(tiendas, futuros):
            try:
                resultados += futuro.result()
            except Exception as error:
                print(f"[AVISO] Falló {tienda.__name__}: {error!r}")

    return resultados  # igual que antes: devuelve solo la lista


def main():
    juego = input("Introduce el nombre del juego (sin plataforma): ").strip()
    busquedas = {juego: buscar_en_tiendas(juego)}
    print(f"Búsqueda completada para: {juego}")
    print("\nResultados:")
    print(busquedas)


if __name__ == "__main__":
    main()
    print(time.time() - ini)
