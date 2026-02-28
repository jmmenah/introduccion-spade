# Índice de Documentación
**Asignatura:** Sistemas Multiagente  
**Grado:** Ingeniería Informática - Universidad de Jaén  
**Autor:** Juan Manuel Mena Hernández

---

## Estructura del Proyecto

### 1. Código Fuente Base y Configuración
El sistema requiere el servidor XMPP nativo de SPADE (`spade run`).
* `main.py`: Script principal que orquesta la creación, inicio y parada de los agentes.
* `emisor.py`: Agente encargado de iniciar la comunicación y enviar datos.
* `receptor.py`: Agente encargado de escuchar, procesar y responder.

### 2. Mejoras Implementadas

* **[Mejora 1 — Respuesta del receptor (⭐ Fácil)](./mejora1/doc.md)**
  * **Objetivo:** Implementación de comunicación bidireccional mediante un acuse de recibo.
  * **Performativas FIPA-ACL:** `inform` (ida), `confirm` (vuelta).
  * **Conceptos clave:** `msg.sender`, `CyclicBehaviour` asíncrono.

* **[Mejora 2 — Mensajes con timestamp (⭐ Fácil)](./mejora2/doc.md)**
  * **Objetivo:** Enriquecimiento de los mensajes con timestamp de envío.
  * **Formato:** Estándar ISO 8601 (`YYYY-MM-DDTHH:MM:SS`).
  * **Conceptos clave:** Módulo `datetime`, inyección de metadatos XMPP (`msg.set_metadata`).