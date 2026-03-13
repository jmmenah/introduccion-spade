# Documentación de Análisis y Diseño: Mejora 3 (Parada automática)

## 1. Identificación de agentes y responsabilidades
Con esta mejora, el sistema evoluciona de un ciclo de ejecución infinito a uno finito y controlado, modificando el ciclo de vida de los agentes:
* **Agente Receptor:** Asume el nuevo rol de **Coordinador de Ciclo de Vida**. Pasa a tener un *estado interno* (un contador de mensajes recibidos y un umbral máximo). Tiene la responsabilidad de monitorear este estado y, al alcanzar el umbral, iniciar el protocolo de finalización informando al emisor antes de detenerse.
* **Agente Emisor:** Mantiene su rol de productor de mensajes, pero su comportamiento de escucha pasiva (`RecibirConfirmacionBehaviour`) asume una nueva responsabilidad: **Monitor de Interrupciones**. Ahora debe ser capaz de discriminar entre mensajes de rutina (confirmaciones) y señales críticas del sistema (órdenes de parada), reaccionando a estas últimas deteniendo su propia ejecución.

## 2. Especificación de mensajes y performativas
A los mensajes previamente definidos (`inform` para envío y `confirm` para acuse de recibo), se añade un nuevo tipo de mensaje de control:
* **Mensaje de Parada Coordinada (Receptor $\rightarrow$ Emisor):**
    * **Performativa:** `cancel`.
    * **Contenido (`body`):** "Límite de mensajes alcanzado. Deteniendo operaciones."
    * **Justificación FIPA-ACL:** Se elige la performativa `cancel` porque, según la especificación FIPA, se utiliza cuando un agente desea solicitar a otro agente que detenga la ejecución de una acción que previamente le había pedido o que está realizando (en este caso, el envío periódico de mensajes mediante `inform`). Es semánticamente más correcta que un simple `inform` para denotar una interrupción de proceso.

## 3. Diagramas de interacción
El flujo ahora incluye un ciclo repetitivo hasta N-1, y una rama divergente para el enésimo mensaje que desencadena la parada.


[Bucle: 1 hasta N-1 mensajes]
1. Emisor   --- (inform + timestamp) ---> Receptor
2. Receptor --- (confirm)            ---> Emisor

[Mensaje N: Último mensaje]
3. Emisor   --- (inform + timestamp) ---> Receptor
4. Receptor detecta que contador == umbral.
5. Receptor --- (cancel)             ---> Emisor
6. Receptor ejecuta self.stop()
7. Emisor recibe (cancel) y ejecuta self.stop()

![Diagrama de secuencia](./imagenes/diagrama3.svg)

## 4. Justificación de decisiones de diseño

Para la implementación de esta mejora, se han tomado varias decisiones arquitectónicas fundamentadas en las buenas prácticas de los sistemas multiagente:

* **Gestión del Estado Interno del Agente:** Se ha decidido declarar `self.mensajes_recibidos = 0` y `self.UMBRAL_MENSAJES = 5` en el método `__init__` del `AgenteReceptor` (accediendo a ellos vía `self.agent` desde el behaviour), en lugar de usar variables locales dentro del `RecibirMensajeBehaviour`. 
  * *Justificación:* El estado (cuántos mensajes se han procesado) es una propiedad del agente en su conjunto, no solo de una de sus tareas. Si en el futuro el agente tuviera otros behaviours que dependieran de este contador, alojarlo a nivel de clase garantiza que la memoria sea compartida y accesible por todos sus procesos internos.

* **Mecanismo de Parada Coordinada:**
  Cuando el receptor alcanza el umbral, no ejecuta `self.agent.stop()` de forma inmediata y silenciosa. Primero, emite un mensaje de aviso al emisor.
  * *Justificación:* Una terminación abrupta (cerrar el proceso receptor sin avisar) es una mala práctica. Provocaría que el emisor siguiera gastando recursos intentando enviar mensajes a un "agente fantasma", generando excepciones de red o saturando el servidor XMPP con mensajes no entregados. El envío previo del mensaje de control permite un mejor cierre de todo el ecosistema.

* **Elección de la Performativa FIPA-ACL para la parada:**
  Se ha seleccionado la performativa `cancel` para el mensaje de finalización (`Receptor -> Emisor`).
  * *Justificación:* Según la especificación de FIPA, `cancel` es la performativa estándar utilizada cuando un agente desea solicitar a otro que detenga la ejecución de una acción rutinaria (en este caso, la emisión periódica). Se descartó usar `inform` con un texto especial en el body, ya que obligaría al emisor a parsear cadenas de texto (propenso a errores). Al usar `cancel` en los metadatos, el agente emisor puede tomar decisiones lógicas basadas puramente en la performativa estructural del mensaje.

* **Delegación de la terminación en el hilo principal (`main.py`):**
  La invocación de `await self.agent.stop()` detiene los behaviours y desconecta a los agentes del servidor XMPP. Además, el `AgenteEmisor` activa un `shutdown_event` cuando recibe `cancel`, y `main.py` queda bloqueado en `await shutdown_event.wait()` para finalizar automáticamente sin depender de `Ctrl+C`.
  * *Justificación:* Se mantiene la separación de responsabilidades (los agentes gestionan su ciclo de vida), pero se evita dejar el proceso principal en ejecución tras la parada coordinada. Con ello, al enviarse el último mensaje (`cancel`), se cierra de forma limpia todo el programa.
