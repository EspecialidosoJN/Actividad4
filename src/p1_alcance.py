# ✏️ SECCIÓN 1 · PROBLEMA Y ALCANCE (15 pts)  ·  archivo: p1_alcance.py
# Reemplaza TODO lo que está entre comillas por TU proyecto (puede ser el de la Unidad 3).
# Escribe tareas VERIFICABLES («agenda la reunión en Calendar»), no vagas («ayuda al equipo»).

PROYECTO = {
    # ── Nombre corto del proyecto (aparece en el README y en LangSmith)
    "nombre": "Enrutador de correo soporte al cliente (prototipo ficticio utilizando técnicas reales)",

    # ── Los cuatro elementos que pide la rúbrica: situación, brecha, impacto y necesidad
    "situacion": "Los correos de soporte al cliente son catalogados manualmente segun el Dominio del problema, posteriormente cada equipo de soporte tiene que corroborar sus asignaciones",
    "brecha":    "Se gasta tiempo humano catalogando correos y se ocacionalmente se cometen errores de asignación, adicional un porcentaje importante de tickets son respuestas informativas repetitivas",
    "impacto":   "Los tickets pueden tardar más de 1 dia en ser atendidos cuando el primer enrutamiento es erroneo, el equipo de soporte al cliente trabaja a marchas forzadas por el aumento de clientes",
    "necesidad": "Un agente que prepare la primera respuesta con fuentes verificables, y posteriormente enrute el correo al equipo correspondiente (respuesta vacia si no hay seguridad en las fuentes)",

    # ── 2 o 3 tareas: (tarea verificable, ¿requiere aprobación humana?, razón de la aprobación)
    "tareas": [
        ("Lee los tickets abiertos y escribe una potencial respuesta en caso de estar en el banco de documentación", False, ""),
        ("Envia el correo al equipo más afin al problema", False, ""),
    ],

    # ── Lo que el agente NO hace (tan importante como lo que hace)
    "no_hace": [
        "No accede a base de datos de clientes",
        "No envia correos directamente a clientes",
        "No deduce datos de productos que no esten en la documentación",
    ],

    # ── Requisitos funcionales (qué debe poder hacer) y no funcionales (latencia, costo, persistencia, seguridad)
    "requisitos_funcionales": [
        "Listar y leer tickets abiertos.",
        "Buscar en la documentación mediante un servidor MCP en línea.",
        "Sugerir respuestas o plantillas de respuesta",
        "Direccionar el correo al equipo correspondiente para completar la atención",
    ],
    "requisitos_no_funcionales": [
        "Clasificar y Direccionar cada solicitud en menos de 30 s con el modelo gratuito.",
        "Recordar las preferencias del usuario aunque el programa se reinicie.",
        "Seguridad: sin acceso a base de datos de clientes ni envio de correos que no sea de la lista interna correspondiente a cada equipo de soporte",
    ],
}

# ── El enlace de TU repositorio de GitHub (acceso de lectura para tu docente). Va también en la portada del reporte.
ENLACE_REPO = "https://github.com/EspecialidosoJN/Actividad4"
