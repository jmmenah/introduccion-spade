# Documentación de Análisis y Diseño: Mejora 5 (Protocolo Pregunta-Respuesta)

## 1. Identificación de agentes y responsabilidades
El sistema consolida una arquitectura de tres agentes con roles bien definidos y estado interno:
* **Agente Emisor (Consultor):** Formula preguntas de una lista iterativa. Sella temporalmente sus consultas (Mejora 2) y envía copias al Logger (Mejora 4). Además, debe procesar respuestas de éxito, de fallo (Mejora 5), y órdenes de parada (Mejora 3).
* **Agente Receptor (Sistema Experto):** Aloja una Base de Conocimiento (diccionario) para resolver las dudas. Ejerce el control del ciclo de vida contando las consultas recibidas (Mejora 3). Debe reportar todas sus respuestas y órdenes al Logger (Mejora 4).
* **Agente Logger (Auditor):** Mantiene su rol pasivo registrando todo el tráfico de la red en `log.txt` (Mejora 4).

## 2. Especificación de mensajes y performativas
Se aplica el *FIPA Query Interaction Protocol* combinando las mejoras previas:
* **Consulta (Emisor ---> Receptor):** Performativa `query-if`. Contiene la clave a buscar. Incluye metadato `timestamp`.
* **Respuesta Exitosa (Receptor ---> Emisor):** Performativa `inform`. Contiene el valor encontrado en la KB y `timestamp`.
* **Respuesta Fallida (Receptor ---> Emisor):** Performativa `failure`. Indica que la KB no tiene el dato. Incluye `timestamp`.
* **Orden de Parada (Receptor ---> Emisor):** Performativa `cancel`. Emitida cuando el Receptor alcanza su límite de peticiones.
* **Auditoría (Cualquiera ---> Logger):** Performativa `inform` con `log_type: audit`.

## 3. Diagramas de interacción
El flujo completo incluye validación de estado, consulta a la KB y auditoría transversal.



**Flujo lógico integrado:**
1. `Emisor` envía `query-if` al `Receptor` y copia al `Logger`.
2. `Receptor` recibe mensaje. Si `contador >= UMBRAL`, envía `cancel` al `Emisor` y copia al `Logger`, y luego se detiene (`self.stop()`).
3. Si `contador < UMBRAL`, `Receptor` busca en la KB.
4. `Receptor` envía respuesta (`inform` o `failure`) al `Emisor` y copia al `Logger`.
5. `Emisor` recibe la respuesta filtrada por Templates.
6. Si `Emisor` recibe `cancel`, se detiene (`self.stop()`).

![Diagrama de secuencia](./imagenes/diagrama5.svg)

## 4. Justificación de decisiones de diseño
* **Uso de Templates Combinados:** En el `AgenteEmisor`, se implementa con un Template compuesto mediante el operador lógico OR (`template_inform | template_failure | template_cancel`). 
    * * Justificación: * Libera al programador de procesar mensajes basura; el behaviour de escucha solo se activará ante respuestas válidas del protocolo FIPA o ante la orden crítica de terminación del sistema.
* **Encapsulación del reporte al Logger (Principio DRY):** Se ha diseñado un método auxiliar asíncrono (`enviar_al_logger`) a nivel de la clase del agente, el cual se encarga de construir y despachar el mensaje de auditoría, en lugar de escribir esa lógica repetidas veces dentro del método `run()` de los behaviours.
    * * Justificación: * Esta decisión arquitectónica se fundamenta en el principio *Don't Repeat Yourself* (DRY) para evitar la duplicación de código. Al centralizar la lógica, la inyección del timestamp y la creación de la copia de auditoría ocurren de forma estandarizada. Además, facilita el mantenimiento: si en el futuro se decide cambiar el formato del log, solo hay que modificar un único método. Al ejecutar este método auxiliar justo al lado del `await self.send()` original, se garantiza que el registro audite de manera fiel y exacta los metadatos usados.