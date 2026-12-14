from prettytable import PrettyTable
from negocio.negocio_photos import (
    obtener_todas_photos,
    obtener_photo_por_id,
    crear_photo,
    actualizar_photo,
    eliminar_photo,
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


def _recortar(texto: str, limite: int) -> str:
    texto = texto or ""
    if len(texto) <= limite:
        return texto
    return texto[: limite - 3] + "..."


def _mostrar_tabla_photos(lista_photos: list[dict]):
    tabla = PrettyTable()
    tabla.field_names = ["ID", "Album ID", "Título", "URL", "Thumbnail"]
    tabla.align["Título"] = "l"
    tabla.align["URL"] = "l"
    tabla.align["Thumbnail"] = "l"

    for item in lista_photos:
        tabla.add_row([
            item.get("id"),
            item.get("albumId"),
            _recortar(item.get("title", ""), 30),
            _recortar(item.get("url", ""), 28),
            _recortar(item.get("thumbnailUrl", ""), 28),
        ])
    print(tabla)


def listar_photos():
    datos, codigo = obtener_todas_photos()
    if datos is not None:
        print(f"\nConsulta exitosa (HTTP {codigo}). Total de fotos: {len(datos)}")
        _mostrar_tabla_photos(datos[:20])
        if len(datos) > 20:
            print("(Mostrando los primeros 20 registros para facilitar la lectura)")
    else:
        print(f"No se pudieron obtener las fotos. Código HTTP: {codigo}")


def buscar_photo():
    photo_id = _pedir_entero("Ingrese el ID de la foto (1 - 5000): ", minimo=1, maximo=5000)
    dato, codigo = obtener_photo_por_id(photo_id)
    if dato:
        print(f"\nFoto encontrada (HTTP {codigo}):")
        _mostrar_tabla_photos([dato])
        print(f"URL completa: {dato.get('url')}")
        print(f"Thumbnail completa: {dato.get('thumbnailUrl')}\n")
    else:
        print(f"No se encontró la foto con ID {photo_id}. Código HTTP: {codigo}")


def registrar_photo():
    print("\n--- Crear nueva foto ---")
    album_id = _pedir_entero("ID del álbum (1 - 100): ", minimo=1, maximo=100)
    title = _pedir_texto("Título de la foto: ")
    url = _pedir_texto("URL de la foto: ")
    thumbnail_url = _pedir_texto("URL de miniatura (thumbnailUrl): ")

    creado, codigo = crear_photo(album_id, title, url, thumbnail_url)
    if creado:
        print(f"\nFoto creada exitosamente (HTTP {codigo}):")
        _mostrar_tabla_photos([creado])
    else:
        print(f"Error al crear la foto. Código HTTP: {codigo}")


def editar_photo():
    print("\n--- Actualizar foto ---")
    photo_id = _pedir_entero("ID de la foto a actualizar (1 - 5000): ", minimo=1, maximo=5000)
    album_id = _pedir_entero("Nuevo ID del álbum (1 - 100): ", minimo=1, maximo=100)
    title = _pedir_texto("Nuevo título de la foto: ")
    url = _pedir_texto("Nueva URL de la foto: ")
    thumbnail_url = _pedir_texto("Nueva URL de miniatura (thumbnailUrl): ")

    actualizado, codigo = actualizar_photo(photo_id, album_id, title, url, thumbnail_url)
    if actualizado:
        print(f"\nFoto actualizada exitosamente (HTTP {codigo}):")
        _mostrar_tabla_photos([actualizado])
    else:
        print(f"Error al actualizar la foto. Código HTTP: {codigo}")


def borrar_photo():
    print("\n--- Eliminar foto ---")
    photo_id = _pedir_entero("ID de la foto a eliminar (1 - 5000): ", minimo=1, maximo=5000)
    eliminado, codigo = eliminar_photo(photo_id)
    if eliminado:
        print(f"Foto {photo_id} eliminada correctamente (HTTP {codigo}).")
    else:
        print(f"No se pudo eliminar la foto {photo_id}. Código HTTP: {codigo}")