import mysql.connector
from datetime import date

def get_conn():
    return mysql.connector.connect(
        host='localhost', port=3306,
        user='root', password='root01',
        database='deportes_ucu'
    )

def ejecutar(query, params=(), fetch=False, commit=False):
    conn = get_conn()
    cur = conn.cursor()
    try:
        cur.execute(query, params)
        result = cur.fetchall() if fetch else None
        if commit:
            conn.commit()
        return result
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        cur.close()
        conn.close()

# ---- ESTUDIANTES ----
def listar_estudiantes():
    rows = ejecutar("SELECT documento, nombre, apellido, email, carrera, facultad FROM Estudiante", fetch=True)
    print("\n--- ESTUDIANTES ---")
    if not rows: print("  (sin registros)")
    for r in rows:
        print(f"  [{r[0]}] {r[1]} {r[2]} | {r[3]} | {r[4]} | {r[5]}")

def agregar_estudiante():
    doc = input("Documento: ").strip()
    nombre = input("Nombre: ").strip()
    apellido = input("Apellido: ").strip()
    email = input("Email: ").strip()
    carrera = input("Carrera: ").strip()
    facultad = input("Facultad: ").strip()
    try:
        ejecutar("INSERT INTO Estudiante VALUES (%s,%s,%s,%s,%s,%s)",
                 (doc, nombre, apellido, email, carrera, facultad), commit=True)
        print("Estudiante agregado.")
    except Exception as e:
        print(f"Error: {e}")

def modificar_estudiante():
    listar_estudiantes()
    doc = input("Documento a modificar: ").strip()
    email = input("Nuevo email: ").strip()
    carrera = input("Nueva carrera: ").strip()
    facultad = input("Nueva facultad: ").strip()
    ejecutar("UPDATE Estudiante SET email=%s, carrera=%s, facultad=%s WHERE documento=%s",
             (email, carrera, facultad, doc), commit=True)
    print("Estudiante actualizado.")

def eliminar_estudiante():
    listar_estudiantes()
    doc = input("Documento a eliminar: ").strip()
    ejecutar("DELETE FROM Estudiante WHERE documento=%s", (doc,), commit=True)
    print("Estudiante eliminado.")

def menu_estudiantes():
    while True:
        print("\n[ESTUDIANTES] 1.Listar  2.Agregar  3.Modificar  4.Eliminar  0.Volver")
        op = input("Opción: ").strip()
        if op == '1': listar_estudiantes()
        elif op == '2': agregar_estudiante()
        elif op == '3': modificar_estudiante()
        elif op == '4': eliminar_estudiante()
        elif op == '0': break

# ---- DISCIPLINAS ----
def listar_disciplinas():
    rows = ejecutar("SELECT id, nombre FROM Disciplina", fetch=True)
    print("\n--- DISCIPLINAS ---")
    for r in rows: print(f"  {r[0]}. {r[1]}")

def agregar_disciplina():
    nombre = input("Nombre: ").strip()
    try:
        ejecutar("INSERT INTO Disciplina (nombre) VALUES (%s)", (nombre,), commit=True)
        print("Disciplina agregada.")
    except Exception as e:
        print(f"Error: {e}")

def modificar_disciplina():
    listar_disciplinas()
    id_ = input("ID a modificar: ").strip()
    nombre = input("Nuevo nombre: ").strip()
    ejecutar("UPDATE Disciplina SET nombre=%s WHERE id=%s", (nombre, id_), commit=True)
    print("Disciplina actualizada.")

def eliminar_disciplina():
    listar_disciplinas()
    id_ = input("ID a eliminar: ").strip()
    ejecutar("DELETE FROM Disciplina WHERE id=%s", (id_,), commit=True)
    print("Disciplina eliminada.")

def menu_disciplinas():
    while True:
        print("\n[DISCIPLINAS] 1.Listar  2.Agregar  3.Modificar  4.Eliminar  0.Volver")
        op = input("Opción: ").strip()
        if op == '1': listar_disciplinas()
        elif op == '2': agregar_disciplina()
        elif op == '3': modificar_disciplina()
        elif op == '4': eliminar_disciplina()
        elif op == '0': break

