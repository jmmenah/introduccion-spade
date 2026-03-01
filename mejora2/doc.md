# Documentación de Análisis y Diseño: Mejora 2 (Mensajes con timestamp)

## 1. Identificación de agentes y responsabilidades
Esta mejora añade contexto temporal a la comunicación existente, modificando las responsabilidades de procesamiento de datos de los agentes:
* **Agente Emisor:** Se le asigna la nueva responsabilidad de **marcar temporalmente** la información. Antes de empaquetar el mensaje, debe calcular la hora exacta del sistema local y adjuntarla tanto a nivel visual (para humanos) como estructural (para máquinas).
* **Agente Receptor:** Se amplía su rol de **parser**. Ahora debe ser capaz de inspeccionar las cabeceras/metadatos del mensaje entrante en busca de campos enriquecidos (en este caso, el timestamp) para extraerlos y presentarlos por separado del cuerpo principal.

## 2. Especificación de mensajes y performativas
Aunque las performativas (`inform` y `confirm`) se mantienen idénticas a la Mejora 1, el esquema de datos del mensaje original (Emisor $\rightarrow$ Receptor) sufre una modificación sustancial:
* **Nuevo contenido (Body):** Pasa de `"Mensaje #X"` a `"Mensaje #X (Generado: YYYY-MM-DDTHH:MM:SS)"`.
* **Nuevos metadatos:** Se introduce el campo `timestamp` en las cabeceras FIPA-ACL del mensaje.
* **Justificación de la especificación:** El protocolo FIPA-ACL permite la inclusión de pares clave-valor definidos por el usuario en los metadatos del mensaje. Utilizar los metadatos para enviar el timestamp separa limpiamente la "carga útil" (el texto para el usuario) de la "información de control" (datos para que el agente receptor los procese lógicamente).

## 3. Diagramas de interacción
El flujo de comunicación es el mismo que en la Mejora 1, pero la estructura del mensaje (`inform`) cambia. A continuación se detalla la interacción orientada a los datos:



**Flujo de transformación del mensaje:**
1.  `Agente Emisor` invoca la API del sistema (módulo `datetime`) $\rightarrow$ Obtiene tiempo `t`.
2.  `Agente Emisor` formatea `t` en ISO 8601 $\rightarrow$ `t_iso`.
3.  Se construye el Mensaje FIPA-ACL:
    * `to` = receptor_jid
    * `metadata.performative` = "inform"
    * `metadata.timestamp` = `t_iso`
    * `body` = "Mensaje #X + `t_iso`"
4.  El mensaje viaja por el servidor XMPP.
5.  `Agente Receptor` lee `msg`.
6.  `Agente Receptor` extrae `msg.body` y `msg.get_metadata("timestamp")` mostrándolos estructurados en consola.

![Diagrama de secuencia](./imagenes/diagrama2.svg)

## 4. Justificación de decisiones de diseño
* **Uso del estándar ISO 8601:** Se decidió utilizar el formato `YYYY-MM-DDTHH:MM:SS` (mediante `strftime("%Y-%m-%dT%H:%M:%S")`) en lugar de formatos locales (como DD/MM/YYYY). Se justifica porque el estándar ISO 8601 es el formato universalmente aceptado en ingeniería de software para el intercambio de fechas, evitando ambigüedades de localización si el emisor y el receptor estuvieran en diferentes zonas geográficas o configuraciones de sistema.
* **Redundancia:** Se ha decidido incluir la fecha tanto en el texto del mensaje (`body`) como en una etiqueta propia (`msg.set_metadata`). De este modo tanto cualquier persona (que lee el cuerpo) como los agentes (que procesan los metadatos) pueden acceder a la información temporal sin necesidad de parsing adicional, mejorando la robustez y flexibilidad del sistema.