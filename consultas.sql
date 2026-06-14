USE deportes_ucu;

# 1. Actividades con más inscriptos confirmados
SELECT a.nombre, COUNT(*) AS total
FROM Inscripcion i JOIN Actividad a ON i.actividad_id = a.id
WHERE i.estado = 'confirmada'
GROUP BY a.id, a.nombre ORDER BY total DESC;

# 2. Actividades con cupos disponibles
SELECT a.nombre, a.cupo_maximo,
       COALESCE(SUM(i.estado = 'confirmada'), 0) AS confirmados,
       a.cupo_maximo - COALESCE(SUM(i.estado = 'confirmada'), 0) AS disponibles
FROM Actividad a
LEFT JOIN Inscripcion i ON a.id = i.actividad_id
WHERE a.estado = 'abierta'
GROUP BY a.id, a.nombre, a.cupo_maximo
HAVING disponibles > 0;

# 3. Inscriptos por disciplina
SELECT d.nombre, COUNT(i.id) AS total
FROM Disciplina d
LEFT JOIN Actividad a ON d.id = a.disciplina_id
LEFT JOIN Inscripcion i ON a.id = i.actividad_id
GROUP BY d.id, d.nombre ORDER BY total DESC;

# 4. Inscriptos por carrera/facultad
SELECT e.carrera, e.facultad, COUNT(i.id) AS total
FROM Estudiante e
LEFT JOIN Inscripcion i ON e.documento = i.estudiante_doc
GROUP BY e.carrera, e.facultad ORDER BY total DESC;

# 5. Porcentaje de ocupación por actividad
SELECT a.nombre, a.cupo_maximo,
       COALESCE(SUM(i.estado = 'confirmada'), 0) AS confirmados,
       ROUND(COALESCE(SUM(i.estado = 'confirmada'), 0) * 100.0 / a.cupo_maximo, 1) AS porcentaje_ocupacion
FROM Actividad a
LEFT JOIN Inscripcion i ON a.id = i.actividad_id
GROUP BY a.id, a.nombre, a.cupo_maximo;

# 6. Porcentaje de asistencia por actividad
SELECT a.nombre,
       COUNT(DISTINCT i.id) AS confirmados,
       COUNT(DISTINCT ast.id) AS asistencias,
       CASE WHEN COUNT(DISTINCT i.id) > 0
            THEN ROUND(COUNT(DISTINCT ast.id) * 100.0 / COUNT(DISTINCT i.id), 1)
            ELSE 0 END AS porcentaje_asistencia
FROM Actividad a
LEFT JOIN Inscripcion i ON a.id = i.actividad_id AND i.estado = 'confirmada'
LEFT JOIN Asistencia ast ON i.id = ast.inscripcion_id
GROUP BY a.id, a.nombre;

#7. Estudiantes con 3 o más inasistencias
SELECT e.nombre, e.apellido, e.documento, COUNT(*) AS inasistencias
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
HAVING inasistencias >= 3;

# 8. Actividades sin inscriptos
SELECT a.nombre FROM Actividad a
LEFT JOIN Inscripcion i ON a.id = i.actividad_id
WHERE i.id IS NULL;

# 9. Disciplinas sin actividades abiertas
SELECT d.nombre FROM Disciplina d
WHERE d.id NOT IN (SELECT disciplina_id FROM Actividad WHERE estado = 'abierta');

# 10. Estudiantes inscriptos en más de una actividad
SELECT e.nombre, e.apellido, COUNT(i.id) AS total_actividades
FROM Estudiante e
JOIN Inscripcion i ON e.documento = i.estudiante_doc
GROUP BY e.documento, e.nombre, e.apellido
HAVING total_actividades > 1 ORDER BY total_actividades DESC;