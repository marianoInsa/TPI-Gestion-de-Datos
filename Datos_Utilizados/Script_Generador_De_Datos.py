import csv
from faker import Faker
import random

# Inicialización de Faker
fake = Faker()

def clean_string(input_string):
    return input_string.replace(",", "")

dni_docente_contador = 30_000_000

# Funciones para generar datos falsos
def create_docente(dni_docente_contador):
    dni_docente = dni_docente_contador
    cuit_cuil = f'{random.randint(20, 27)}-{dni_docente}-{random.randint(0, 9)}'
    estado_civil = fake.random_element(elements=('Soltero', 'Casado', 'Divorciado', 'Viudo'))
    nombre = clean_string(fake.first_name()[:20])
    apellido = clean_string(fake.last_name()[:20])
    sexo = fake.random_element(elements=('Masculino', 'Femenino'))
    fecha_nacimiento = fake.date_of_birth(minimum_age=25, maximum_age=70).strftime('%Y-%m-%d')
    nacionalidad = clean_string(fake.country()[:20])
    return (dni_docente, cuit_cuil, estado_civil, nombre, apellido, sexo, fecha_nacimiento, nacionalidad)

dni_familiar_contador = 30_001_000
dni_hijo_contador = 40_000_000

def create_familiar(docente_dni, dni_contador, estado_civil):
    if estado_civil == 'Casado':
        tipo = 'Conyuge'
    else:
        tipo = fake.random_element(elements=('Hijo', 'Hija'))
    dni = dni_contador

    nombre = clean_string(fake.first_name()[:20])
    apellido = clean_string(fake.last_name()[:20])
    fecha_nacimiento = fake.date_of_birth(minimum_age=1, maximum_age=60).strftime('%Y-%m-%d')
    
    return (dni, docente_dni, nombre, apellido, fecha_nacimiento, tipo)

id_os_contador = 1

def create_obra_social(docente_dni, id_os_contador):
    id_os = id_os_contador
    tipo_personal = fake.random_element(elements=('Permanente', 'Temporal'))
    caracter = fake.random_element(elements=('Activo', 'Pasivo'))
    p_servicio = fake.random_int(min=1, max=50)
    dependencia = clean_string(fake.company()[:20])
    return (id_os, docente_dni, tipo_personal, caracter, p_servicio, dependencia)

def create_se_afilian(familiar_dni, id_os):
    return (familiar_dni, id_os)

id_empresa_contador = 10_000

def create_dependencia(id_empresa_contador):
    id_empresa = id_empresa_contador
    nombre = clean_string(fake.company()[:20])
    obra_cubre = fake.random_element(elements=('Obra1', 'Obra2'))
    observacion = clean_string(fake.sentence()[:20])
    return (id_empresa, nombre, obra_cubre, observacion)

def create_organismos_ads(id_os, id_empresa):
    fecha_alta = fake.date_this_decade().strftime('%Y-%m-%d')
    return (id_os, id_empresa, fecha_alta)

id_aseguradora_contador = 15_000

def create_aseguradora(id_aseguradora_contador):
    codigo_empresa = id_aseguradora_contador
    nombre = clean_string(fake.company()[:20])
    return (codigo_empresa, nombre)

id_seguro_contador = 20_000

def create_seguros_son_provistos(codigo_empresa, docente_dni, id_seguro_contador):
    id_seguro = id_seguro_contador
    nombre = clean_string(fake.company()[:20])
    lugar = clean_string(fake.city()[:20])
    fecha = fake.date_this_decade().strftime('%Y-%m-%d')
    return (id_seguro, codigo_empresa, docente_dni, nombre, lugar, fecha)

def create_cubre(dni_familiar, id_seguro):
    return (dni_familiar, id_seguro)

codigo_postal_contador = 2_000

def create_localidades(codigo_postal_contador):
    cod_postal = codigo_postal_contador
    provincia = clean_string(fake.state()[:20])
    nombre = clean_string(fake.city()[:20])
    return (cod_postal, nombre, provincia)

nro_contador = 1

def create_direccion(cod_postal, nro_contador):
    nro_piso_depto = f'{nro_contador} - {fake.random_int(min=1, max=20)} - {fake.random_element(elements=('A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'))}'
    calle = clean_string(fake.street_name()[:20])
    barrio = fake.random_element(elements=('Barrio1', 'Barrio2'))
    tipo = fake.random_element(elements=('Calle', 'Avenida'))
    return (nro_piso_depto, calle, cod_postal, barrio, tipo)

