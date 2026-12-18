| Herramienta | Tipo | Nivel | Argumentos | Para qué sirve |
|---|---|---|---|---|
| listar_tickets_abiertos | librería | 1 | — | Lista los tickets abiertos que necesitan ser enrutados (id y asunto). |
| leer_ticket | librería | 1 | ticket_id | Lee el contenido completo de UN ticket por su id (por ejemplo T-101). |
| listar_equipos_soporte | librería | 1 | — | Devuelve la lista de los equipos internos a los que se puede enrutar u |
| enrutar_y_preparar_respuesta | librería | 2 | ticket_id, equipo, borrador | Asigna un ticket a un equipo interno específico y adjunta un borrador  |
| estimar_prioridad | propia | 1 | ticket_id | Estima la prioridad (alta, media o baja) de un ticket basándose en su  |
| version_en_pypi | API | 1 | paquete | Consulta en PyPI la versión más reciente publicada de un paquete de Py |
| buscar_documentacion | MCP | 1 | consulta | Busca en la documentación técnica del producto (servidor MCP) y devuel |