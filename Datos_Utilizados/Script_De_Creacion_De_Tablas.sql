USE TPI

-- Tabla Docentes
CREATE TABLE Docentes (
    dni INT PRIMARY KEY,
    cuit_cuil VARCHAR(50) NOT NULL,
    estado_civil VARCHAR(50) NOT NULL,
    nombre VARCHAR(255) NOT NULL,
    apellido VARCHAR(255) NOT NULL,
    sexo VARCHAR(255) NOT NULL,
    fecha_nacimiento DATE NOT NULL,
    nacionalidad VARCHAR(255) NOT NULL
);

-- Tabla Familiares
CREATE TABLE Familiares (
    dni INT PRIMARY KEY,
    docente INT NOT NULL,
    nombre VARCHAR(255) NOT NULL,
    apellido VARCHAR(255) NOT NULL,
    fecha_nacimiento DATE,
    tipo VARCHAR(255),
    FOREIGN KEY (docente) REFERENCES Docentes(dni) ON DELETE CASCADE
);

-- Tabla Obra_Social
CREATE TABLE Obra_Social (
    id_os INT PRIMARY KEY,
    docente INT NOT NULL,
    tipo_personal VARCHAR(255),
    caracter VARCHAR(255),
    p_servicio INT,
    dependencia VARCHAR(255),
    FOREIGN KEY (docente) REFERENCES Docentes(dni)
);

-- Tabla Se_Afilian
CREATE TABLE Se_Afilian (
    familiar INT NOT NULL,
    id_os INT NOT NULL,
    PRIMARY KEY (familiar, id_os),
    FOREIGN KEY (familiar) REFERENCES Familiares(dni),
    FOREIGN KEY (id_os) REFERENCES Obra_Social(id_os)
);

-- Tabla Dependencias
CREATE TABLE Dependencias (
    id_empresa INT PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    obra_cubre VARCHAR(255) NOT NULL,
    observacion VARCHAR(255) NOT NULL
);

-- Tabla Organismos_Ads
CREATE TABLE Organismos_Ads (
    id_os INT,
    id_empresa INT,
    fecha_alta DATE,
    PRIMARY KEY (id_os, id_empresa),
    FOREIGN KEY (id_os) REFERENCES Obra_Social(id_os),
    FOREIGN KEY (id_empresa) REFERENCES Dependencias(id_empresa)
);

-- Tabla Aseguradoras
CREATE TABLE Aseguradoras (
    codigo_empresa INT PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL UNIQUE
);

-- Tabla Seguros_son_provistos
CREATE TABLE Seguros_son_provistos (
    id_seguro INT PRIMARY KEY,
    empresa_seguro INT,
    docente INT,
	nombre VARCHAR(255),
    lugar VARCHAR(255),
    fecha DATE,
    FOREIGN KEY (empresa_seguro) REFERENCES Aseguradoras(codigo_empresa),
    FOREIGN KEY (docente) REFERENCES Docentes(dni)
);

-- Tabla Cubre
CREATE TABLE Cubre (
    familiar INT,
    id_seguro INT,
    PRIMARY KEY (familiar, id_seguro),
    FOREIGN KEY (familiar) REFERENCES Familiares(dni),
    FOREIGN KEY (id_seguro) REFERENCES Seguros_son_provistos(id_seguro)
);

-- Tabla Localidades
CREATE TABLE Localidades (
    cod_postal INT PRIMARY KEY,
    provincia VARCHAR(255) NOT NULL,
    nombre VARCHAR(255) NOT NULL
);

-- Tabla Direcciones
CREATE TABLE Direcciones (
    nro_piso_dpto VARCHAR(255) NOT NULL,
    calle VARCHAR(255) NOT NULL,
    localidad INT NOT NULL,
    barrio VARCHAR(255),
    tipo VARCHAR(255),
    PRIMARY KEY (nro_piso_dpto, calle),
    FOREIGN KEY (localidad) REFERENCES Localidades(cod_postal)
);

-- Tabla Docente_Tiene_Direccion
CREATE TABLE Docente_Tiene_Direccion (
    docente INT NOT NULL,
    nro_piso_dpto VARCHAR(255) NOT NULL,
    calle VARCHAR(255) NOT NULL,
    PRIMARY KEY (docente, nro_piso_dpto, calle),
    FOREIGN KEY (docente) REFERENCES Docentes(dni),
    FOREIGN KEY (nro_piso_dpto, calle) REFERENCES Direcciones(nro_piso_dpto, calle)
);

-- Tabla Empleadores
CREATE TABLE Empleadores (
    cuil VARCHAR(50) PRIMARY KEY,
    nro_piso_dpto VARCHAR(255) NOT NULL,
    calle VARCHAR(255) NOT NULL,
    razon_social VARCHAR(255) NOT NULL,
    FOREIGN KEY (nro_piso_dpto, calle) REFERENCES Direcciones(nro_piso_dpto, calle)
);