def create_docente_tiene_direccion(docente_dni, nro_piso_depto, calle):
    return (docente_dni, nro_piso_depto, calle)

dni_empleador_contador = 20_000_000

def create_empleador(nro_piso_depto, calle, dni_empleador_contador):
    cuil = f'{random.randint(20, 27)}-{dni_empleador_contador}-{random.randint(0, 9)}'
    razon_social = clean_string(fake.company()[:20])
    return (cuil, nro_piso_depto, calle, razon_social)

def create_contrata_aseguradora(aseguradora, empleador):
    return (aseguradora, empleador)

id_cargo_contador = 25_000

def create_cargos():
    id_cargo = id_cargo_contador
    nombre = clean_string(fake.job()[:20])
    return (id_cargo, nombre)

id_antecedente_profesional_contador = 40_000

def create_antecedente_profesional(nro_piso_depto, calle, id_cargo, docente_dni, id_antecedente_profesional_contador):
    razon_social = clean_string(fake.company()[:20])
    id_antecedente = id_antecedente_profesional_contador
    empresa = clean_string(fake.company()[:20])
    cant_hs_semanales = fake.random_int(min=1, max=40)
    trabajo_desde = fake.date_between(start_date='-15y', end_date='-5y').strftime('%Y-%m-%d')
    trabajo_hasta = fake.date_between(start_date='-5y', end_date='today').strftime('%Y-%m-%d')
    return (id_antecedente, docente_dni, nro_piso_depto, calle, id_cargo, razon_social, empresa, cant_hs_semanales, trabajo_desde, trabajo_hasta)

def create_sector_privado(id_antecedente):
    tipo_actividad = clean_string(fake.job()[:20])
    return (id_antecedente, tipo_actividad)

def create_sector_publico(id_antecedente):
    reparticion = fake.random_element(elements=('Reparticion1', 'Reparticion2'))
    dependencia = fake.random_element(elements=('Dependencia1', 'Dependencia2'))
    return (id_antecedente, reparticion, dependencia)

id_institucion_contador = 50_000

def create_institucion(id_institucion_contador, nro_piso_depto, calle):
    id_institucion = id_institucion_contador
    nombre = clean_string(fake.company()[:20])
    return (id_institucion, nombre, nro_piso_depto, calle)

id_actividad_investigacion_contador = 60_000

def create_actividad_investigacion(docente_dni, institucion_id, id_actividad_investigacion_contador):
    investigacion_id = id_actividad_investigacion_contador
    area = fake.random_element(elements=('Area1', 'Area2'))
    categoria = fake.random_element(elements=('Categoria1', 'Categoria2'))
    rol = fake.random_element(elements=('Rol1', 'Rol2'))
    return (investigacion_id, area, categoria, rol, docente_dni, institucion_id)

telefono_contador = 3_624_000_000

def create_dato_contacto(docente_dni, telefono_contador):
    telefono = telefono_contador
    email = clean_string(fake.email()[:20])
    medio = fake.random_element(elements=('Personal', 'Laboral'))
    return (docente_dni, telefono, email, medio)

id_idioma_contador = 70_000

def create_idioma():
    id_idioma = id_idioma_contador
    idioma = fake.random_element(elements=('ES', 'EN', 'FR', 'DE', 'IT'))
    certificacion = fake.random_element(elements=('Cert1', 'Cert2'))
    nivel = fake.random_element(elements=('Basico', 'Intermedio', 'Avanzado'))
    return (id_idioma, idioma, certificacion, nivel)

def create_habla(docente_dni, idioma_id):
    return (docente_dni, idioma_id)

def create_institucion_certifica_idioma(idioma_id, institucion_id):
    return (idioma_id, institucion_id)

id_caja_contador = 80_000

def create_percibe_pacibilidad(docente_dni, id_caja_contador):
    caja = id_caja_contador
    fecha_desde = fake.date_between(start_date='-10y', end_date='-5y').strftime('%Y-%m-%d')
    fecha_hasta = fake.date_between(start_date='-5y', end_date='today').strftime('%Y-%m-%d')
    regimen = fake.random_element(elements=('Regimen1', 'Regimen2'))
    causa = fake.random_element(elements=('Causa1', 'Causa2'))
    return (caja, docente_dni, regimen, causa, fecha_desde, fecha_hasta)

id_titulo_contador = 90_000

def create_titulo():
    id_titulo = id_titulo_contador
    nombre = clean_string(fake.job()[:20])
    nivel = fake.random_element(elements=('Grado', 'Posgrado'))
    return (id_titulo, nombre, nivel)

