import requests
from auxiliares.urls import URL_USERS


def _es_exitosa(respuesta: requests.Response) -> bool:
    return 200 <= respuesta.status_code < 300


def obtener_todos_users():
    try:
        respuesta = requests.get(URL_USERS, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al consultar users: {e}")
        return None, None


def obtener_user_por_id(user_id: int):
    try:
        respuesta = requests.get(f"{URL_USERS}/{user_id}", timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al consultar user {user_id}: {e}")
        return None, None


def crear_user(
    name: str,
    username: str,
    email: str,
    street: str,
    suite: str,
    city: str,
    zipcode: str,
    lat: str,
    lng: str,
    phone: str,
    website: str,
    company_name: str,
    catch_phrase: str,
    bs: str,
):
    payload = {
        "name": name,
        "username": username,
        "email": email,
        "address": {
            "street": street,
            "suite": suite,
            "city": city,
            "zipcode": zipcode,
            "geo": {
                "lat": lat,
                "lng": lng,
            },
        },
        "phone": phone,
        "website": website,
        "company": {
            "name": company_name,
            "catchPhrase": catch_phrase,
            "bs": bs,
        },
    }
    try:
        respuesta = requests.post(URL_USERS, json=payload, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al crear user: {e}")
        return None, None


def actualizar_user(
    user_id: int,
    name: str,
    username: str,
    email: str,
    street: str,
    suite: str,
    city: str,
    zipcode: str,
    lat: str,
    lng: str,
    phone: str,
    website: str,
    company_name: str,
    catch_phrase: str,
    bs: str,
):
    payload = {
        "id": user_id,
        "name": name,
        "username": username,
        "email": email,
        "address": {
            "street": street,
            "suite": suite,
            "city": city,
            "zipcode": zipcode,
            "geo": {
                "lat": lat,
                "lng": lng,
            },
        },
        "phone": phone,
        "website": website,
        "company": {
            "name": company_name,
            "catchPhrase": catch_phrase,
            "bs": bs,
        },
    }
    try:
        respuesta = requests.put(f"{URL_USERS}/{user_id}", json=payload, timeout=10)
        if _es_exitosa(respuesta):
            return respuesta.json(), respuesta.status_code
        return None, respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al actualizar user {user_id}: {e}")
        return None, None


def eliminar_user(user_id: int):
    try:
        respuesta = requests.delete(f"{URL_USERS}/{user_id}", timeout=10)
        return _es_exitosa(respuesta), respuesta.status_code
    except requests.RequestException as e:
        print(f"Error de conexión al eliminar user {user_id}: {e}")
        return False, None