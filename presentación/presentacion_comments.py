from prettytable import PrettyTable
from negocio.negocio_comments import (
    obtener_todos_comments,
    obtener_comment_por_id,
    crear_comment,
    actualizar_comment,
    eliminar_comment,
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


def _mostrar_tabla_comments(lista_comments: list[dict]):
    tabla = PrettyTable()
    tabla.field_names = ["ID", "Post ID", "Nombre", "Email", "Contenido"]
    tabla.align["Nombre"] = "l"
    tabla.align["Email"] = "l"
    tabla.align["Contenido"] = "l"

    for item in lista_comments:
        cuerpo = item.get("body", "").replace("\n", " ")
        if len(cuerpo) > 45:
            cuerpo = cuerpo[:42] + "..."
        nombre = item.get("name", "")
        if len(nombre) > 25:
            nombre = nombre[:22] + "..."

        tabla.add_row([
            item.get("id"),
            item.get("postId"),
            nombre,
            item.get("email"),
            cuerpo,
        ])
    print(tabla)


def listar_comments():
    datos, codigo = obtener_todos_comments()
    if datos is not None:
        print(f"\nConsulta exitosa (HTTP {codigo}). Total de comentarios: {len(datos)}")
        _mostrar_tabla_comments(datos[:20])
        if len(datos) > 20:
            print("(Mostrando los primeros 20 registros para facilitar la lectura)")
    else:
        print(f"No se pudieron obtener los comentarios. Código HTTP: {codigo}")


def buscar_comment():
    comment_id = _pedir_entero("Ingrese el ID del comentario (1 - 500): ", minimo=1, maximo=500)
    dato, codigo = obtener_comment_por_id(comment_id)
    if dato:
        print(f"\nComentario encontrado (HTTP {codigo}):")
        _mostrar_tabla_comments([dato])
        print(f"Cuerpo completo:\n{dato.get('body')}\n")
    else:
        print(f"No se encontró el comentario con ID {comment_id}. Código HTTP: {codigo}")


def registrar_comment():
    print("\n--- Crear nuevo comentario ---")
    post_id = _pedir_entero("ID del post asociado (1 - 100): ", minimo=1, maximo=100)
    name = _pedir_texto("Título / Nombre del comentario: ")
    email = _pedir_texto("Correo electrónico: ")
    body = _pedir_texto("Contenido del comentario: ")

    creado, codigo = crear_comment(post_id, name, email, body)
    if creado:
        print(f"\nComentario creado exitosamente (HTTP {codigo}):")
        _mostrar_tabla_comments([creado])
    else:
        print(f"Error al crear el comentario. Código HTTP: {codigo}")


def editar_comment():
    print("\n--- Actualizar comentario ---")
    comment_id = _pedir_entero("ID del comentario a actualizar (1 - 500): ", minimo=1, maximo=500)
    post_id = _pedir_entero("Nuevo ID del post asociado (1 - 100): ", minimo=1, maximo=100)
    name = _pedir_texto("Nuevo nombre/título: ")
    email = _pedir_texto("Nuevo correo electrónico: ")
    body = _pedir_texto("Nuevo contenido: ")

    actualizado, codigo = actualizar_comment(comment_id, post_id, name, email, body)
    if actualizado:
        print(f"\nComentario actualizado exitosamente (HTTP {codigo}):")
        _mostrar_tabla_comments([actualizado])
    else:
        print(f"Error al actualizar el comentario. Código HTTP: {codigo}")


def borrar_comment():
    print("\n--- Eliminar comentario ---")
    comment_id = _pedir_entero("ID del comentario a eliminar (1 - 500): ", minimo=1, maximo=500)
    eliminado, codigo = eliminar_comment(comment_id)
    if eliminado:
        print(f"Comentario {comment_id} eliminado correctamente (HTTP {codigo}).")
    else:
        print(f"No se pudo eliminar el comentario {comment_id}. Código HTTP: {codigo}")