def create_docente_tiene_titulo(docente_dni, titulo_id):
    desde = fake.date_between(start_date='-10y', end_date='-5y').strftime('%Y-%m-%d')
    hasta = fake.date_between(start_date='-5y', end_date='today').strftime('%Y-%m-%d')
    return (docente_dni, titulo_id, desde, hasta)

def create_institucion_provee_titulo(titulo_id, institucion_id):
    return (titulo_id, institucion_id)

id_curso_contador = 100_000

def create_curso(docente_dni, institucion_id, id_curso_contador):
    id_curso = id_curso_contador
    desc = clean_string(fake.sentence()[:20])
    curso = fake.random_int(min=1, max=5)
    desde = fake.date_between(start_date='-5y', end_date='-2y').strftime('%Y-%m-%d')
    hasta = fake.date_between(start_date='-2y', end_date='today').strftime('%Y-%m-%d')
    return (id_curso, docente_dni, institucion_id, desc, curso, desde, hasta)

def create_emp_tiene_cargo(cargo_id, empresa_id):
    return (cargo_id, empresa_id)

id_antecedente_academico_contador = 110_000

def create_antecedente_academico(docente_dni, institucion_id, id_antecedente_academico_contador):
    unidad_academica = id_antecedente_academico_contador
    asignacion = fake.random_int(min=1, max=100)
    desde = fake.date_between(start_date='-10y', end_date='-5y').strftime('%Y-%m-%d')
    hasta = fake.date_between(start_date='-5y', end_date='today').strftime('%Y-%m-%d')
    return (unidad_academica, docente_dni, institucion_id, asignacion, desde, hasta)

def create_ant_acad_tiene_cargo(unidad_academica, cargo_id):
    return (unidad_academica, cargo_id)

id_publicacion_contador = 120_000

def create_publicacion():
    id_publicacion = id_publicacion_contador
    titulo = clean_string(fake.sentence()[:20])
    referencia = clean_string(fake.sentence()[:20])
    return (id_publicacion, titulo, referencia)

def create_elabora(publicacion_id, docente_dni):
    fecha = fake.date_between(start_date='-10y', end_date='today').strftime('%Y-%m-%d')
    return (publicacion_id, docente_dni, fecha)

id_participacion_contador = 130_000

def create_participacion_cientifica(docente_dni, id_participacion_contador):
    id_participacion = id_participacion_contador
    participacion = clean_string(fake.sentence()[:20])
    fecha = fake.date_between(start_date='-10y', end_date='today').strftime('%Y-%m-%d')
    return (id_participacion, docente_dni, participacion, fecha)

id_actividad_extension_contador = 140_000

def create_act_exten_univer(docente_dni, institucion_id, id_actividad_extension_contador):
    id_actividad = id_actividad_extension_contador
    acciones = clean_string(fake.sentence()[:20])
    dedicacion = fake.random_element(elements=('Dedicacion1', 'Dedicacion2'))
    desde = fake.date_between(start_date='-10y', end_date='-5y').strftime('%Y-%m-%d')
    hasta = fake.date_between(start_date='-5y', end_date='today').strftime('%Y-%m-%d')
    return (id_actividad, docente_dni, institucion_id, acciones, dedicacion, desde, hasta)

def create_act_ext_tiene_cargo(id_actividad, cargo_id):
    return (id_actividad, cargo_id)



# Generar datos para la tabla Docentes
docentes = []
for _ in range(1_000):
    docentes.append(create_docente(dni_docente_contador))
    dni_docente_contador += 1

