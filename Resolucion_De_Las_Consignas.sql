USE TPI


-- Cinco consultas distintas para inserción de datos

-- Esta consulta primero verifica si no existe un registro con el "dni" 42603067 en la tabla "Docentes",
-- y si no existe, entonces inserta el nuevo registro.
INSERT INTO Docentes(dni, cuit_cuil, estado_civil, nombre, apellido, sexo, fecha_nacimiento, nacionalidad)
SELECT 42603067,'20-42603067-0','Soltero','Lautaro','Robales','Masculino','2000-03-31','Corrientes'
WHERE NOT EXISTS (SELECT 1 FROM Docentes WHERE dni = 42603067);

-- Esta consulta agrega un familiar al registro anteriormente insertado
INSERT INTO Familiares (dni, docente, nombre, apellido, fecha_nacimiento, tipo)
SELECT 987654321, d.dni, 'María', 'James', '1990-03-20', 'Esposa'
FROM Docentes d
WHERE d.apellido = 'Robales' AND d.nacionalidad = 'Corrientes';

-- Esta consulta simplemente ignorará la inserción si ya existe un registro con el mismo "id_os".
INSERT INTO Obra_Social (id_os, docente, tipo_personal, caracter, p_servicio, dependencia)
SELECT 1002, 42603067, 'Docente', 'Titular', 1, 'Ministerio de Educación'
WHERE NOT EXISTS (SELECT 1 FROM Obra_Social WHERE id_os = 1002);

-- Esta consulta asocia a la esposa con la obra social de sus docentes
-- (donde el docente es 'Titular') en la tabla "Se_Afilian"
INSERT INTO Se_Afilian (familiar, id_os)
SELECT f.dni, o.id_os
FROM Familiares f
JOIN Obra_Social o ON f.docente = o.docente
WHERE f.tipo = 'Esposa' AND o.caracter = 'Titular';

-- Esta consulta realiza la unión entre las tablas "Familiares" y "Obra_Social",
-- y luego verifica mediante una subconsulta si el registro a insertar no existe
-- previamente en la tabla "Se_Afilian".
-- Solo se insertarán los registros que no se encuentren duplicados.
INSERT INTO Se_Afilian (familiar, id_os)
SELECT f.dni, o.id_os
FROM Familiares f
JOIN Obra_Social o ON f.docente = o.docente
WHERE f.tipo = 'Hijo' AND o.caracter = 'Titular'
AND NOT EXISTS (
				SELECT 1
				FROM Se_Afilian
				WHERE familiar = f.dni AND id_os = o.id_os
);


-- Modificación de datos:

-- Actualiza la columna "estado_civil" de la tabla "Docentes" a 'Casado'
-- para aquellos docentes que tengan un familiar de tipo 'Esposa' en la tabla "Familiares".
UPDATE Docentes
SET estado_civil = 'Casado'
WHERE dni IN (
			SELECT d.dni
			FROM Docentes d
			JOIN Familiares f ON d.dni = f.docente
			WHERE f.tipo = 'Esposa'
);

-- Actualiza la columna "p_servicio" de la tabla "Obra_Social" incrementando su valor en 1
-- para aquellos registros donde el "docente" se encuentra en la lista de docentes con nacionalidad "Argentina".
UPDATE Obra_Social
SET p_servicio = p_servicio + 1
WHERE docente IN (
				SELECT d.dni
				FROM Docentes d
				WHERE d.nacionalidad = 'Argentina'
);

-- Actualiza la columna "fecha_nacimiento" de la tabla "Familiares" estableciendo el valor '1995-08-01'
-- para aquellos registros donde el "dni" del familiar se encuentra en la lista obtenida a través de la subconsulta.
UPDATE Familiares
SET fecha_nacimiento = '1995-08-01'
WHERE dni IN (
			SELECT f.dni
			FROM Familiares f
			JOIN Docentes d ON f.docente = d.dni
			WHERE d.sexo = 'Femenino' AND f.tipo = 'Hijo'
);

-- Actualiza la columna "id_os" de la tabla "Se_Afilian" asignando un nuevo valor,
-- el cual se obtiene de la tabla "Obra_Social" donde el "tipo_personal" es 'Docente' y el "caracter" es 'Titular'.
UPDATE Se_Afilian
SET id_os = (
			SELECT id_os
			FROM Obra_Social
			WHERE tipo_personal = 'Docente' AND caracter = 'Titular'
			)
			WHERE familiar IN (
								SELECT dni
								FROM Familiares
								WHERE tipo = 'Hijo'
);