-- Tabla Contrata_aseguradora
CREATE TABLE Contrata_aseguradora (
    aseguradora INT NOT NULL,
    empleador VARCHAR(50) NOT NULL,
    PRIMARY KEY (aseguradora, empleador),
    FOREIGN KEY (aseguradora) REFERENCES Aseguradoras(codigo_empresa),
    FOREIGN KEY (empleador) REFERENCES Empleadores(cuil)
);

-- Tabla Cargos
CREATE TABLE Cargos (
    id INT PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL
);

-- Tabla Antecedentes_profesionales
CREATE TABLE Antecedentes_profesionales (
    id_antecedente INT PRIMARY KEY,
    docente INT NOT NULL,
    nro_piso_dpto VARCHAR(255) NOT NULL,
    calle VARCHAR(255) NOT NULL,
    cargo INT NOT NULL,
    razon_social VARCHAR(255) NOT NULL,
    empresa VARCHAR(255) NOT NULL,
	cant_hs_semanales INT,
    trabajo_desde DATE,
    trabajo_hasta DATE,
    FOREIGN KEY (docente) REFERENCES Docentes(dni),
    FOREIGN KEY (nro_piso_dpto, calle) REFERENCES Direcciones(nro_piso_dpto, calle),
    FOREIGN KEY (cargo) REFERENCES Cargos(id) ON DELETE CASCADE
);

-- Tabla Sector_privado
CREATE TABLE Sector_privado (
    antecedente_profesional INT PRIMARY KEY,
    tipo_actividad VARCHAR(255) NOT NULL,
    FOREIGN KEY (antecedente_profesional) REFERENCES Antecedentes_profesionales(id_antecedente) ON DELETE CASCADE
);

-- Tabla Sector_publico
CREATE TABLE Sector_publico (
    antecedente_profesional INT PRIMARY KEY,
    reparticion VARCHAR(255) NOT NULL,
    dependencia VARCHAR(255) NOT NULL,
    FOREIGN KEY (antecedente_profesional) REFERENCES Antecedentes_profesionales(id_antecedente) ON DELETE CASCADE
);

-- Tabla Instituciones
CREATE TABLE Instituciones (
    id INT PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    nro_piso_dpto VARCHAR(255) NOT NULL,
    calle VARCHAR(255) NOT NULL,
    FOREIGN KEY (nro_piso_dpto, calle) REFERENCES Direcciones(nro_piso_dpto, calle)
);

-- Tabla Actividades_investigacion
CREATE TABLE Actividades_investigacion (
    id INT PRIMARY KEY,
    area VARCHAR(255),
    categoria VARCHAR(255),
    rol VARCHAR(255),
    docente INT NOT NULL,
    institucion INT NOT NULL,
    FOREIGN KEY (docente) REFERENCES Docentes(dni),
    FOREIGN KEY (institucion) REFERENCES Instituciones(id),
);

-- Tabla Datos_contacto
CREATE TABLE Datos_contacto (
    docente INT,
    telefono BIGINT PRIMARY KEY,
    mail VARCHAR(255),
    tipo VARCHAR(255),
    FOREIGN KEY (docente) REFERENCES Docentes(dni),
);

-- Tabla Idioma
CREATE TABLE Idioma (
    id_idioma INT PRIMARY KEY,
	idioma VARCHAR(255) NOT NULL,
    certificacion VARCHAR(255),
    nivel VARCHAR(255)
);

-- Tabla Habla
CREATE TABLE Habla (
    docente INT NOT NULL,
    id_idioma INT NOT NULL,
    PRIMARY KEY (docente, id_idioma),
    FOREIGN KEY (docente) REFERENCES Docentes(dni),
    FOREIGN KEY (id_idioma) REFERENCES Idioma(id_idioma)
);

-- Tabla Institucion_certifica_idioma
CREATE TABLE Institucion_certifica_idioma (
    id_idioma INT NOT NULL,
    institucion INT NOT NULL,
    PRIMARY KEY (id_idioma, institucion),
    FOREIGN KEY (id_idioma) REFERENCES Idioma(id_idioma),
    FOREIGN KEY (institucion) REFERENCES Instituciones(id)
);

-- Tabla Percibe_pacibidades
CREATE TABLE Percibe_pacibidades (
    docente INT NOT NULL,
	caja INT PRIMARY KEY,
    fecha_desde DATE,
    fecha_hasta DATE,
    regimen VARCHAR(255) NOT NULL,
    causa VARCHAR(255) NOT NULL,
    FOREIGN KEY (docente) REFERENCES Docentes(dni)
);