# Escribir datos de Docentes en un archivo CSV
with open('Docentes.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['dni', 'cuit_cuil', 'estado_civil', 'nombre', 'apellido', 'sexo', 'fecha_nacimiento', 'nacionalidad'])
    writer.writerows(docentes)

# Generar datos para la tabla Familiares
familiares = []
for docente in docentes:
    # Solamente si es casado puede tener familiares
    if docente[2] != 'Casado':
        continue
    docente_dni = docente[0]
    familiares.extend([create_familiar(docente_dni, dni_familiar_contador, 'Casado')])
    dni_familiar_contador += 1
    familiares.extend([create_familiar(docente_dni, dni_hijo_contador, 'hijos')])
    dni_hijo_contador += 1
    familiares.extend([create_familiar(docente_dni, dni_hijo_contador, 'hijos')])
    dni_hijo_contador += 1

# Escribir datos de Familiares en un archivo CSV
with open('Familiares.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['dni', 'docente', 'nombre', 'apellido', 'fecha_nacimiento', 'tipo'])
    writer.writerows(familiares)

# Generar datos para la tabla Obra_Social
obras_sociales = []
for docente in docentes:
    obras_sociales.append(create_obra_social(docente[0], id_os_contador))
    id_os_contador += 1

# Escribir datos de Obra_Social en un archivo CSV
with open('Obra_Social.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_os', 'docente', 'tipo_personal', 'caracter', 'p_servicio', 'dependencia'])
    writer.writerows(obras_sociales)

# Generar datos para la tabla Se_Afilian
se_afilian = []
for familiar in familiares:
    for obra_social in obras_sociales:
        if obra_social[1] == familiar[1]:
            se_afilian.append(create_se_afilian(familiar[0], obra_social[0]))

# Escribir datos de Se_Afilian en un archivo CSV
with open('Se_Afilian.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['familiar', 'id_os'])
    writer.writerows(se_afilian)

# Generar datos para la tabla Dependencia en un ciclo for de forma extendida
dependencias = []
for _ in range(1_000):
    dependencia = create_dependencia(id_empresa_contador)
    dependencias.append(dependencia)
    id_empresa_contador += 1

# Escribir datos de Dependencia en un archivo CSV
with open('Dependencia.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_empresa', 'nombre', 'obra_cubre', 'observacion'])
    writer.writerows(dependencias)

# Generar datos para la tabla Organismos_Ads
organismos_ads = []
for obra_social in obras_sociales:
    if (random.randint(0, 1)):
        num_dependencias = random.randint(1, 5)
        dependencias_asignadas = random.sample(dependencias, num_dependencias)  # Elegir aleatoriamente las dependencias
        for dependencia in dependencias_asignadas:
            organismos_ads.append(create_organismos_ads(obra_social[0], dependencia[0]))

# Escribir datos de Organismos_Ads en un archivo CSV
with open('Organismos_Ads.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_os', 'id_empresa', 'fecha_alta'])
    writer.writerows(organismos_ads)

# Generar datos para la tabla Aseguradora en un ciclo for de forma extendida
aseguradoras = []
for _ in range(50):
    aseguradora = create_aseguradora(id_aseguradora_contador)
    aseguradoras.append(aseguradora)
    id_aseguradora_contador += 1

# Escribir datos de Aseguradora en un archivo CSV
with open('Aseguradora.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['codigo_empresa', 'nombre'])
    writer.writerows(aseguradoras)

# Generar datos para la tabla Seguros_Son_Provistos
seguros_son_provistos = []
for docente in docentes:
    seguros_son_provistos.append(create_seguros_son_provistos(random.choice(aseguradoras)[0], docente[0], id_seguro_contador))
    id_seguro_contador += 1
for aseguradora in aseguradoras:
    seguros_son_provistos.append(create_seguros_son_provistos(aseguradora[0], random.choice(docentes)[0], id_seguro_contador))
    id_seguro_contador += 1

# Escribir datos de Seguros_Son_Provistos en un archivo CSV
with open('Seguros_Son_Provistos.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_seguro', 'codigo_empresa', 'docente', 'nombre', 'lugar', 'fecha'])
    writer.writerows(seguros_son_provistos)

# Generar datos para la tabla Cubre
cubre = []
for familiar in familiares:
    dni_familiar = familiar[0]
    id_seguro = random.choice(seguros_son_provistos)[0]
    cubre.append(create_cubre(dni_familiar, id_seguro))