-- Actualiza la columna "nacionalidad" de la tabla "Docentes" estableciendo el valor 'Argentino'
-- para aquellos docentes cuyo DNI se encuentre en la lista obtenida a través de la subconsulta.
UPDATE Docentes
SET nacionalidad = 'Argentino'
WHERE dni IN (
				SELECT docente
				FROM Obra_Social
				WHERE dependencia = 'Ministerio de Educación'
);


-- Eliminación de datos:

-- Elimina los registros de la tabla "Familiares" donde el "dni" del familiar
-- no se encuentra en la lista de "familiar" de la tabla "Se_Afilian".
DELETE FROM Familiares
WHERE dni NOT IN (
				SELECT familiar
				FROM Se_Afilian
);

-- Elimina de la tabla "Obra_Social" los registros donde el "id_os"
-- (identificador de la obra social) se encuentre en la lista obtenida a través de la subconsulta.
DELETE FROM Obra_Social
WHERE id_os IN (
				SELECT id_os
				FROM Se_Afilian
				WHERE familiar IN (
									SELECT dni
									FROM Familiares
									WHERE tipo = 'Cónyuge'
									)
);

-- Elimina de la tabla "Se_Afilian" los registros donde el "familiar" (DNI)
-- se encuentra en la lista obtenida a través de la subconsulta.
DELETE FROM Se_Afilian
WHERE familiar IN (
					SELECT dni
					FROM Familiares
					WHERE fecha_nacimiento < '1995-01-01'
);

-- Elimina de la tabla "Docentes" los registros donde el "dni" del docente
-- no se encuentra en la lista de "docente" de la tabla "Obra_Social".
DELETE FROM Docentes
WHERE dni NOT IN (
				SELECT docente
				FROM Obra_Social
);

-- Elimina de la tabla "Se_Afilian" los registros donde el "id_os" 
-- se encuentra en la lista obtenida a través de la subconsulta.
DELETE FROM Se_Afilian
WHERE id_os IN (
				SELECT id_os
				FROM Obra_Social
				WHERE p_servicio > 3
);


--------------------------------------------------------------------------------------------------------------------------
--------------------------------------------------------------------------------------------------------------------------
--------------------------------------------------------------------------------------------------------------------------


-- 1) Listado de docentes que viven en una provincia distinta de aquella en la que trabajan.
SELECT DISTINCT d.nombre, d.apellido
FROM Docentes d
JOIN Docente_Tiene_Direccion dtd ON d.dni = dtd.docente
JOIN Direcciones dir ON dtd.nro_piso_dpto = dir.nro_piso_dpto AND dtd.calle = dir.calle
JOIN Localidades loc ON dir.localidad = loc.cod_postal
WHERE loc.provincia NOT IN (SELECT loc_emp.provincia
							FROM Empleadores e
							JOIN Direcciones dir_emp ON e.nro_piso_dpto = dir_emp.nro_piso_dpto AND e.calle = dir_emp.calle
							JOIN Localidades loc_emp ON dir_emp.localidad = loc_emp.cod_postal
							);

-- 2) Listado de docentes que poseen títulos de posgrado y no realizan tareas de investigación.
SELECT DISTINCT d.nombre, d.apellido
FROM Docentes d
JOIN Docente_tiene_titulo dtt ON d.dni = dtt.docente
JOIN Titulos t ON dtt.id_titulo = t.id_titulo
LEFT JOIN Actividades_investigacion ai ON d.dni = ai.docente
WHERE t.nivel = 'Posgrado' AND ai.id IS NULL;

INSERT INTO Docentes (dni, cuit_cuil, estado_civil, nombre, apellido, sexo, fecha_nacimiento, nacionalidad)
VALUES 
(12355578, '20-12345678-9', 'Soltero', 'Juan', 'Pérez', 'Masculino', '1980-01-01', 'Argentina'),
(87654321, '20-87654321-0', 'Casado', 'Ana', 'Gómez', 'Femenino', '1985-02-02', 'Argentina'),
(11223344, '20-11223344-5', 'Soltero', 'Carlos', 'López', 'Masculino', '1975-03-03', 'Argentina');

INSERT INTO Titulos (id_titulo, nombre, nivel)
VALUES 
(8000, 'Maestría en Educación', 'Posgrado'),
(8001, 'Doctorado en Ciencias', 'Posgrado'),
(8002, 'Licenciatura en Matemáticas', 'Posgrado');

