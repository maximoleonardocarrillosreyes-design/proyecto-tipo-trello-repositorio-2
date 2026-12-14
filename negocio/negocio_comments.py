import requests
from auxiliares.urls import URL_COMMENTS


def _es_exitosa(respuesta: requests.Response) -> bool:
    return 200 <= respuesta.status_code < 300


def obtener_todos_comments():
    try:
        respuesta = requests.get(URL_COMMENTS, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al consultar comments: {e}")
        return None, None


def obtener_comment_por_id(comment_id: int):
    try:
        respuesta = requests.get(f"{URL_COMMENTS}/{comment_id}", timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al consultar comment {comment_id}: {e}")
        return None, None


def crear_comment(post_id: int, name: str, email: str, body: str):
    payload = {
        "postId": post_id,
        "name": name,
        "email": email,
        "body": body,
    }
    try:
        respuesta = requests.post(URL_COMMENTS, json=payload, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al crear comment: {e}")
        return None, None


def actualizar_comment(comment_id: int, post_id: int, name: str, email: str, body: str):
    payload = {
        "id": comment_id,
        "postId": post_id,
        "name": name,
        "email": email,
        "body": body,
    }
    try:
        respuesta = requests.put(f"{URL_COMMENTS}/{comment_id}", json=payload, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al actualizar comment {comment_id}: {e}")
        return None, None


def eliminar_comment(comment_id: int):
    try:
        respuesta = requests.delete(f"{URL_COMMENTS}/{comment_id}", timeout=10)
        return _es_exitosa(respuesta), respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al eliminar comment {comment_id}: {e}")
        return False, None