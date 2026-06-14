DROP DATABASE IF EXISTS deportes_ucu;
CREATE DATABASE deportes_ucu;
USE deportes_ucu;


# Tablitas
CREATE TABLE Estudiante (
    documento VARCHAR(20) PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    carrera VARCHAR(100) NOT NULL,
    facultad VARCHAR(100) NOT NULL
);

CREATE TABLE Disciplina (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE Espacio (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion VARCHAR(255)
);

CREATE TABLE Actividad (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(150) NOT NULL,
    disciplina_id INT NOT NULL,
    espacio_id INT NOT NULL,
    cupo_maximo INT NOT NULL CHECK (cupo_maximo > 0),
    dia VARCHAR(20) NOT NULL,
    horario TIME NOT NULL,
    estado ENUM('abierta','cerrada','finalizada','cancelada') DEFAULT 'abierta',
    FOREIGN KEY (disciplina_id) REFERENCES Disciplina(id),
    FOREIGN KEY (espacio_id) REFERENCES Espacio(id)
);

CREATE TABLE Inscripcion (
    id INT AUTO_INCREMENT PRIMARY KEY,
    estudiante_doc VARCHAR(20) NOT NULL,
    actividad_id INT NOT NULL,
    estado ENUM('confirmada','espera') NOT NULL,
    fecha_inscripcion DATETIME DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (estudiante_doc, actividad_id),
    FOREIGN KEY (estudiante_doc) REFERENCES Estudiante(documento),
    FOREIGN KEY (actividad_id) REFERENCES Actividad(id)
);

CREATE TABLE Asistencia (
    id INT AUTO_INCREMENT PRIMARY KEY,
    inscripcion_id INT NOT NULL,
    fecha DATE NOT NULL,
    UNIQUE (inscripcion_id, fecha),
    FOREIGN KEY (inscripcion_id) REFERENCES Inscripcion(id)
);


# Inserciones de datos iniiales
INSERT INTO Disciplina (nombre) VALUES
('Fútbol'), ('Básquetbol'), ('Atletismo'), ('Vóleibol'), ('Yoga'), ('Funcional'), ('Gimnasio');

INSERT INTO Espacio (nombre, descripcion) VALUES
('Cancha A', 'Cancha de fútbol principal'),
('Gimnasio Central', 'Gimnasio cubierto'),
('Pista Atletismo', 'Pista exterior');

INSERT INTO Actividad (nombre, disciplina_id, espacio_id, cupo_maximo, dia, horario, estado) VALUES
('Fútbol recreativo mixto', 1, 1, 3, 'Lunes', '18:00:00', 'abierta'),
('Funcional turno mañana', 6, 2, 2, 'Martes', '08:00:00', 'abierta'),
('Atletismo inicial', 3, 3, 10, 'Miércoles', '17:00:00', 'abierta'),
('Yoga relajación', 5, 2, 5, 'Viernes', '19:00:00', 'cerrada');

INSERT INTO Estudiante VALUES
('12345678', 'Ana', 'García', 'ana@ucu.edu.uy', 'Ingeniería', 'Facultad de Ingeniería'),
('87654321', 'Bruno', 'López', 'bruno@ucu.edu.uy', 'Medicina', 'Facultad de Medicina'),
('11111111', 'Carla', 'Martínez', 'carla@ucu.edu.uy', 'Derecho', 'Facultad de Derecho'),
('22222222', 'Diego', 'Fernández', 'diego@ucu.edu.uy', 'Ingeniería', 'Facultad de Ingeniería'),
('33333333', 'Laura', 'Rodríguez', 'laura@ucu.edu.uy', 'Psicología', 'Facultad de Psicología'),
('44444444', 'Mateo', 'González', 'mateo@ucu.edu.uy', 'Medicina', 'Facultad de Medicina'),
('55555555', 'Sofía', 'Pérez', 'sofia@ucu.edu.uy', 'Ingeniería', 'Facultad de Ingeniería');


INSERT INTO Inscripcion (estudiante_doc, actividad_id, estado) VALUES
('12345678', 1, 'confirmada'),
('87654321', 1, 'confirmada'),
('22222222', 1, 'confirmada'),
('33333333', 1, 'espera'),
('11111111', 3, 'confirmada'),
('44444444', 3, 'confirmada'),
('55555555', 3, 'confirmada');

INSERT INTO Asistencia (inscripcion_id, fecha) VALUES
(1, '2026-06-01'), (1, '2026-06-08'), (1, '2026-06-14'),
(2, '2026-06-01'), (2, '2026-06-08'), (2, '2026-06-14');