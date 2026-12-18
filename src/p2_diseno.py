# ✏️ SECCIÓN 2 · DISEÑO DEL AGENTE (20 pts)  ·  archivo: p2_diseno.py
# El diagrama de tu reporte debe coincidir 1 a 1 con este código: si cambias algo aquí, cambia el diagrama.

# ── Instrucción de sistema. Dice QUÉ hace el agente; NO es un control de seguridad (eso va en p5_controles.py).
PROMPT = """Eres un agente inteligente especializado en el enrutamiento de tickets de soporte técnico.
Tu trabajo es leer los tickets abiertos, investigar la posible causa (usando `version_en_pypi` o `buscar_documentacion` si aplica) y estimar su prioridad.
Con esa información, redacta un borrador de respuesta preciso y útil, y usa la herramienta `enrutar_y_preparar_respuesta` para asignar el ticket al equipo de soporte más adecuado.
Nunca envíes correos directos al cliente ni inventes información técnica. Limítate a preparar el terreno para que los humanos terminen la atención."""

# ── Memoria. True = SQLite en un archivo (sobrevive a un reinicio); False = en RAM (se pierde).
PERSISTENTE = False
MAX_MENSAJES = 24          # cuántos mensajes recientes ve el modelo en cada vuelta (corto plazo)

# ── Qué guarda tu memoria y dónde. Escríbelo con TUS palabras: lo pide la rúbrica.
MEMORIA = {
    "corto_plazo": "La conversación actual y los pasos de razonamiento para catalogar y responder tickets, guardados en el checkpointer.",
    "largo_plazo": "Datos, configuraciones y preferencias estables, guardados en el store por identificador de usuario.",
    "al_reiniciar": "Con PERSISTENTE=False se pierde todo; con True ambos (checkpointer y store) vuelven a leerse del archivo.",
}

# ── Decisión de diseño: ¿LangChain o LangGraph? Justifícala con un requisito NO funcional.
DECISION = {
    "framework": "LangGraph",
    "requisito_no_funcional": "Pausar para aprobación humana y recuperar el estado tras un reinicio (estado persistente).",
    "alternativa": "LangChain create_agent, que oculta el bucle y no deja poner la política entre «el modelo pide» y «se ejecuta».",
    "razon": "El nodo de herramientas guardado (política + interrupt + bitácora) solo es posible controlando las aristas del grafo.",
    "enrutamiento": "Después de «agente», si el último mensaje trae tool_calls va a «herramientas»; si no, termina.",
    "paro": "El modelo responde con texto, o se alcanza recursion_limit (límite de pasos), o el humano rechaza la acción.",
}

# ── Tabla de decisiones de diseño: (decisión, opción elegida, alternativa, razón). Agrega las tuyas.
DECISIONES_DISENO = [
    ("Framework", "LangGraph", "LangChain create_agent", "Necesito pausa humana y control de las aristas."),
    ("Memoria de corto plazo", "Checkpointer con thread_id", "Reenviar todo el historial a mano", "Se guarda solo y permite reanudar."),
    ("Memoria de largo plazo", "Store por usuario", "Un archivo JSON suelto", "Se consulta por namespace y es parte del mismo ciclo."),
    ("Modelo", "Gemini (nivel gratuito)", "Un modelo de pago", "Costo cero para pruebas iniciales; los datos manejados son sintéticos."),
]
