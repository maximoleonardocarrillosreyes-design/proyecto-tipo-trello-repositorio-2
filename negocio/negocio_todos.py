import requests
from auxiliares.urls import URL_TODOS


def _es_exitosa(respuesta: requests.Response) -> bool:
    return 200 <= respuesta.status_code < 300


def obtener_todos_todos():
    try:
        respuesta = requests.get(URL_TODOS, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al consultar todos: {e}")
        return None, None


def obtener_todo_por_id(todo_id: int):
    try:
        respuesta = requests.get(f"{URL_TODOS}/{todo_id}", timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al consultar todo {todo_id}: {e}")
        return None, None


def crear_todo(user_id: int, title: str, completed: bool):
    payload = {
        "userId": user_id,
        "title": title,
        "completed": bool(completed),
    }
    try:
        respuesta = requests.post(URL_TODOS, json=payload, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al crear todo: {e}")
        return None, None


def actualizar_todo(todo_id: int, user_id: int, title: str, completed: bool):
    payload = {
        "id": todo_id,
        "userId": user_id,
        "title": title,
        "completed": bool(completed),
    }
    try:
        respuesta = requests.put(f"{URL_TODOS}/{todo_id}", json=payload, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al actualizar todo {todo_id}: {e}")
        return None, None


def eliminar_todo(todo_id: int):
    try:
        respuesta = requests.delete(f"{URL_TODOS}/{todo_id}", timeout=10)
        return _es_exitosa(respuesta), respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al eliminar todo {todo_id}: {e}")
        return False, None