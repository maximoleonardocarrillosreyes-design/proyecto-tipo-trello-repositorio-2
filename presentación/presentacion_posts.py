from prettytable import PrettyTable
from negocio.negocio_posts import (
    obtener_todos_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post,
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


def _mostrar_tabla_posts(lista_posts: list[dict]):
    tabla = PrettyTable()
    tabla.field_names = ["ID", "User ID", "Título", "Contenido"]
    tabla.align["Título"] = "l"
    tabla.align["Contenido"] = "l"

    for item in lista_posts:
        titulo = item.get("title", "")
        if len(titulo) > 35:
            titulo = titulo[:32] + "..."
        cuerpo = item.get("body", "").replace("\n", " ")
        if len(cuerpo) > 45:
            cuerpo = cuerpo[:42] + "..."

        tabla.add_row([
            item.get("id"),
            item.get("userId"),
            titulo,
            cuerpo,
        ])
    print(tabla)


def listar_posts():
    datos, codigo = obtener_todos_posts()
    if datos is not None:
        print(f"\nConsulta exitosa (HTTP {codigo}). Total de publicaciones: {len(datos)}")
        _mostrar_tabla_posts(datos[:20])
        if len(datos) > 20:
            print("(Mostrando los primeros 20 registros para facilitar la lectura)")
    else:
        print(f"No se pudieron obtener las publicaciones. Código HTTP: {codigo}")


def buscar_post():
    post_id = _pedir_entero("Ingrese el ID de la publicación (1 - 100): ", minimo=1, maximo=100)
    dato, codigo = obtener_post_por_id(post_id)
    if dato:
        print(f"\nPublicación encontrada (HTTP {codigo}):")
        _mostrar_tabla_posts([dato])
        print(f"Contenido completo:\n{dato.get('body')}\n")
    else:
        print(f"No se encontró la publicación con ID {post_id}. Código HTTP: {codigo}")


def registrar_post():
    print("\n--- Crear nueva publicación ---")
    user_id = _pedir_entero("ID del usuario (1 - 10): ", minimo=1, maximo=10)
    title = _pedir_texto("Título de la publicación: ")
    body = _pedir_texto("Contenido de la publicación: ")

    creado, codigo = crear_post(user_id, title, body)
    if creado:
        print(f"\nPublicación creada exitosamente (HTTP {codigo}):")
        _mostrar_tabla_posts([creado])
    else:
        print(f"Error al crear la publicación. Código HTTP: {codigo}")


def editar_post():
    print("\n--- Actualizar publicación ---")
    post_id = _pedir_entero("ID de la publicación a actualizar (1 - 100): ", minimo=1, maximo=100)
    user_id = _pedir_entero("Nuevo ID del usuario (1 - 10): ", minimo=1, maximo=10)
    title = _pedir_texto("Nuevo título: ")
    body = _pedir_texto("Nuevo contenido: ")

    actualizado, codigo = actualizar_post(post_id, user_id, title, body)
    if actualizado:
        print(f"\nPublicación actualizada exitosamente (HTTP {codigo}):")
        _mostrar_tabla_posts([actualizado])
    else:
        print(f"Error al actualizar la publicación. Código HTTP: {codigo}")


def borrar_post():
    print("\n--- Eliminar publicación ---")
    post_id = _pedir_entero("ID de la publicación a eliminar (1 - 100): ", minimo=1, maximo=100)
    eliminado, codigo = eliminar_post(post_id)
    if eliminado:
        print(f"Publicación {post_id} eliminada correctamente (HTTP {codigo}).")
    else:
        print(f"No se pudo eliminar la publicación {post_id}. Código HTTP: {codigo}")