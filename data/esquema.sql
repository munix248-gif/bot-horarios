-- Base de datos de horarios (SQLite). Crear con: sqlite3 data/horarios.db < data/esquema.sql
CREATE TABLE IF NOT EXISTS clases (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  grupo TEXT NOT NULL,          -- ej. ISC 7A
  materia TEXT NOT NULL,
  salon TEXT NOT NULL,
  dia TEXT NOT NULL,            -- lunes ... viernes
  hora_inicio TEXT NOT NULL,    -- HH:MM
  hora_fin TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS ix_clases_grupo_dia ON clases (grupo, dia);
CREATE INDEX IF NOT EXISTS ix_clases_salon_dia ON clases (salon, dia);

-- Datos de ejemplo
INSERT INTO clases (grupo, materia, salon, dia, hora_inicio, hora_fin) VALUES
('ISC 7A', 'Taller de Bases de Datos', 'Lab. C3', 'martes', '07:00', '08:40'),
('ISC 7A', 'Sistemas Operativos', 'B12', 'martes', '08:40', '10:20'),
('ISC 7A', 'Ingeniería de Software', 'B07', 'martes', '11:00', '12:40'),
('ISC 7A', 'Redes de Computadoras', 'Lab. R1', 'martes', '12:40', '14:20'),
('ISC 7A', 'Programación Web', 'Lab. C1', 'lunes', '07:00', '08:40');
