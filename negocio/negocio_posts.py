import requests
from auxiliares.urls import URL_POSTS


def _es_exitosa(respuesta: requests.Response) -> bool:
    return 200 <= respuesta.status_code < 300


def obtener_todos_posts():
    try:
        respuesta = requests.get(URL_POSTS, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al consultar posts: {e}")
        return None, None


def obtener_post_por_id(post_id: int):
    try:
        respuesta = requests.get(f"{URL_POSTS}/{post_id}", timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al consultar post {post_id}: {e}")
        return None, None


def crear_post(user_id: int, title: str, body: str):
    payload = {
        "userId": user_id,
        "title": title,
        "body": body,
    }
    try:
        respuesta = requests.post(URL_POSTS, json=payload, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al crear post: {e}")
        return None, None


def actualizar_post(post_id: int, user_id: int, title: str, body: str):
    payload = {
        "id": post_id,
        "userId": user_id,
        "title": title,
        "body": body,
    }
    try:
        respuesta = requests.put(f"{URL_POSTS}/{post_id}", json=payload, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al actualizar post {post_id}: {e}")
        return None, None


def eliminar_post(post_id: int):
    try:
        respuesta = requests.delete(f"{URL_POSTS}/{post_id}", timeout=10)
        return _es_exitosa(respuesta), respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al eliminar post {post_id}: {e}")
        return False, None