# Escribir datos de Cubre en un archivo CSV
with open('Cubre.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['dni_familiar', 'id_seguro'])
    writer.writerows(cubre)

# Generar datos para la tabla Localidades
localidades = []
for _ in range(50):
    localidades.append(create_localidades(codigo_postal_contador))
    codigo_postal_contador += 1

# Escribir datos de Localidades en un archivo CSV
with open('Localidades.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['cod_postal', 'nombre', 'provincia'])
    writer.writerows(localidades)

# Generar datos para la tabla Direccion
direcciones = []
def generar_direcciones(localidad, nro_contador):
    direcciones.append(create_direccion(localidad[0], nro_contador))

# Generar datos para la tabla Docente_Tiene_Direccion
# (nro_piso_depto, calle, cod_postal, barrio, tipo)
def generar_direccion_docente(docente, cant):
    global nro_contador
    for _ in range(cant):
        # Generar una direccion
        generar_direcciones(random.choice(localidades), nro_contador)
        nro_contador += 1
        # Asignar la direccion al docente
        docente_tiene_direccion.append(create_docente_tiene_direccion(docente[0], direcciones[-1][0], direcciones[-1][1]))

docente_tiene_direccion = []
for docente in docentes:
    generar_direccion_docente(docente, random.randint(1, 5))

# Escribir datos de Docente_Tiene_Direccion en un archivo CSV
with open('Docente_Tiene_Direccion.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['docente', 'nro_piso_depto', 'calle'])
    writer.writerows(docente_tiene_direccion)

# Generar datos para la tabla Empleador
empleadores = []
for _ in range(200):
    # Generar direccion de empleador
    generar_direcciones(random.choice(localidades), nro_contador)
    nro_contador += 1
    # Asignar la direccion al empleador
    empleadores.append(create_empleador(direcciones[-1][0], direcciones[-1][1], dni_empleador_contador))
    dni_empleador_contador += 1

# Escribir datos de Empleador en un archivo CSV
with open('Empleador.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['cuil', 'nro_piso_depto', 'calle', 'razon_social'])
    writer.writerows(empleadores)

# Generar datos para la tabla Contrata_Aseguradora
contrata_aseguradora = []
for aseguradora in aseguradoras:
    contrata_aseguradora.append(create_contrata_aseguradora(aseguradora[0], random.choice(empleadores)[0]))
for empleador in empleadores:
    contrata_aseguradora.append(create_contrata_aseguradora(random.choice(aseguradoras)[0], empleador[0]))

# Escribir datos de Contrata_Aseguradora en un archivo CSV
with open('Contrata_Aseguradora.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['aseguradora', 'empleador'])
    writer.writerows(contrata_aseguradora)

# Generar datos para la tabla Cargos
cargos = []
for _ in range(5_000):
    cargos.append(create_cargos())
    id_cargo_contador += 1

# Escribir datos de Cargos en un archivo CSV
with open('Cargos.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_cargo', 'nombre'])
    writer.writerows(cargos)

# Generar datos para la tabla Antecedente_Profesional
antecedentes_profesionales = []
for _ in range(10_000):
    # Generar direccion de antecedente profesional
    generar_direcciones(random.choice(localidades), nro_contador)
    nro_contador += 1
    # Asignar la direccion al antecedente profesional
    antecedentes_profesionales.append(create_antecedente_profesional(direcciones[-1][0], direcciones[-1][1], random.choice(cargos)[0], random.choice(docentes)[0], id_antecedente_profesional_contador))
    id_antecedente_profesional_contador += 1

# Escribir datos de Antecedente_Profesional en un archivo CSV
with open('Antecedente_Profesional.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_antecedente', 'docente', 'nro_piso_depto', 'calle', 'id_cargo', 'razon_social', 'empresa', 'cant_hs_semanales', 'trabajo_desde', 'trabajo_hasta'])
    writer.writerows(antecedentes_profesionales)

# Generar datos para la tabla Sector_Privado y Sector_Publico
sectores_privados = []
sectores_publicos = []
for antecedente in antecedentes_profesionales:
    if random.choice([True, False]):
        sectores_privados.append(create_sector_privado(antecedente[0]))
    else:
        sectores_publicos.append(create_sector_publico(antecedente[0]))

# Escribir datos de Sector_Privado en un archivo CSV
with open('Sector_Privado.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_antecedente', 'tipo_actividad'])
    writer.writerows(sectores_privados)

# Escribir datos de Sector_Publico en un archivo CSV
with open('Sector_Publico.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_antecedente', 'reparticion', 'dependencia'])
    writer.writerows(sectores_publicos)

# Generar datos para la tabla Institucion
instituciones = []
for _ in range(1_000):
    # Generar direccion de institucion
    generar_direcciones(random.choice(localidades), nro_contador)
    nro_contador += 1
    # Asignar la direccion a la institucion
    instituciones.append(create_institucion(id_institucion_contador, direcciones[-1][0], direcciones[-1][1]))
    id_institucion_contador += 1

# Escribir datos de Institucion en un archivo CSV
with open('Institucion.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_institucion', 'nombre', 'nro_piso_depto', 'calle'])
    writer.writerows(instituciones)

# Generar datos para la tabla Actividad_Investigacion
actividades_investigacion = []
for docente in docentes:
    actividades_investigacion.append(create_actividad_investigacion(docente[0], random.choice(instituciones)[0], id_actividad_investigacion_contador))
    id_actividad_investigacion_contador += 1
for institucion in instituciones:
    actividades_investigacion.append(create_actividad_investigacion(random.choice(docentes)[0], institucion[0], id_actividad_investigacion_contador))
    id_actividad_investigacion_contador += 1

# Escribir datos de Actividad_Investigacion en un archivo CSV
with open('Actividad_Investigacion.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_investigacion', 'area', 'categoria', 'rol', 'docente', 'institucion'])
    writer.writerows(actividades_investigacion)

