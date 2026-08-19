import requests


PARALLELUM_BASE_URL = "https://parallelum.com.br/fipe/api/v1/carros"


def buscar_marcas():
    response = requests.get(
        f"{PARALLELUM_BASE_URL}/marcas",
        timeout=10
    )

    response.raise_for_status()

    return response.json()

def buscar_modelos(codigo_marca):
    response = requests.get(
        f"{PARALLELUM_BASE_URL}/marcas/{codigo_marca}/modelos",
        timeout=10
    )

    response.raise_for_status()

    return response.json()

def buscar_anos(codigo_marca, codigo_modelo):
    response = requests.get(
        f"{PARALLELUM_BASE_URL}/marcas/{codigo_marca}/modelos/{codigo_modelo}/anos",
        timeout=10
    )

    response.raise_for_status()

    return response.json()

def buscar_detalhes(codigo_marca, codigo_modelo, codigo_ano):
    response = requests.get(
        f"{PARALLELUM_BASE_URL}/marcas/{codigo_marca}/modelos/{codigo_modelo}/anos/{codigo_ano}",
        timeout=10
    )

    response.raise_for_status()

    return response.json()    