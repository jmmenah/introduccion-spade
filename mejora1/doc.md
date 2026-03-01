# Documentación de Análisis y Diseño: Mejora 1 (Respuesta del receptor)

## 1. Identificación de agentes y responsabilidades
En esta mejora participan los dos agentes principales del sistema, cuyas responsabilidades se han visto modificadas para soportar la bidireccionalidad:
* **Agente Emisor:** Originalmente, su único rol era generar y despachar mensajes. Con esta mejora, adquiere la nueva responsabilidad de actuar como **oyente activo**. Ahora debe procesar confirmaciones asíncronas para validar que la información que emite llega a su destino.
* **Agente Receptor:** Originalmente su rol era de consumidor pasivo (recibir y mostrar). Ahora asume la responsabilidad de **notificador**. Tras procesar un mensaje entrante, tiene el deber de extraer el identificador del remitente y construir un nuevo mensaje de respuesta para notificar el éxito de su tarea.

## 2. Especificación de mensajes y performativas
La comunicación pasa de ser unidireccional a un intercambio de solicitud-respuesta.
* **Mensaje de Emisión (Emisor $\rightarrow$ Receptor):** * **Performativa:** `inform`.
    * **Contenido:** Texto con un contador ("Mensaje #X").
    * **Justificación FIPA-ACL:** Según el estándar FIPA, `inform` es la performativa correcta para que un agente comunique un hecho a otro agente, asumiendo que el hecho es verdadero.
* **Mensaje de Respuesta (Receptor $\rightarrow$ Emisor):**
    * **Performativa:** `confirm`.
    * **Contenido:** "Mensaje recibido y procesado correctamente."
    * **Justificación FIPA-ACL:** Se elige `confirm` porque el receptor está confirmando al emisor que una proposición (la recepción y procesamiento del mensaje previo) es verdadera y se ha completado con éxito.

## 3. Diagramas de interacción
El siguiente flujo representa la interacción síncrona/asíncrona entre los agentes:



**Secuencia lógica de comunicación:**
1.  `Agente Emisor` emite mensaje FIPA-ACL con performativa `inform` al buzón del `Agente Receptor`.
2.  `Agente Receptor` intercepta el mensaje, lo lee y lo imprime por su consola local.
3.  `Agente Receptor` extrae la dirección origen mediante `msg.sender` y emite un nuevo mensaje FIPA-ACL con performativa `confirm` hacia dicha dirección.
4.  `Agente Emisor`, que está escuchando en segundo plano, recibe el mensaje, valida que su performativa sea `confirm` y lo registra por consola.

![Diagrama de secuencia](./imagenes/diagrama1.svg)

## 4. Justificación de decisiones de diseño
* **Elección de Behaviours en el Emisor:** Se mantiene el `PeriodicBehaviour` original para el envío, ya que su naturaleza es emitir cada *X* segundos independientemente de otros eventos. Para la recepción de la confirmación, se introduce un `CyclicBehaviour`. Se justifica esta decisión porque las respuestas de red pueden sufrir latencia (son asíncronas); un comportamiento cíclico permite al emisor escuchar en segundo plano de forma continua sin bloquear el hilo principal ni retrasar el envío del siguiente mensaje.
* **Estrategia de enrutamiento:** Se ha utilizado la propiedad dinámica `msg.sender` del mensaje recibido. Esto hace que el receptor sea un componente altamente reutilizable, capaz de responder a cualquier agente que le hable, mejorando el desacoplamiento del sistema.