INSERT INTO Docente_tiene_titulo (docente, id_titulo, desde, hasta)
VALUES 
(12355578, 8000, '2010-01-01', NULL),
(87654321, 8001, '2012-01-01', NULL),
(11223344, 8002, '2005-01-01', NULL);


-- 2) Informar promedio de edad de los docentes que poseen más de 10 años de antecedentes como docentes.
SELECT AVG(DATEDIFF(YEAR, d.fecha_nacimiento, GETDATE())) AS promedio_edad
FROM Docentes d
JOIN (
    SELECT docente, SUM(DATEDIFF(YEAR, trabajo_desde, ISNULL(trabajo_hasta, GETDATE()))) AS anos_experiencia
    FROM Antecedentes_profesionales
    GROUP BY docente
) ap ON d.dni = ap.docente
WHERE ap.anos_experiencia > 10;


-- 3) Listar DNI y nombre de los docentes que presentaron más de un cargo docente en las declaraciones juradas de los últimos 3 años.
SELECT d.dni, d.nombre
FROM Docentes d
JOIN Antecedentes_Academicos aa ON d.dni = aa.docente
JOIN Ant_Acad_Tiene_Cargo aatc ON aa.unidad_academica = aatc.unidad_academica
WHERE aa.desde >= DATEADD(YEAR, -3, GETDATE())
GROUP BY d.dni, d.nombre
HAVING COUNT(DISTINCT aatc.id_cargo) > 1;


INSERT INTO Docentes (dni, cuit_cuil, estado_civil, nombre, apellido, sexo, fecha_nacimiento, nacionalidad)
VALUES 
(1, '20-12345678-9', 'Soltero', 'Juan', 'Pérez', 'Masculino', '1980-01-01', 'Argentina'),
(2, '20-87654321-0', 'Casado', 'Ana', 'Gómez', 'Femenino', '1985-02-02', 'Argentina');

INSERT INTO Cargos (id, nombre)
VALUES 
(1, 'Profesor Titular'),
(2, 'Profesor Adjunto'),
(3, 'Jefe de Trabajos Prácticos');

INSERT INTO Localidades (cod_postal, provincia, nombre)
VALUES 
(1000, 'Buenos Aires', 'Ciudad Autónoma de Buenos Aires');

INSERT INTO Direcciones (nro_piso_dpto, calle, localidad, barrio, tipo)
VALUES 
('1', 'Avenida Siempre Viva', 1000, 'Centro', 'Comercial');

INSERT INTO Instituciones (id, nombre, nro_piso_dpto, calle)
VALUES 
(1, 'Universidad Nacional', '1', 'Avenida Siempre Viva');

INSERT INTO Antecedentes_Academicos (unidad_academica, docente, institucion, asignacion, desde, hasta)
VALUES 
(1, 1, 1, 1, '2021-01-01', NULL),
(2, 1, 1, 1, '2022-01-01', NULL),
(3, 2, 1, 1, '2022-01-01', NULL),
(4, 2, 1, 1, '2023-01-01', NULL);

INSERT INTO Ant_Acad_Tiene_Cargo (unidad_academica, id_cargo)
VALUES 
(1, 1),
(1, 2),
(2, 1),
(2, 3),
(3, 1),
(4, 2);

-- 4) Listar DNI y nombre de los docentes que presentaron más de un cargo docente en las declaraciones juradas de los últimos 3 años.
SELECT d.dni, d.nombre
FROM Docentes d
JOIN Antecedentes_Academicos aa ON d.dni = aa.docente
JOIN Ant_Acad_Tiene_Cargo aatc ON aa.unidad_academica = aatc.unidad_academica
WHERE aa.desde >= DATEADD(YEAR, -3, GETDATE())
GROUP BY d.dni, d.nombre
HAVING COUNT(DISTINCT aatc.id_cargo) > 1;

-- 5) Listado de docentes cuya carga horaria supera las 20 horas semanales, en función de la última declaración jurada presentada.
WITH Ultima_Declaracion AS (
							SELECT docente, MAX(trabajo_desde) AS ultima_fecha
							FROM Antecedentes_profesionales
							GROUP BY docente
)
SELECT d.dni, d.nombre, ap.cant_hs_semanales
FROM Docentes d
JOIN Antecedentes_profesionales ap ON d.dni = ap.docente
JOIN Ultima_Declaracion ud ON ap.docente = ud.docente AND ap.trabajo_desde = ud.ultima_fecha
WHERE ap.cant_hs_semanales > 20;