# Generar datos para la tabla Dato_Contacto
datos_contacto = []
for docente in docentes:
    datos_contacto.append(create_dato_contacto(docente[0], telefono_contador))
    telefono_contador += 1

# Escribir datos de Dato_Contacto en un archivo CSV
with open('Dato_Contacto.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['docente', 'telefono', 'email', 'medio'])
    writer.writerows(datos_contacto)

# Generar datos para la tabla Idioma
idiomas = []
for _ in range(100):
    idiomas.append(create_idioma())
    id_idioma_contador += 1

# Escribir datos de Idioma en un archivo CSV
with open('Idioma.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_idioma', 'idioma', 'certificacion', 'nivel'])
    writer.writerows(idiomas)

# Generar datos para la tabla Habla
habla = []
for docente in docentes:
    docente_dni = docente[0]
    idioma_id = random.choice(idiomas)[0]
    habla.append(create_habla(docente_dni, idioma_id))

# Escribir datos de Habla en un archivo CSV
with open('Habla.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['docente', 'id_idioma'])
    writer.writerows(habla)

# Generar datos para la tabla Institucion_Certifica_Idioma
instituciones_certifican_idioma = []
for idioma in idiomas:
    idioma_id = idioma[0]
    instituciones_certifican_idioma.append(create_institucion_certifica_idioma(idioma_id, random.choice(instituciones)[0]))

# Escribir datos de Institucion_Certifica_Idioma en un archivo CSV
with open('Institucion_Certifica_Idioma.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_idioma', 'id_institucion'])
    writer.writerows(instituciones_certifican_idioma)

# Generar datos para la tabla Percibe_Pacibilidad
percibe_pacibilidad = []
for docente in docentes:
    percibe_pacibilidad.append(create_percibe_pacibilidad(docente[0], id_caja_contador))
    id_caja_contador += 1

# Escribir datos de Percibe_Pacibilidad en un archivo CSV
with open('Percibe_Pacibilidad.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['docente', 'caja', 'fecha_desde', 'fecha_hasta', 'regimen', 'causa'])
    writer.writerows(percibe_pacibilidad)

# Generar datos para la tabla Titulo
titulos = []
for _ in range(1_000):
    titulos.append(create_titulo())
    id_titulo_contador += 1

# Escribir datos de Titulo en un archivo CSV
with open('Titulo.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_titulo', 'nombre', 'nivel'])
    writer.writerows(titulos)

# Generar datos para la tabla Docente_Tiene_Titulo
docente_tiene_titulo = []
for docente in docentes:
    docente_dni = docente[0]
    titulo_id = random.choice(titulos)[0]
    docente_tiene_titulo.append(create_docente_tiene_titulo(docente_dni, titulo_id))

# Escribir datos de Docente_Tiene_Titulo en un archivo CSV
with open('Docente_Tiene_Titulo.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['docente', 'id_titulo', 'desde', 'hasta'])
    writer.writerows(docente_tiene_titulo)

# Generar datos para la tabla Institucion_Provee_Titulo
instituciones_proveen_titulo = []
for titulo in titulos:
    titulo_id = titulo[0]
    institucion_id = random.choice(instituciones)[0]
    instituciones_proveen_titulo.append(create_institucion_provee_titulo(titulo_id, institucion_id))

# Escribir datos de Institucion_Provee_Titulo en un archivo CSV
with open('Institucion_Provee_Titulo.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_titulo', 'id_institucion'])
    writer.writerows(instituciones_proveen_titulo)

# Generar datos para la tabla Curso
cursos = []
for docente in docentes:
    cursos.append(create_curso(docente[0], random.choice(instituciones)[0], id_curso_contador))
    id_curso_contador += 1
for institucion in instituciones:
    cursos.append(create_curso(random.choice(docentes)[0], institucion[0], id_curso_contador))
    id_curso_contador += 1

# Escribir datos de Curso en un archivo CSV
with open('Curso.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_curso', 'docente', 'institucion', 'desc', 'curso', 'desde', 'hasta'])
    writer.writerows(cursos)

# Generar datos para la tabla Emp_Tiene_Cargo
emp_tiene_cargo = []
for dependencia in dependencias:
    cargo_id = random.choice(cargos)[0]
    emp_tiene_cargo.append(create_emp_tiene_cargo(cargo_id, dependencia[0]))

# Escribir datos de Emp_Tiene_Cargo en un archivo CSV
with open('Emp_Tiene_Cargo.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_cargo', 'id_empresa'])
    writer.writerows(emp_tiene_cargo)

