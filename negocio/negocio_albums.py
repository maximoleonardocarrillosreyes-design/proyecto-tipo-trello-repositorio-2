import requests
from auxiliares.urls import URL_ALBUMS


def _es_exitosa(respuesta: requests.Response) -> bool:
    return 200 <= respuesta.status_code < 300


def obtener_todos_albums():
    try:
        respuesta = requests.get(URL_ALBUMS, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al consultar albums: {e}")
        return None, None


def obtener_album_por_id(album_id: int):
    try:
        respuesta = requests.get(f"{URL_ALBUMS}/{album_id}", timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al consultar album {album_id}: {e}")
        return None, None


def crear_album(user_id: int, title: str):
    payload = {
        "userId": user_id,
        "title": title,
    }
    try:
        respuesta = requests.post(URL_ALBUMS, json=payload, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al crear album: {e}")
        return None, None


def actualizar_album(album_id: int, user_id: int, title: str):
    payload = {
        "id": album_id,
        "userId": user_id,
        "title": title,
    }
    try:
        respuesta = requests.put(f"{URL_ALBUMS}/{album_id}", json=payload, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al actualizar album {album_id}: {e}")
        return None, None


def eliminar_album(album_id: int):
    try:
        respuesta = requests.delete(f"{URL_ALBUMS}/{album_id}", timeout=10)
        return _es_exitosa(respuesta), respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al eliminar album {album_id}: {e}")
        return False, None