-- 6) Apellido y nombre de aquellos docentes que poseen la máxima cantidad de cargos docentes actualmente.
-- (La cantidad de cargos surge de sumar todos los cargos docentes que se ejercen
-- - suma de cargos docentes de la última declaración jurada
-- -. Una vez que se sabe la cantidad de cargos por docente se puede averiguar cuál es la máxima cantidad
-- y seguidamente los docentes que tienen esa máxima cantidad). No nos interesa las horas.
-- Encontrar la última declaración jurada para cada docente
WITH Ultima_Declaracion AS (
							SELECT docente, MAX(trabajo_desde) AS ultima_fecha
							FROM Antecedentes_profesionales
							GROUP BY docente
),
-- Contar los cargos para cada docente en la última declaración
Cargos_Actuales AS (
					SELECT ap.docente, COUNT(ap.cargo) AS total_cargos
					FROM Antecedentes_profesionales ap
					JOIN Ultima_Declaracion ud ON ap.docente = ud.docente AND ap.trabajo_desde = ud.ultima_fecha
					WHERE ap.trabajo_hasta IS NULL OR ap.trabajo_hasta > GETDATE() -- Asegura que el trabajo esté en curso
					GROUP BY ap.docente
),
-- Encontrar la máxima cantidad de cargos
Max_Cargos AS (
				SELECT MAX(total_cargos) AS max_cargos
				FROM Cargos_Actuales
)
-- Listar los docentes con la máxima cantidad de cargos
SELECT d.apellido, d.nombre
FROM Docentes d
JOIN Cargos_Actuales ca ON d.dni = ca.docente
JOIN Max_Cargos mc ON ca.total_cargos = mc.max_cargos;


INSERT INTO Docentes (dni, cuit_cuil, estado_civil, nombre, apellido, sexo, fecha_nacimiento, nacionalidad)
VALUES 
(4, '20-12345678-9', 'Soltero', 'Juan', 'Pérez', 'Masculino', '1980-01-01', 'Argentina'),
(5, '20-87654321-0', 'Casado', 'Ana', 'Gómez', 'Femenino', '1985-02-02', 'Argentina'),
(6, '20-13579246-8', 'Soltero', 'Luis', 'Martínez', 'Masculino', '1975-05-15', 'Argentina');

INSERT INTO Cargos (id, nombre)
VALUES 
(4, 'Profesor Titular'),
(5, 'Profesor Adjunto'),
(6, 'Jefe de Trabajos Prácticos');

INSERT INTO Antecedentes_profesionales (id_antecedente, docente, nro_piso_dpto, calle, cargo, razon_social, empresa, cant_hs_semanales, trabajo_desde, trabajo_hasta)
VALUES 
(1, 4, '1', 'Avenida Siempre Viva', 4, 'Escuela Secundaria', 'Colegio San Martin', 25, '2023-01-01', NULL),
(2, 4, '1', 'Avenida Siempre Viva', 5, 'Escuela Secundaria', 'Colegio San Martin', 15, '2022-01-01', NULL),
(3, 5, '1', 'Avenida Siempre Viva', 5, 'Universidad Nacional', 'Universidad Nacional', 20, '2022-02-01', NULL),
(4, 5, '1', 'Avenida Siempre Viva', 6, 'Universidad Nacional', 'Universidad Nacional', 20, '2022-02-01', NULL),
(5, 6, '1', 'Avenida Siempre Viva', 4, 'Instituto Técnico', 'Instituto Técnico', 22, '2023-01-01', NULL),
(6, 6, '1', 'Avenida Siempre Viva', 5, 'Instituto Técnico', 'Instituto Técnico', 18, '2022-01-01', NULL);

-- 7) Listado de docentes solteros/as (sin esposa/o e/o hijos a cargo en la obra social).
SELECT d.dni, d.nombre, d.apellido
FROM Docentes d
LEFT JOIN Familiares f ON d.dni = f.docente
WHERE f.docente IS NULL;

-- 8) Cantidad de docentes cuyos hijos a cargo son todos menores de 10 años.
SELECT COUNT(DISTINCT f.docente) AS Contador FROM Familiares f 
WHERE  f.tipo = 'Hijo' AND (YEAR(GETDATE()) - YEAR(f.fecha_nacimiento)) < 10;

