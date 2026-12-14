from auxiliares.menus import MENU_PRINCIPAL, obtener_submenu_crud
from presentación.presentacion_posts import (
    listar_posts,
    buscar_post,
    registrar_post,
    editar_post,
    borrar_post,
)
from presentación.presentacion_comments import (
    listar_comments,
    buscar_comment,
    registrar_comment,
    editar_comment,
    borrar_comment,
)
from presentación.presentacion_albums import (
    listar_albums,
    buscar_album,
    registrar_album,
    editar_album,
    borrar_album,
)
from presentación.presentacion_photos import (
    listar_photos,
    buscar_photo,
    registrar_photo,
    editar_photo,
    borrar_photo,
)
from presentación.presentacion_todos import (
    listar_todos,
    buscar_todo,
    registrar_todo,
    editar_todo,
    borrar_todo,
)
from presentación.presentacion_users import (
    listar_users,
    buscar_user,
    registrar_user,
    editar_user,
    borrar_user,
)


def _ejecutar_submenu(nombre: str, fn_listar, fn_buscar, fn_crear, fn_editar, fn_borrar):
    while True:
        print(obtener_submenu_crud(nombre))
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            fn_listar()
        elif opcion == "2":
            fn_buscar()
        elif opcion == "3":
            fn_crear()
        elif opcion == "4":
            fn_editar()
        elif opcion == "5":
            fn_borrar()
        elif opcion == "6":
            break
        else:
            print("Opción inválida. Intente nuevamente.")


def ejecutar_menu_principal():
    while True:
        print(MENU_PRINCIPAL)
        opcion = input("Seleccione un grupo de datos: ").strip()

        if opcion == "1":
            _ejecutar_submenu(
                "posts",
                listar_posts,
                buscar_post,
                registrar_post,
                editar_post,
                borrar_post,
            )
        elif opcion == "2":
            _ejecutar_submenu(
                "comments",
                listar_comments,
                buscar_comment,
                registrar_comment,
                editar_comment,
                borrar_comment,
            )
        elif opcion == "3":
            _ejecutar_submenu(
                "albums",
                listar_albums,
                buscar_album,
                registrar_album,
                editar_album,
                borrar_album,
            )
        elif opcion == "4":
            _ejecutar_submenu(
                "photos",
                listar_photos,
                buscar_photo,
                registrar_photo,
                editar_photo,
                borrar_photo,
            )
        elif opcion == "5":
            _ejecutar_submenu(
                "todos",
                listar_todos,
                buscar_todo,
                registrar_todo,
                editar_todo,
                borrar_todo,
            )
        elif opcion == "6":
            _ejecutar_submenu(
                "users",
                listar_users,
                buscar_user,
                registrar_user,
                editar_user,
                borrar_user,
            )
        elif opcion == "0":
            print("Saliendo de la aplicación...")
            break
        else:
            print("Opción inválida. Ingrese un número del menú.")