# Generar datos para la tabla Antecedente_Academico
antecedentes_academicos = []
for docente in docentes:
    antecedentes_academicos.append(create_antecedente_academico(docente[0], random.choice(instituciones)[0], id_antecedente_academico_contador))
    id_antecedente_academico_contador += 1
for institucion in instituciones:
    antecedentes_academicos.append(create_antecedente_academico(random.choice(docentes)[0], institucion[0], id_antecedente_academico_contador))
    id_antecedente_academico_contador += 1

# Escribir datos de Antecedente_Academico en un archivo CSV
with open('Antecedente_Academico.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['unidad_academica', 'docente', 'institucion', 'asignacion', 'desde', 'hasta'])
    writer.writerows(antecedentes_academicos)

# Generar datos para la tabla Ant_Acad_Tiene_Cargo
ant_acad_tiene_cargo = []
for antecedente in antecedentes_academicos:
    id_unidad_academica = antecedente[0]
    id_cargo = random.choice(cargos)[0]
    ant_acad_tiene_cargo.append(create_ant_acad_tiene_cargo(id_unidad_academica, id_cargo))

# Escribir datos de Ant_Acad_Tiene_Cargo en un archivo CSV
with open('Ant_Acad_Tiene_Cargo.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['unidad_academica', 'id_cargo'])
    writer.writerows(ant_acad_tiene_cargo)

# Generar datos para la tabla Publicacion
publicaciones = []
for _ in range(110_000):
    publicaciones.append(create_publicacion())
    id_publicacion_contador += 1

# Escribir datos de Publicacion en un archivo CSV
with open('Publicacion.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_publicacion', 'titulo', 'referencia'])
    writer.writerows(publicaciones)

# Generar datos para la tabla Elabora
elabora = []
for publicacion in publicaciones:
    aux = random.randint(0, 2)
    if aux == 0:
        elabora.append(create_elabora(publicacion[0], random.choice(docentes)[0]))
    elif aux == 1:
        elabora.append(create_elabora(publicacion[0], random.choice(docentes)[0]))
        elabora.append(create_elabora(publicacion[0], random.choice(docentes)[0]))
    else:
        elabora.append(create_elabora(publicacion[0], random.choice(docentes)[0]))
        elabora.append(create_elabora(publicacion[0], random.choice(docentes)[0]))
        elabora.append(create_elabora(publicacion[0], random.choice(docentes)[0]))

# Escribir datos de Elabora en un archivo CSV
with open('Elabora.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_publicacion', 'docente', 'fecha'])
    writer.writerows(elabora)

# Generar datos para la tabla Participacion_Cientifica
participaciones_cientificas = []
for docente in docentes:
    participaciones_cientificas.append(create_participacion_cientifica(docente[0], id_participacion_contador))
    id_participacion_contador += 1

# Escribir datos de Participacion_Cientifica en un archivo CSV
with open('Participacion_Cientifica.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_participacion', 'docente', 'participacion', 'fecha'])
    writer.writerows(participaciones_cientificas)

# Generar datos para la tabla Act_Exten_Univer
act_exten_univer = []
for docente in docentes:
    act_exten_univer.append(create_act_exten_univer(docente[0], random.choice(instituciones)[0], id_actividad_extension_contador))
    id_actividad_extension_contador += 1
for institucion in instituciones:
    act_exten_univer.append(create_act_exten_univer(random.choice(docentes)[0], institucion[0], id_actividad_extension_contador))
    id_actividad_extension_contador += 1

# Escribir datos de Act_Exten_Univer en un archivo CSV
with open('Act_Exten_Univer.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_actividad', 'docente', 'institucion', 'acciones', 'dedicacion', 'desde', 'hasta'])
    writer.writerows(act_exten_univer)

# Generar datos para la tabla Act_Ext_Tiene_Cargo
act_ext_tiene_cargo = []
for actividad in act_exten_univer:
    id_actividad = actividad[0]
    id_cargo = random.choice(cargos)[0]
    act_ext_tiene_cargo.append(create_act_ext_tiene_cargo(id_actividad, id_cargo))