-- 9) Informar aquellos docentes que posean alguna persona del grupo familiar a cargo
-- en la obra social que no es beneficiario del seguro de vida obligatorio.
-- Encuentra los docentes que tienen familiares en la obra social que no tienen seguro de vida obligatorio
SELECT DISTINCT d.dni, d.nombre, d.apellido
FROM Docentes d
JOIN Familiares f ON d.dni = f.docente
JOIN Obra_Social os ON d.dni = os.docente
LEFT JOIN Cubre c ON f.dni = c.familiar
LEFT JOIN Seguros_son_provistos s ON c.id_seguro = s.id_seguro
WHERE os.id_os IS NOT NULL
AND (s.id_seguro IS NULL OR s.nombre <> 'Seguro de Vida Obligatorio');


-- Insertar docentes
INSERT INTO Docentes (dni, cuit_cuil, estado_civil, nombre, apellido, sexo, fecha_nacimiento, nacionalidad)
VALUES 
(10, '20-10-9', 'Soltero', 'Manolo', 'Lama', 'Masculino', '1980-01-01', 'Argentina'),
(11, '20-11-0', 'Casado', 'Marie', 'Curie', 'Femenino', '1985-02-02', 'Argentina');

-- Insertar familiares
INSERT INTO Familiares (dni, docente, nombre, apellido, fecha_nacimiento, tipo)
VALUES 
(101, 10, 'Juana', 'De Arco', '2000-01-01', 'Hija'),
(102, 10, 'Jesus', 'Wirz', '2005-05-05', 'Hijo'),
(103, 11, 'Lucía', 'Gómez', '2002-03-03', 'Hija');

-- Insertar obra social
INSERT INTO Obra_Social (id_os, docente, tipo_personal, caracter, p_servicio, dependencia)
VALUES 
(1100, 10, 'Prepaga', 'Nacional', 100, 'Centro Médico'),
(1101, 11, 'Prepaga', 'Provincial', 50, 'Hospital Regional');

-- Insertar aseguradoras
INSERT INTO Aseguradoras (codigo_empresa, nombre)
VALUES
(1, 'Mas'),
(2, 'Menos');

-- Insertar seguros
INSERT INTO Seguros_son_provistos (id_seguro, empresa_seguro, docente, nombre, lugar, fecha)
VALUES 
(4, 1, 10, 'Seguro de Vida Obligatorio', 'Centro Médico', '2024-01-01'),
(5, 1, 10, 'Seguro de Salud', 'Centro Médico', '2024-01-01'),
(6, 2, 11, 'Seguro de Salud', 'Hospital Regional', '2024-01-01');

-- Insertar coberturas
INSERT INTO Cubre (familiar, id_seguro)
VALUES 
(101, 4),
(102, 5),
(103, 6);


-- 10) Informar Cantidad de individuos asegurados por provincia.
SELECT x.provincia, SUM(x.DocentesAsegurados + y.FamiliaresAsegurados) AS TotalAsegurados
FROM (
		SELECT l.provincia, COUNT(DISTINCT pro.docente) AS DocentesAsegurados 
		FROM Seguros_Son_Provistos pro 
		INNER JOIN Aseguradoras a ON pro.empresa_seguro = a.codigo_empresa
		INNER JOIN Contrata_Aseguradora ca ON ca.aseguradora = a.codigo_empresa
		INNER JOIN Empleadores e ON e.cuil = ca.empleador
		INNER JOIN Direcciones d ON d.calle = e.calle AND d.nro_piso_dpto = e.nro_piso_dpto
		INNER JOIN Localidades l ON d.localidad = l.cod_postal
		GROUP BY l.provincia
) x FULL JOIN (
				SELECT l.provincia, COUNT(DISTINCT c.familiar) AS FamiliaresAsegurados 
				FROM Cubre c 
				INNER JOIN Seguros_Son_Provistos pro ON c.id_seguro = pro.id_seguro
				INNER JOIN Aseguradoras a ON pro.empresa_seguro = a.codigo_empresa
				INNER JOIN Contrata_Aseguradora ca ON ca.aseguradora = a.codigo_empresa
				INNER JOIN Empleadores e ON e.cuil = ca.empleador
				INNER JOIN Direcciones d ON d.calle = e.calle AND d.nro_piso_dpto = e.nro_piso_dpto
				INNER JOIN Localidades l ON d.localidad = l.cod_postal
				GROUP BY l.provincia
) y
ON x.provincia = y.provincia
GROUP BY x.provincia;
