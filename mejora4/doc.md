# Documentación de Análisis y Diseño: Mejora 4 (Agente Logger)

## 1. Identificación de agentes y responsabilidades
El ecosistema pasa de ser un sistema punto a punto (P2P) a una arquitectura con un servicio de infraestructura compartido.
* **Agente Logger (Nuevo):** Su única responsabilidad es actuar como **Auditor del Sistema**. No interfiere en la lógica de negocio; se limita a escuchar pasivamente los mensajes que le llegan y a persistirlos en el sistema de archivos local (`log.txt`).
* **Agente Emisor:** Además de sus responsabilidades anteriores, asume el rol de **Informador del Registro**. Cada vez que emite un mensaje original hacia el receptor, debe generar una copia (CC) y enviarla al agente Logger.
* **Agente Receptor:** Adquiere también el rol de **Informador del Registro**. Al generar respuestas (`confirm` o `cancel`), debe enviar una copia exacta de su acción al Logger para garantizar que la auditoría del sistema sea bidireccional y completa.

## 2. Especificación de mensajes y performativas
Los mensajes de negocio entre Emisor y Receptor se mantienen (Mejoras 1, 2 y 3). Se introducen los "Mensajes de Auditoría" dirigidos al Logger:
* **Mensajes de Auditoría (Emisor/Receptor $\rightarrow$ Logger):**
    * **Performativa:** `propagate` o `inform`. Se ha elegido `inform` ya que los agentes están informando al Logger de un hecho ocurrido (el envío de un mensaje).
    * **Metadatos adicionales:** Se inyecta `"log_type": "audit"` para que el Logger sepa cómo tratar el mensaje.
    * **Contenido (`body`):** Una cadena formateada que incluye quién envió qué a quién, facilitando la escritura directa en el archivo. Ejemplo: `[2026-03-01T10:00:00] DE: emisor@localhost PARA: receptor@localhost - ACCIÓN: inform - BODY: Mensaje #1`
* **Formato del fichero de Log:** El archivo `log.txt` almacenará texto plano. Cada línea corresponderá a un evento atómico del sistema, estructurado de la siguiente forma: `[TIMESTAMP] EMISOR -> RECEPTOR [PERFORMATIVA]: MENSAJE`.

## 3. Diagramas de interacción
A continuación se detalla la nueva arquitectura de tres agentes y el flujo de la información.



**Secuencia de interacción (Ejemplo de un ciclo completo):**
1. `Emisor` crea el mensaje de negocio (inform) para el `Receptor`.
2. `Emisor` envía el mensaje original al `Receptor`.
3. `Emisor` envía una copia descriptiva al `Logger`.
4. `Logger` recibe la copia y añade una línea a `log.txt`.
5. `Receptor` procesa el mensaje y crea la respuesta (confirm).
6. `Receptor` envía la respuesta original al `Emisor`.
7. `Receptor` envía una copia descriptiva de su respuesta al `Logger`.
8. `Logger` recibe la copia de la respuesta y añade una línea a `log.txt`.

![Diagrama de secuencia](./imagenes/diagrama4.svg)

## 4. Justificación de decisiones de diseño
* **Estrategia de Enrutamiento al Logger:** Se evaluó la opción de que el `Receptor` actuara recibiendo los mensajes del emisor y reenviándolos al Logger junto con sus propias respuestas. Se descartó en favor de una **estrategia descentralizada**: cada agente es responsable de notificar al Logger de sus propias acciones salientes. 
  * *Justificación:* Esto evita sobrecargar al agente receptor con tareas que no son de su dominio y garantiza que, si el receptor falla, el Logger al menos registrará el intento de envío del emisor.
* **Manejo del Archivo (I/O):** El Logger abre el archivo en modo *append* (`open("log.txt", "a")`) en cada ciclo de recepción utilizando un bloque `with`. 
  * *Justificación:* Aunque abrir y cerrar el archivo por cada mensaje tiene un costo de rendimiento menor, garantiza que si el sistema colapsa o se interrumpe abruptamente con `Ctrl+C`, no se pierdan datos por culpa de buffers no vaciados. Además, el modo `"a"` asegura que ejecuciones sucesivas del SMA no sobrescriban el historial previo.