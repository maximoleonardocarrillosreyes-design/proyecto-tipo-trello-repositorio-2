from prettytable import PrettyTable
from negocio.negocio_users import (
    obtener_todos_users,
    obtener_user_por_id,
    crear_user,
    actualizar_user,
    eliminar_user,
)


def _pedir_entero(mensaje: str, minimo: int = 1, maximo: int | None = None) -> int:
    while True:
        valor = input(mensaje).strip()
        if not valor.isdigit():
            print("Debe ingresar un número entero válido.")
            continue
        numero = int(valor)
        if numero < minimo or (maximo is not None and numero > maximo):
            rango = f"entre {minimo} y {maximo}" if maximo else f"mayor o igual a {minimo}"
            print(f"El valor debe estar {rango}.")
            continue
        return numero


def _pedir_texto(mensaje: str) -> str:
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Este campo no puede quedar vacío.")


def _resumen_direccion(address: dict | None) -> str:
    if not isinstance(address, dict):
        return "-"
    calle = address.get("street", "")
    ciudad = address.get("city", "")
    return f"{calle}, {ciudad}".strip(", ") or "-"


def _resumen_empresa(company: dict | None) -> str:
    if not isinstance(company, dict):
        return "-"
    return company.get("name", "-") or "-"


def _mostrar_tabla_users(lista_users: list[dict]):
    tabla = PrettyTable()
    tabla.field_names = ["ID", "Nombre", "Usuario", "Email", "Ciudad / Calle", "Empresa"]
    tabla.align["Nombre"] = "l"
    tabla.align["Usuario"] = "l"
    tabla.align["Email"] = "l"
    tabla.align["Ciudad / Calle"] = "l"
    tabla.align["Empresa"] = "l"

    for item in lista_users:
        tabla.add_row([
            item.get("id"),
            item.get("name", ""),
            item.get("username", ""),
            item.get("email", ""),
            _resumen_direccion(item.get("address")),
            _resumen_empresa(item.get("company")),
        ])
    print(tabla)


def _mostrar_detalle_user(user: dict):
    address = user.get("address") if isinstance(user.get("address"), dict) else {}
    geo = address.get("geo") if isinstance(address.get("geo"), dict) else {}
    company = user.get("company") if isinstance(user.get("company"), dict) else {}

    print(f"ID: {user.get('id')}")
    print(f"Nombre: {user.get('name')} | Username: {user.get('username')}")
    print(f"Email: {user.get('email')} | Teléfono: {user.get('phone')} | Web: {user.get('website')}")
    print(
        "Dirección: "
        f"{address.get('street', '')} {address.get('suite', '')}, "
        f"{address.get('city', '')} ({address.get('zipcode', '')}) "
        f"[lat: {geo.get('lat', '')}, lng: {geo.get('lng', '')}]"
    )
    print(
        "Empresa: "
        f"{company.get('name', '')} — \"{company.get('catchPhrase', '')}\" ({company.get('bs', '')})\n"
    )


def _solicitar_datos_user():
    name = _pedir_texto("Nombre completo: ")
    username = _pedir_texto("Nombre de usuario (username): ")
    email = _pedir_texto("Correo electrónico: ")
    print("--- Dirección (address) ---")
    street = _pedir_texto("Calle (street): ")
    suite = _pedir_texto("Depto/Suite (suite): ")
    city = _pedir_texto("Ciudad (city): ")
    zipcode = _pedir_texto("Código postal (zipcode): ")
    lat = _pedir_texto("Latitud (geo.lat): ")
    lng = _pedir_texto("Longitud (geo.lng): ")
    phone = _pedir_texto("Teléfono (phone): ")
    website = _pedir_texto("Sitio web (website): ")
    print("--- Empresa (company) ---")
    company_name = _pedir_texto("Nombre de empresa (company.name): ")
    catch_phrase = _pedir_texto("Lema (catchPhrase): ")
    bs = _pedir_texto("Rubro/BS (bs): ")

    return (
        name,
        username,
        email,
        street,
        suite,
        city,
        zipcode,
        lat,
        lng,
        phone,
        website,
        company_name,
        catch_phrase,
        bs,
    )


def listar_users():
    datos, codigo = obtener_todos_users()
    if datos is not None:
        print(f"\nConsulta exitosa (HTTP {codigo}). Total de usuarios: {len(datos)}")
        _mostrar_tabla_users(datos)
    else:
        print(f"No se pudieron obtener los usuarios. Código HTTP: {codigo}")


def buscar_user():
    user_id = _pedir_entero("Ingrese el ID del usuario (1 - 10): ", minimo=1, maximo=10)
    dato, codigo = obtener_user_por_id(user_id)
    if dato:
        print(f"\nUsuario encontrado (HTTP {codigo}):")
        _mostrar_tabla_users([dato])
        _mostrar_detalle_user(dato)
    else:
        print(f"No se encontró el usuario con ID {user_id}. Código HTTP: {codigo}")


def registrar_user():
    print("\n--- Crear nuevo usuario ---")
    datos = _solicitar_datos_user()
    creado, codigo = crear_user(*datos)
    if creado:
        print(f"\nUsuario creado exitosamente (HTTP {codigo}):")
        _mostrar_tabla_users([creado])
        _mostrar_detalle_user(creado)
    else:
        print(f"Error al crear el usuario. Código HTTP: {codigo}")


def editar_user():
    print("\n--- Actualizar usuario ---")
    user_id = _pedir_entero("ID del usuario a actualizar (1 - 10): ", minimo=1, maximo=10)
    datos = _solicitar_datos_user()
    actualizado, codigo = actualizar_user(user_id, *datos)
    if actualizado:
        print(f"\nUsuario actualizado exitosamente (HTTP {codigo}):")
        _mostrar_tabla_users([actualizado])
        _mostrar_detalle_user(actualizado)
    else:
        print(f"Error al actualizar el usuario. Código HTTP: {codigo}")


def borrar_user():
    print("\n--- Eliminar usuario ---")
    user_id = _pedir_entero("ID del usuario a eliminar (1 - 10): ", minimo=1, maximo=10)
    eliminado, codigo = eliminar_user(user_id)
    if eliminado:
        print(f"Usuario {user_id} eliminado correctamente (HTTP {codigo}).")
    else:
        print(f"No se pudo eliminar el usuario {user_id}. Código HTTP: {codigo}")