# ---- ESPACIOS ----
def listar_espacios():
    rows = ejecutar("SELECT id, nombre, descripcion FROM Espacio", fetch=True)
    print("\n--- ESPACIOS ---")
    for r in rows: print(f"  {r[0]}. {r[1]} - {r[2]}")

def agregar_espacio():
    nombre = input("Nombre: ").strip()
    desc = input("Descripción: ").strip()
    ejecutar("INSERT INTO Espacio (nombre, descripcion) VALUES (%s,%s)", (nombre, desc), commit=True)
    print("Espacio agregado.")

def modificar_espacio():
    listar_espacios()
    id_ = input("ID a modificar: ").strip()
    nombre = input("Nuevo nombre: ").strip()
    desc = input("Nueva descripción: ").strip()
    ejecutar("UPDATE Espacio SET nombre=%s, descripcion=%s WHERE id=%s", (nombre, desc, id_), commit=True)
    print("Espacio actualizado.")

def eliminar_espacio():
    listar_espacios()
    id_ = input("ID a eliminar: ").strip()
    ejecutar("DELETE FROM Espacio WHERE id=%s", (id_,), commit=True)
    print("Espacio eliminado.")

def menu_espacios():
    while True:
        print("\n[ESPACIOS] 1.Listar  2.Agregar  3.Modificar  4.Eliminar  0.Volver")
        op = input("Opción: ").strip()
        if op == '1': listar_espacios()
        elif op == '2': agregar_espacio()
        elif op == '3': modificar_espacio()
        elif op == '4': eliminar_espacio()
        elif op == '0': break

# ---- ACTIVIDADES ----
def listar_actividades():
    rows = ejecutar("""
        SELECT a.id, a.nombre, d.nombre, e.nombre, a.cupo_maximo, a.dia, a.horario, a.estado
        FROM Actividad a
        JOIN Disciplina d ON a.disciplina_id = d.id
        JOIN Espacio e ON a.espacio_id = e.id
    """, fetch=True)
    print("\n--- ACTIVIDADES ---")
    for r in rows:
        print(f"  {r[0]}. {r[1]} | {r[2]} | {r[3]} | cupo:{r[4]} | {r[5]} {r[6]} | [{r[7]}]")

def agregar_actividad():
    nombre = input("Nombre: ").strip()
    listar_disciplinas()
    disc_id = input("ID Disciplina: ").strip()
    listar_espacios()
    esp_id = input("ID Espacio: ").strip()
    cupo = input("Cupo máximo: ").strip()
    dia = input("Día (ej: Lunes): ").strip()
    horario = input("Horario (HH:MM): ").strip()
    try:
        ejecutar(
            "INSERT INTO Actividad (nombre,disciplina_id,espacio_id,cupo_maximo,dia,horario) VALUES (%s,%s,%s,%s,%s,%s)",
            (nombre, disc_id, esp_id, cupo, dia, horario), commit=True)
        print("Actividad creada.")
    except Exception as e:
        print(f"Error: {e}")

def modificar_actividad():
    listar_actividades()
    id_ = input("ID a modificar: ").strip()
    print("Estados: abierta / cerrada / finalizada / cancelada")
    estado = input("Nuevo estado: ").strip()
    cupo = input("Nuevo cupo máximo: ").strip()
    ejecutar("UPDATE Actividad SET estado=%s, cupo_maximo=%s WHERE id=%s", (estado, cupo, id_), commit=True)
    print("Actividad actualizada.")

def eliminar_actividad():
    listar_actividades()
    id_ = input("ID a eliminar: ").strip()
    ejecutar("DELETE FROM Actividad WHERE id=%s", (id_,), commit=True)
    print("Actividad eliminada.")