# Escribir datos de Act_Ext_Tiene_Cargo en un archivo CSV
with open('Act_Ext_Tiene_Cargo.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['id_actividad', 'id_cargo'])
    writer.writerows(act_ext_tiene_cargo)

# Generar datos extra para la tabla Direccion
for _ in range(100):
    direcciones.append(create_direccion(random.choice(localidades)[0], nro_contador))
    nro_contador += 1

# Escribir datos de Direccion en un archivo CSV
with open('Direccion.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['nro_piso_depto', 'calle', 'cod_postal', 'barrio', 'tipo'])
    writer.writerows(direcciones)


# Verificar la cantidad de registros en cada archivo
print("Docentes:", len(docentes))

# Verificar la cantidad de registros en familiares donde el tipo es conyuge
familiares_conyuge = [f for f in familiares if f[5] == 'Conyuge']
print("Familiares conyuge:", len(familiares_conyuge))

# Verificar la cantidad de registros en familiares donde el tipo es hijo o hija
familiares_hijos = [f for f in familiares if f[5] in ('Hijo', 'Hija')]
print("Familiares hijos:", len(familiares_hijos))

# Verificar la cantidad de registros en obras sociales
print("Obras sociales:", len(obras_sociales))

# Verificar la cantidad de registros en se afilian
print("Se afilian:", len(se_afilian))

# Verificar la cantidad de registros en dependencia
print("Dependencia:", len(dependencias))

# Verificar la cantidad de registros en organismos ads
print("Organismos ads:", len(organismos_ads))

# Verificar la cantidad de registros en aseguradoras
print("Aseguradoras:", len(aseguradoras))

# Verificar la cantidad de registros en seguros son provistos
print("Seguros son provistos:", len(seguros_son_provistos))

# Verificar la cantidad de registros en cubre
print("Cubre:", len(cubre))

# Verificar la cantidad de registros en localidades
print("Localidades:", len(localidades))

# Verificar la cantidad de registros en direcciones
print("Direcciones:", len(direcciones))

# Verificar la cantidad de registros en docente tiene direccion
print("Docente tiene direccion:", len(docente_tiene_direccion))

# Verificar la cantidad de registros en empleadores
print("Empleadores:", len(empleadores))

# Verificar la cantidad de registros en contrata aseguradora
print("Contrata aseguradora:", len(contrata_aseguradora))

# Verificar la cantidad de registros en cargos
print("Cargos:", len(cargos))

# Verificar la cantidad de registros en antecedentes profesionales
print("Antecedentes profesionales:", len(antecedentes_profesionales))

# Verificar la cantidad de registros en sector privado
print("Sector privado:", len(sectores_privados))

# Verificar la cantidad de registros en sector publico
print("Sector publico:", len(sectores_publicos))

# Verificar la cantidad de registros en instituciones
print("Instituciones:", len(instituciones))

# Verificar la cantidad de registros en actividades de investigacion
print("Actividades de investigacion:", len(actividades_investigacion))

# Verificar la cantidad de registros en datos de contacto
print("Datos de contacto:", len(datos_contacto))

# Verificar la cantidad de registros en idiomas
print("Idiomas:", len(idiomas))

# Verificar la cantidad de registros en habla
print("Habla:", len(habla))

# Verificar la cantidad de registros en instituciones que certifican idioma
print("Instituciones que certifican idioma:", len(instituciones_certifican_idioma))

# Verificar la cantidad de registros en percibe pacibilidad
print("Percibe pacibilidad:", len(percibe_pacibilidad))

# Verificar la cantidad de registros en titulos
print("Titulos:", len(titulos))

# Verificar la cantidad de registros en docente tiene titulo
print("Docente tiene titulo:", len(docente_tiene_titulo))

# Verificar la cantidad de registros en instituciones que proveen titulo
print("Instituciones que proveen titulo:", len(instituciones_proveen_titulo))

# Verificar la cantidad de registros en cursos
print("Cursos:", len(cursos))

# Verificar la cantidad de registros en empleados que tienen cargo
print("Empleados que tienen cargo:", len(emp_tiene_cargo))

# Verificar la cantidad de registros en antecedentes academicos
print("Antecedentes academicos:", len(antecedentes_academicos))

# Verificar la cantidad de registros en antecedentes academicos que tienen cargo
print("Antecedentes academicos que tienen cargo:", len(ant_acad_tiene_cargo))

# Verificar la cantidad de registros en publicaciones
print("Publicaciones:", len(publicaciones))

# Verificar la cantidad de registros en elabora
print("Elabora:", len(elabora))

# Verificar la cantidad de registros en participaciones cientificas
print("Participaciones cientificas:", len(participaciones_cientificas))

# Verificar la cantidad de registros en actividades de extension universitaria
print("Actividades de extension universitaria:", len(act_exten_univer))

# Verificar la cantidad de registros en actividades de extension que tienen cargo
print("Actividades de extension que tienen cargo:", len(act_ext_tiene_cargo))