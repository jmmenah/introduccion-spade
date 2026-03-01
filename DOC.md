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
* `logger.py`: Agente de auditoría y monitorización que registra los eventos de la red e interfaz web (introducido en la Mejora 4, ampliado en la Mejora 6).

### 2. Mejoras Implementadas

* **[Mejora 1 — Respuesta del receptor (⭐ Fácil)](./mejora1/doc.md)**
  * **Objetivo:** Implementación de comunicación bidireccional mediante un acuse de recibo.
  * **Performativas FIPA-ACL:** `inform` (ida), `confirm` (vuelta).
  * **Conceptos clave:** `msg.sender`, `CyclicBehaviour` asíncrono.

* **[Mejora 2 — Mensajes con timestamp (⭐ Fácil)](./mejora2/doc.md)**
  * **Objetivo:** Enriquecimiento de los mensajes con timestamp de envío.
  * **Formato:** Estándar ISO 8601 (`YYYY-MM-DDTHH:MM:SS`).
  * **Conceptos clave:** Módulo `datetime`, inyección de metadatos XMPP (`msg.set_metadata`).

* **[Mejora 3 — Contador de mensajes con parada automática (⭐⭐ Media)](./mejora3/doc.md)**
  * **Objetivo:** Gestión del estado interno para limitar el número de interacciones y ejecutar una parada coordinada de los agentes.
  * **Performativas FIPA-ACL:** `cancel` (orden de parada).
  * **Conceptos clave:** Atributos compartidos (`self.agent.mensajes_recibidos`), finalización de ciclo de vida (`await self.agent.stop()`).

* **[Mejora 4 — Tercer agente intermediario (Logger) (⭐⭐ Media)](./mejora4/doc.md)**
  * **Objetivo:** Integración de un agente de infraestructura (logger) para registrar el tráfico del sistema en un archivo de texto plano.
  * **Performativas FIPA-ACL:** `inform` (con metadato `"log_type": "audit"`).
  * **Conceptos clave:** Sistemas multiagente (SMA) de >2 agentes, operaciones I/O en Python (`open("log.txt", "a")`), estrategia descentralizada.

* **[Mejora 5 — Protocolo pregunta-respuesta (⭐⭐⭐ Difícil)](./mejora5/doc.md)**
  * **Objetivo:** Transformación del sistema a un modelo cliente-servidor para consultas sobre una Base de Conocimiento (diccionario).
  * **Performativas FIPA-ACL:** `query-if` (consulta), `inform` (respuesta exitosa), `failure` (respuesta fallida).
  * **Conceptos clave:** *FIPA Query Interaction Protocol*, filtrado de mensajes mediante plantillas lógicas (`Template() | Template()`), estructuras de datos para bases de conocimiento.

* **[Mejora 6 — Interfaz web personalizada (⭐⭐⭐ Difícil)](./mejora6/doc.md)**
  * **Objetivo:** Desarrollo de un panel de monitorización web (Dashboard) en tiempo real para visualizar el estado de los agentes y sus métricas.
  * **Protocolos y herramientas:** HTTP, HTML/CSS integrado, SPADE Web Server (`aiohttp`).
  * **Conceptos clave:** Exposición de estado interno a través de rutas web (`self.web.app.router.add_get`), renderizado asíncrono de vistas, coexistencia del servidor web en el bucle de eventos asíncrono.