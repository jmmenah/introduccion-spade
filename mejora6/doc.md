# Documentación de Análisis y Diseño: Mejora 6 (Interfaz Web Personalizada)

## 1. Identificación de agentes y responsabilidades
La arquitectura del sistema mantiene los tres agentes:
* **Agente Monitor/Logger:** Pasa de ser un mero transcriptor (en un archivo) a un **Servidor de Monitorización de Estado**. Adquiere un estado interno dinámico (`self.stats`) donde contabiliza en tiempo real los mensajes procesados, clasifica las performativas y guarda el último mensaje del sistema. Expone este estado hacia el exterior a través de un servidor web HTTP embebido.
* **Agente Emisor y Receptor:** Mantienen sus responsabilidades (Protocolo Pregunta-Respuesta, parada coordinada y envío de auditorías al Logger).

## 2. Arquitectura web y rutas
El sistema ahora opera en dos capas de red diferentes de forma concurrente: la capa de agentes (XMPP) y la capa de presentación (HTTP).



**Componentes y Rutas:**
* **Servidor Web Integrado:** Se utiliza el módulo `aiohttp` nativo de SPADE.
* **Ruta de Acceso:** `GET /dashboard`
* **Controlador (`dashboard_controller`):** Método asíncrono que intercepta la petición HTTP, lee el diccionario `self.stats` del agente Monitor, y lo inyecta en una plantilla HTML para renderizar la vista.
* **Refresco:** La interfaz web implementará un refresco automático (vía etiqueta `<meta http-equiv="refresh">`) o peticiones asíncronas para actualizar los datos en tiempo real sin intervención del usuario.

![Diagrama de componentes](./imagenes/diagrama6.svg)

## 3. Diseño de la Interfaz de Usuario
El Dashboard se ha diseña con estática muy limpia. 
El panel consta de 3 secciones principales:
1. **Estado de los Agentes:** Indicadores semafóricos (Activo/Inactivo) del Emisor y Receptor (inferidos por la recepción de mensajes o la orden `cancel`).
2. **Métricas Globales:** Contadores numéricos de "Total Mensajes Intercambiados", "Consultas (query-if)" y "Respuestas (inform/failure)".
3. **Log en Vivo:** Una tarjeta destacada mostrando el *Último Mensaje XMPP Interceptado* (Remitente, Destinatario, Performativa y Cuerpo).

## 4. Justificación de decisiones de diseño
* **Elección de la tecnología web (SPADE Native vs Flask):** Se ha descartado el uso de Flask externo en favor de las capacidades web nativas de SPADE (`self.web`).
  * *Justificación:* Al usar el servidor `aiohttp` integrado en los agentes SPADE, el servidor web y los comportamientos de los agentes comparten el mismo *Event Loop* de forma nativa, segura y eficiente, evitando bloqueos de hilos.
* **Centralización del Dashboard en el Logger:** En lugar de que cada agente tenga su propia interfaz fragmentada, se ha centralizado en el Logger.
  * *Justificación:* El Logger posee la "información" del sistema. Si el Emisor tuviera el dashboard web, no podría saber con exactitud si el Receptor falló al procesar una respuesta, a menos que le pregunte. El Logger ve el tráfico real, lo que permite un acoplamiento débil (el Emisor y Receptor ni siquiera saben que están siendo renderizados en una web).