def menu_actividades():
    while True:
        print("\n[ACTIVIDADES] 1.Listar  2.Agregar  3.Modificar  4.Eliminar  0.Volver")
        op = input("Opción: ").strip()
        if op == '1': listar_actividades()
        elif op == '2': agregar_actividad()
        elif op == '3': modificar_actividad()
        elif op == '4': eliminar_actividad()
        elif op == '0': break

# ---- INSCRIPCIONES ----
def inscribir():
    listar_actividades()
    act_id = input("ID Actividad: ").strip()
    listar_estudiantes()
    doc = input("Documento estudiante: ").strip()

    conn = get_conn()
    cur = conn.cursor()
    try:
        cur.execute("SELECT estado, cupo_maximo FROM Actividad WHERE id=%s", (act_id,))
        actividad = cur.fetchone()
        if not actividad:
            print("Actividad no encontrada."); return
        if actividad[0] != 'abierta':
            print(f"La actividad está '{actividad[0]}'. No se aceptan inscripciones."); return

        cur.execute("SELECT id FROM Inscripcion WHERE estudiante_doc=%s AND actividad_id=%s", (doc, act_id))
        if cur.fetchone():
            print("El estudiante ya está inscripto en esta actividad."); return

        cur.execute("SELECT COUNT(*) FROM Inscripcion WHERE actividad_id=%s AND estado='confirmada'", (act_id,))
        confirmados = cur.fetchone()[0]
        estado_insc = 'confirmada' if confirmados < actividad[1] else 'espera'

        cur.execute("INSERT INTO Inscripcion (estudiante_doc, actividad_id, estado) VALUES (%s,%s,%s)",
                    (doc, act_id, estado_insc))
        conn.commit()
        print(f"Inscripción registrada como: {estado_insc}")
    except Exception as e:
        conn.rollback()
        print(f"Error: {e}")
    finally:
        cur.close(); conn.close()

def ver_inscripciones():
    rows = ejecutar("""
        SELECT i.id, e.nombre, e.apellido, a.nombre, i.estado, i.fecha_inscripcion
        FROM Inscripcion i
        JOIN Estudiante e ON i.estudiante_doc = e.documento
        JOIN Actividad a ON i.actividad_id = a.id
        ORDER BY a.nombre, i.estado
    """, fetch=True)
    print("\n--- INSCRIPCIONES ---")
    if not rows: print("  (sin registros)")
    for r in rows: print(f"  [{r[0]}] {r[1]} {r[2]} | {r[3]} | {r[4]} | {r[5]}")

def menu_inscripciones():
    while True:
        print("\n[INSCRIPCIONES] 1.Inscribir  2.Ver inscripciones  0.Volver")
        op = input("Opción: ").strip()
        if op == '1': inscribir()
        elif op == '2': ver_inscripciones()
        elif op == '0': break

# ---- ASISTENCIAS ----
def registrar_asistencia():
    listar_actividades()
    act_id = input("ID Actividad: ").strip()
    listar_estudiantes()
    doc = input("Documento estudiante: ").strip()
    fecha_input = input("Fecha (YYYY-MM-DD) [Enter para hoy]: ").strip()
    fecha = fecha_input if fecha_input else date.today().isoformat()

    conn = get_conn()
    cur = conn.cursor()
    try:
        cur.execute(
            "SELECT id FROM Inscripcion WHERE estudiante_doc=%s AND actividad_id=%s AND estado='confirmada'",
            (doc, act_id))
        insc = cur.fetchone()
        if not insc:
            print("El estudiante no tiene inscripción confirmada en esta actividad."); return
        cur.execute("INSERT INTO Asistencia (inscripcion_id, fecha) VALUES (%s,%s)", (insc[0], fecha))
        conn.commit()
        print("Asistencia registrada.")
    except Exception as e:
        conn.rollback()
        print(f"Error: {e}")
    finally:
        cur.close(); conn.close()

