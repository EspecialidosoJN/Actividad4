# Enrutador de correo soporte al cliente (prototipo ficticio utilizando técnicas reales)

## Problema
Los correos de soporte al cliente son catalogados manualmente segun el Dominio del problema, posteriormente cada equipo de soporte tiene que corroborar sus asignaciones Se gasta tiempo humano catalogando correos y se ocacionalmente se cometen errores de asignación, adicional un porcentaje importante de tickets son respuestas informativas repetitivas

## Qué hace el agente
- Lee los tickets abiertos y escribe una potencial respuesta en caso de estar en el banco de documentación
- Envia el correo al equipo más afin al problema

## Qué NO hace
- No accede a base de datos de clientes
- No envia correos directamente a clientes
- No deduce datos de productos que no esten en la documentación

## Instalación (paso a paso)
1. `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. Copia `env_example` a `.env` y pega TU llave de Gemini (el archivo `.env` NO se sube: está en `.gitignore`)
5. **Arranque:** `python src/main.py`

## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| PyPI (API JSON) | API | Verificar si el usuario tiene una versión antigua del SDK cuando reporta errores. |
| Documentación Técnica (servidor MCP) | MCP | Consultar manuales y límites de uso para redactar borradores precisos en los tickets antes de enrutarlos. |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite`), nivel gratuito.

## Estructura
`src/` código (p1 a p5 = una sección de la rúbrica cada uno) · `reporte/` evidencia generada · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código: se leen del `.env`. Los datos son sintéticos.
