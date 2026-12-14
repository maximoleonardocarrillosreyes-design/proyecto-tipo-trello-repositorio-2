MENU_PRINCIPAL = """
=== BIENVENIDO AL MENÚ PRINCIPAL ===
1. posts
2. comments
3. albums
4. photos
5. todos
6. users
0. Salir
"""


def obtener_submenu_crud(nombre_recurso: str) -> str:
    return f"""
=== GESTIÓN DE {nombre_recurso.upper()} ===
1. Consultar todos 
2. Consultar por ID 
4. Actualizar existente 
5. Eliminar 
6. Volver al menú principal
"""