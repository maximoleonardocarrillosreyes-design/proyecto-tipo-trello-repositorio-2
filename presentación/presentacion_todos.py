from prettytable import PrettyTable
from negocio.negocio_todos import (
    obtener_todos_todos,
    obtener_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo,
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


def _pedir_booleano(mensaje: str) -> bool:
    while True:
        valor = input(mensaje).strip().lower()
        if valor in ("s", "si", "sí", "true", "1"):
            return True
        if valor in ("n", "no", "false", "0"):
            return False
        print("Ingrese 's' para completado o 'n' para pendiente.")


def _mostrar_tabla_todos(lista_todos: list[dict]):
    tabla = PrettyTable()
    tabla.field_names = ["ID", "User ID", "Título", "Completado"]
    tabla.align["Título"] = "l"

    for item in lista_todos:
        titulo = item.get("title", "")
        if len(titulo) > 55:
            titulo = titulo[:52] + "..."
        completado = bool(item.get("completed", False))
        estado = "Sí (True)" if completado else "No (False)"

        tabla.add_row([
            item.get("id"),
            item.get("userId"),
            titulo,
            estado,
        ])
    print(tabla)


def listar_todos():
    datos, codigo = obtener_todos_todos()
    if datos is not None:
        print(f"\nConsulta exitosa (HTTP {codigo}). Total de tareas (todos): {len(datos)}")
        _mostrar_tabla_todos(datos[:20])
        if len(datos) > 20:
            print("(Mostrando los primeros 20 registros para facilitar la lectura)")
    else:
        print(f"No se pudieron obtener las tareas. Código HTTP: {codigo}")


def buscar_todo():
    todo_id = _pedir_entero("Ingrese el ID de la tarea (1 - 200): ", minimo=1, maximo=200)
    dato, codigo = obtener_todo_por_id(todo_id)
    if dato:
        print(f"\nTarea encontrada (HTTP {codigo}):")
        _mostrar_tabla_todos([dato])
    else:
        print(f"No se encontró la tarea con ID {todo_id}. Código HTTP: {codigo}")


def registrar_todo():
    print("\n--- Crear nueva tarea (todo) ---")
    user_id = _pedir_entero("ID del usuario (1 - 10): ", minimo=1, maximo=10)
    title = _pedir_texto("Título de la tarea: ")
    completed = _pedir_booleano("¿Está completada? (s/n): ")

    creado, codigo = crear_todo(user_id, title, completed)
    if creado:
        print(f"\nTarea creada exitosamente (HTTP {codigo}):")
        _mostrar_tabla_todos([creado])
    else:
        print(f"Error al crear la tarea. Código HTTP: {codigo}")


def editar_todo():
    print("\n--- Actualizar tarea (todo) ---")
    todo_id = _pedir_entero("ID de la tarea a actualizar (1 - 200): ", minimo=1, maximo=200)
    user_id = _pedir_entero("Nuevo ID del usuario (1 - 10): ", minimo=1, maximo=10)
    title = _pedir_texto("Nuevo título de la tarea: ")
    completed = _pedir_booleano("¿Está completada? (s/n): ")

    actualizado, codigo = actualizar_todo(todo_id, user_id, title, completed)
    if actualizado:
        print(f"\nTarea actualizada exitosamente (HTTP {codigo}):")
        _mostrar_tabla_todos([actualizado])
    else:
        print(f"Error al actualizar la tarea. Código HTTP: {codigo}")


def borrar_todo():
    print("\n--- Eliminar tarea (todo) ---")
    todo_id = _pedir_entero("ID de la tarea a eliminar (1 - 200): ", minimo=1, maximo=200)
    eliminado, codigo = eliminar_todo(todo_id)
    if eliminado:
        print(f"Tarea {todo_id} eliminada correctamente (HTTP {codigo}).")
    else:
        print(f"No se pudo eliminar la tarea {todo_id}. Código HTTP: {codigo}")