-- Tabla Titulos
CREATE TABLE Titulos (
    id_titulo INT PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    nivel VARCHAR(255) NOT NULL
);

-- Tabla Docente_tiene_titulo
CREATE TABLE Docente_tiene_titulo (
    docente INT NOT NULL,
    id_titulo INT NOT NULL,
    desde DATE,
    hasta DATE,
    PRIMARY KEY (docente, id_titulo),
    FOREIGN KEY (docente) REFERENCES Docentes(dni),
    FOREIGN KEY (id_titulo) REFERENCES Titulos(id_titulo)
);

-- Tabla Institucion_provee_titulo
CREATE TABLE Institucion_provee_titulo (
    id_titulo INT NOT NULL,
    institucion INT NOT NULL,
    PRIMARY KEY (id_titulo, institucion),
    FOREIGN KEY (id_titulo) REFERENCES Titulos(id_titulo),
    FOREIGN KEY (institucion) REFERENCES Instituciones(id)
);

-- Tabla Cursos
CREATE TABLE Cursos (
    id_curso INT,
    docente INT NOT NULL,
    institucion INT NOT NULL,
    "desc" VARCHAR(255) NOT NULL,
    curso INT NOT NULL,
    desde DATE,
    hasta DATE,
    PRIMARY KEY (id_curso, docente, institucion),
    FOREIGN KEY (docente) REFERENCES Docentes(dni),
    FOREIGN KEY (institucion) REFERENCES Instituciones(id)
);

-- Tabla Emp_Tiene_Cargo
CREATE TABLE Emp_Tiene_Cargo (
    id_cargo INT NOT NULL,
    id_empresa INT NOT NULL,
    PRIMARY KEY (id_cargo, id_empresa),
    FOREIGN KEY (id_cargo) REFERENCES Cargos(id),
    FOREIGN KEY (id_empresa) REFERENCES Dependencias(id_empresa)
);

-- Tabla Antecedentes_Academicos
CREATE TABLE Antecedentes_Academicos (
    unidad_academica INT PRIMARY KEY,
    docente INT NOT NULL,
    institucion INT NOT NULL,
    asignacion INT NOT NULL,
    desde DATE,
    hasta DATE,
    FOREIGN KEY (docente) REFERENCES Docentes(dni),
    FOREIGN KEY (institucion) REFERENCES Instituciones(id)
);

-- Tabla Ant_Acad_Tiene_Cargo
CREATE TABLE Ant_Acad_Tiene_Cargo (
    unidad_academica INT NOT NULL,
    id_cargo INT NOT NULL,
    PRIMARY KEY (unidad_academica, id_cargo),
    FOREIGN KEY (unidad_academica) REFERENCES Antecedentes_Academicos(unidad_academica),
    FOREIGN KEY (id_cargo) REFERENCES Cargos(id)
);

-- Tabla Publicaciones
CREATE TABLE Publicaciones (
    id_publicacion INT PRIMARY KEY,
    titulo VARCHAR(255) NOT NULL,
    referencias VARCHAR(255)
);

-- Tabla Elabora
CREATE TABLE Elabora (
    id_publicacion INT NOT NULL,
    docente INT NOT NULL,
    fecha DATE NOT NULL,
    PRIMARY KEY (id_publicacion, docente),
    FOREIGN KEY (id_publicacion) REFERENCES Publicaciones(id_publicacion),
    FOREIGN KEY (docente) REFERENCES Docentes(dni)
);

-- Table Participacion_Cientifica
CREATE TABLE Participacion_Cientifica (
    id_c INT,
    docente INT NOT NULL,
    participacion VARCHAR(255) NOT NULL,
    fecha DATE NOT NULL,
    PRIMARY KEY (id_c, docente),
    FOREIGN KEY (docente) REFERENCES Docentes(dni)
);

-- Tabla Act_Exten_Univer
CREATE TABLE Act_Exten_Univer (
    id_actividad INT PRIMARY KEY,
    docente INT NOT NULL,
    id_inst INT NOT NULL,
    acciones VARCHAR(255) NOT NULL,
    dedicacion VARCHAR(255) NOT NULL,
    desde DATE NOT NULL,
    hasta DATE NOT NULL,
    FOREIGN KEY (docente) REFERENCES Docentes(dni),
    FOREIGN KEY (id_inst) REFERENCES Instituciones(id)
);

-- Tabla Act_Ext_Tiene_Cargo
CREATE TABLE Act_Ext_Tiene_Cargo (
    id_actividad INT NOT NULL,
    id_cargo INT NOT NULL,
    PRIMARY KEY (id_actividad, id_cargo),
    FOREIGN KEY (id_actividad) REFERENCES Act_Exten_Univer(id_actividad),
    FOREIGN KEY (id_cargo) REFERENCES Cargos(id)
);
