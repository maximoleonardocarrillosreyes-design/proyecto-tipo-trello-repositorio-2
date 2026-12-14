import requests
from auxiliares.urls import URL_PHOTOS


def _es_exitosa(respuesta: requests.Response) -> bool:
    return 200 <= respuesta.status_code < 300


def obtener_todas_photos():
    try:
        respuesta = requests.get(URL_PHOTOS, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al consultar photos: {e}")
        return None, None


def obtener_photo_por_id(photo_id: int):
    try:
        respuesta = requests.get(f"{URL_PHOTOS}/{photo_id}", timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al consultar photo {photo_id}: {e}")
        return None, None


def crear_photo(album_id: int, title: str, url: str, thumbnail_url: str):
    payload = {
        "albumId": album_id,
        "title": title,
        "url": url,
        "thumbnailUrl": thumbnail_url,
    }
    try:
        respuesta = requests.post(URL_PHOTOS, json=payload, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al crear photo: {e}")
        return None, None


def actualizar_photo(photo_id: int, album_id: int, title: str, url: str, thumbnail_url: str):
    payload = {
        "id": photo_id,
        "albumId": album_id,
        "title": title,
        "url": url,
        "thumbnailUrl": thumbnail_url,
    }
    try:
        respuesta = requests.put(f"{URL_PHOTOS}/{photo_id}", json=payload, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al actualizar photo {photo_id}: {e}")
        return None, None


def eliminar_photo(photo_id: int):
    try:
        respuesta = requests.delete(f"{URL_PHOTOS}/{photo_id}", timeout=10)
        return _es_exitosa(respuesta), respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al eliminar photo {photo_id}: {e}")
        return False, None