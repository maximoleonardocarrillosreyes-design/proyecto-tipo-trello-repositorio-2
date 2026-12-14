from prettytable import PrettyTable
from negocio.negocio_albums import (
    obtener_todos_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album,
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


def _mostrar_tabla_albums(lista_albums: list[dict]):
    tabla = PrettyTable()
    tabla.field_names = ["ID", "User ID", "Título"]
    tabla.align["Título"] = "l"

    for item in lista_albums:
        titulo = item.get("title", "")
        if len(titulo) > 60:
            titulo = titulo[:57] + "..."
        tabla.add_row([
            item.get("id"),
            item.get("userId"),
            titulo,
        ])
    print(tabla)


def listar_albums():
    datos, codigo = obtener_todos_albums()
    if datos is not None:
        print(f"\nConsulta exitosa (HTTP {codigo}). Total de álbumes: {len(datos)}")
        _mostrar_tabla_albums(datos[:20])
        if len(datos) > 20:
            print("(Mostrando los primeros 20 registros para facilitar la lectura)")
    else:
        print(f"No se pudieron obtener los álbumes. Código HTTP: {codigo}")


def buscar_album():
    album_id = _pedir_entero("Ingrese el ID del álbum (1 - 100): ", minimo=1, maximo=100)
    dato, codigo = obtener_album_por_id(album_id)
    if dato:
        print(f"\nÁlbum encontrado (HTTP {codigo}):")
        _mostrar_tabla_albums([dato])
    else:
        print(f"No se encontró el álbum con ID {album_id}. Código HTTP: {codigo}")


def registrar_album():
    print("\n--- Crear nuevo álbum ---")
    user_id = _pedir_entero("ID del usuario (1 - 10): ", minimo=1, maximo=10)
    title = _pedir_texto("Título del álbum: ")

    creado, codigo = crear_album(user_id, title)
    if creado:
        print(f"\nÁlbum creado exitosamente (HTTP {codigo}):")
        _mostrar_tabla_albums([creado])
    else:
        print(f"Error al crear el álbum. Código HTTP: {codigo}")


def editar_album():
    print("\n--- Actualizar álbum ---")
    album_id = _pedir_entero("ID del álbum a actualizar (1 - 100): ", minimo=1, maximo=100)
    user_id = _pedir_entero("Nuevo ID del usuario (1 - 10): ", minimo=1, maximo=10)
    title = _pedir_texto("Nuevo título del álbum: ")

    actualizado, codigo = actualizar_album(album_id, user_id, title)
    if actualizado:
        print(f"\nÁlbum actualizado exitosamente (HTTP {codigo}):")
        _mostrar_tabla_albums([actualizado])
    else:
        print(f"Error al actualizar el álbum. Código HTTP: {codigo}")


def borrar_album():
    print("\n--- Eliminar álbum ---")
    album_id = _pedir_entero("ID del álbum a eliminar (1 - 100): ", minimo=1, maximo=100)
    eliminado, codigo = eliminar_album(album_id)
    if eliminado:
        print(f"Álbum {album_id} eliminado correctamente (HTTP {codigo}).")
    else:
        print(f"No se pudo eliminar el álbum {album_id}. Código HTTP: {codigo}")