def ver_asistencias():
    rows = ejecutar("""
        SELECT e.nombre, e.apellido, a.nombre, ast.fecha
        FROM Asistencia ast
        JOIN Inscripcion i ON ast.inscripcion_id = i.id
        JOIN Estudiante e ON i.estudiante_doc = e.documento
        JOIN Actividad a ON i.actividad_id = a.id
        ORDER BY ast.fecha DESC
    """, fetch=True)
    print("\n--- ASISTENCIAS ---")
    if not rows: print("  (sin registros)")
    for r in rows: print(f"  {r[0]} {r[1]} | {r[2]} | {r[3]}")

def menu_asistencias():
    while True:
        print("\n[ASISTENCIAS] 1.Registrar  2.Ver asistencias  0.Volver")
        op = input("Opción: ").strip()
        if op == '1': registrar_asistencia()
        elif op == '2': ver_asistencias()
        elif op == '0': break

# ---- CONSULTAS ----
def consultas():
    while True:
        print("""
[CONSULTAS]
1.  Actividades con más inscriptos confirmados
2.  Actividades con cupos disponibles
3.  Inscriptos por disciplina
4.  Inscriptos por carrera/facultad
5.  Porcentaje de ocupación por actividad
6.  Porcentaje de asistencia por actividad
7.  Estudiantes con 3 o más inasistencias
8.  Actividades sin inscriptos
9.  Disciplinas sin actividades abiertas
10. Estudiantes inscriptos en más de una actividad
0.  Volver
        """)
        op = input("Opción: ").strip()

        if op == '1':
            rows = ejecutar("""
                SELECT a.nombre, COUNT(*) as total
                FROM Inscripcion i JOIN Actividad a ON i.actividad_id = a.id
                WHERE i.estado = 'confirmada'
                GROUP BY a.id, a.nombre ORDER BY total DESC
            """, fetch=True)
            for r in rows: print(f"  {r[0]}: {r[1]} inscriptos")

        elif op == '2':
            rows = ejecutar("""
                SELECT a.nombre, a.cupo_maximo,
                       COALESCE(SUM(i.estado = 'confirmada'), 0) as confirmados,
                       a.cupo_maximo - COALESCE(SUM(i.estado = 'confirmada'), 0) as disponibles
                FROM Actividad a
                LEFT JOIN Inscripcion i ON a.id = i.actividad_id
                WHERE a.estado = 'abierta'
                GROUP BY a.id, a.nombre, a.cupo_maximo
                HAVING disponibles > 0
            """, fetch=True)
            for r in rows: print(f"  {r[0]}: {r[3]} cupos disponibles de {r[1]}")

        elif op == '3':
            rows = ejecutar("""
                SELECT d.nombre, COUNT(i.id) as total
                FROM Disciplina d
                LEFT JOIN Actividad a ON d.id = a.disciplina_id
                LEFT JOIN Inscripcion i ON a.id = i.actividad_id
                GROUP BY d.id, d.nombre ORDER BY total DESC
            """, fetch=True)
            for r in rows: print(f"  {r[0]}: {r[1]} inscriptos")

        elif op == '4':
            rows = ejecutar("""
                SELECT e.carrera, e.facultad, COUNT(i.id) as total
                FROM Estudiante e
                LEFT JOIN Inscripcion i ON e.documento = i.estudiante_doc
                GROUP BY e.carrera, e.facultad ORDER BY total DESC
            """, fetch=True)
            for r in rows: print(f"  {r[0]} ({r[1]}): {r[2]} inscriptos")

        elif op == '5':
            rows = ejecutar("""
                SELECT a.nombre, a.cupo_maximo,
                       COALESCE(SUM(i.estado = 'confirmada'), 0) as confirmados,
                       ROUND(COALESCE(SUM(i.estado = 'confirmada'), 0) * 100.0 / a.cupo_maximo, 1) as pct
                FROM Actividad a
                LEFT JOIN Inscripcion i ON a.id = i.actividad_id
                GROUP BY a.id, a.nombre, a.cupo_maximo
            """, fetch=True)
            for r in rows: print(f"  {r[0]}: {r[3]}% ({r[2]}/{r[1]})")

        elif op == '6':
            rows = ejecutar("""
                SELECT a.nombre,
                       COUNT(DISTINCT i.id) as confirmados,
                       COUNT(DISTINCT ast.inscripcion_id) as asistencias,
                       CASE WHEN COUNT(DISTINCT i.id) > 0
                            THEN ROUND(COUNT(DISTINCT ast.inscripcion_id) * 100.0 / COUNT(DISTINCT i.id), 1)
                            ELSE 0 END as pct
                FROM Actividad a
                LEFT JOIN Inscripcion i ON a.id = i.actividad_id AND i.estado = 'confirmada'
                LEFT JOIN Asistencia ast ON i.id = ast.inscripcion_id
                GROUP BY a.id, a.nombre
            """, fetch=True)
            for r in rows: print(f"  {r[0]}: {r[3]}% ({r[2]}/{r[1]})")

        elif op == '7':
            rows = ejecutar("""
                SELECT e.nombre, e.apellido, e.documento, COUNT(*) as inasistencias
                FROM Estudiante e
                JOIN Inscripcion i ON e.documento = i.estudiante_doc AND i.estado = 'confirmada'
                JOIN (
                    SELECT DISTINCT i2.actividad_id, ast2.fecha
                    FROM Asistencia ast2
                    JOIN Inscripcion i2 ON ast2.inscripcion_id = i2.id
                ) sesiones ON sesiones.actividad_id = i.actividad_id
                LEFT JOIN Asistencia ast ON ast.inscripcion_id = i.id AND ast.fecha = sesiones.fecha
                WHERE ast.id IS NULL
                GROUP BY e.documento, e.nombre, e.apellido
                HAVING inasistencias >= 3
            """, fetch=True)
            if not rows: print("  Ningún estudiante con 3 o más inasistencias.")
            for r in rows: print(f"  {r[0]} {r[1]} ({r[2]}): {r[3]} inasistencias")

        elif op == '8':
            rows = ejecutar("""
                SELECT a.nombre FROM Actividad a
                LEFT JOIN Inscripcion i ON a.id = i.actividad_id
                WHERE i.id IS NULL
            """, fetch=True)
            if not rows: print("  Todas las actividades tienen inscriptos.")
            for r in rows: print(f"  {r[0]}")

        elif op == '9':
            rows = ejecutar("""
                SELECT d.nombre FROM Disciplina d
                WHERE d.id NOT IN (SELECT disciplina_id FROM Actividad WHERE estado = 'abierta')
            """, fetch=True)
            if not rows: print("  Todas las disciplinas tienen actividades abiertas.")
            for r in rows: print(f"  {r[0]}")

        elif op == '10':
            rows = ejecutar("""
                SELECT e.nombre, e.apellido, COUNT(i.id) as total
                FROM Estudiante e
                JOIN Inscripcion i ON e.documento = i.estudiante_doc
                GROUP BY e.documento, e.nombre, e.apellido
                HAVING total > 1 ORDER BY total DESC
            """, fetch=True)
            if not rows: print("  Ningún estudiante inscripto en más de una actividad.")
            for r in rows: print(f"  {r[0]} {r[1]}: {r[2]} actividades")

        elif op == '0':
            break

# ---- MAIN ----
def main():
    print("Conectando a la base de datos...")
    try:
        conn = get_conn()
        conn.close()
        print("Conexion exitosa.\n")
    except Exception as e:
        print(f"Error de conexion: {e}")
        return

    while True:
        print("""
=== SISTEMA DE GESTION DEPORTIVA UCU ===
1. Estudiantes
2. Disciplinas
3. Espacios
4. Actividades
5. Inscripciones
6. Asistencias
7. Consultas
0. Salir
        """)
        op = input("Opcion: ").strip()
        if op == '1': menu_estudiantes()
        elif op == '2': menu_disciplinas()
        elif op == '3': menu_espacios()
        elif op == '4': menu_actividades()
        elif op == '5': menu_inscripciones()
        elif op == '6': menu_asistencias()
        elif op == '7': consultas()
        elif op == '0': print("Chau."); break

if __name__ == '__main__':
    main()