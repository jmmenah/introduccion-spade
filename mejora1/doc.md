# Documentación de Análisis y Diseño: Mejora 1

## 1. Descripción del problema que resuelve la mejora
En el código original, el sistema presenta una comunicación unidireccional donde el emisor envía un mensaje cada 3 segundos sin saber si llega a su destino. El receptor solo muestra por consola lo que recibe. La mejora resuelve esta falta de confirmación bidireccional implementando un "acuse de recibo", permitiendo que el emisor sepa certeramente que su mensaje fue recibido y procesado.

## 2. Identificación y descripción de los agentes involucrados
* **Agente Receptor:** Se encarga de escuchar los mensajes entrantes con un timeout de 10 segundos. Su comportamiento se ha modificado para que, inmediatamente después de procesar el mensaje y mostrarlo por consola, genere y envíe un mensaje de respuesta al remitente original (`msg.sender`).
* **Agente Emisor:** Originalmente se limitaba a enviar mensajes mediante un `PeriodicBehaviour`. Se le ha añadido una nueva capacidad de escucha pasiva y continua para capturar las confirmaciones asíncronas que lleguen desde el receptor.

## 3. Behaviours utilizados y justificación

| Agente | Behaviour | Tipo | Justificación                                                                                                                                                                                                      |
| :--- | :--- | :--- |:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Emisor** | `EnviarMensajeBehaviour` | `PeriodicBehaviour` | Ya existente en el código base. Se mantiene para emitir el mensaje inicial periódicamente (cada 3 segundos).                                                                                                       |
| **Emisor** | `RecibirConfirmacionBehaviour` | `CyclicBehaviour` | **Nuevo.** El emisor necesita estar constantemente escuchando en segundo plano las posibles respuestas asíncronas del receptor, de forma concurrente y sin bloquear el envío periódico de los mensajes originales. |
| **Receptor** | `RecibirMensajeBehaviour` | `CyclicBehaviour` | Ya existente en el código base. Se mantiene, pero se amplía su lógica interna para instanciar y enviar el mensaje de respuesta (`confirm`) dentro del mismo ciclo de recepción.                                    |

## 4. Mensajes intercambiados y performativas
* **Mensaje Original de ida:** Utiliza la performativa `inform`. El emisor lo usa para comunicar un dato o hecho (en este caso, el contador secuencial).
* **Mensaje de Confirmación de vuelta:** Utiliza la performativa `confirm`. Generado por el receptor y dirigido al `msg.sender` original para asegurar al emisor que la información anterior fue recibida exitosamente.

## 5. Diagrama de Interacción (Secuencia)



**Flujo de la secuencia:**
1. `AgenteEmisor` (vía `EnviarMensajeBehaviour`) -> Envía mensaje (performativa: **inform**) -> `AgenteReceptor`.
2. `AgenteReceptor` (vía `RecibirMensajeBehaviour`) -> Detecta el mensaje, lo procesa y lo muestra por consola.
3. `AgenteReceptor` -> Envía mensaje de respuesta (performativa: **confirm**) -> `AgenteEmisor` (utilizando la dirección `msg.sender`).
4. `AgenteEmisor` (vía `RecibirConfirmacionBehaviour`) -> Detecta la confirmación asíncrona y muestra el acuse de recibo por pantalla.