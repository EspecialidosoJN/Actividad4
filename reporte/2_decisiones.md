| Decisión | Opción elegida | Alternativa | Razón |
|---|---|---|---|
| Framework | LangGraph | LangChain create_agent | Necesito pausa humana y control de las aristas. |
| Memoria de corto plazo | Checkpointer con thread_id | Reenviar todo el historial a mano | Se guarda solo y permite reanudar. |
| Memoria de largo plazo | Store por usuario | Un archivo JSON suelto | Se consulta por namespace y es parte del mismo ciclo. |
| Modelo | Gemini (nivel gratuito) | Un modelo de pago | Costo cero para pruebas iniciales; los datos manejados son sintéticos. |