# Práctica 1: Introducción a SPADE con PyCharm

## Sistemas Multiagente — [Grado en Ingeniería Informática](https://eps.ujaen.es/grados/grado-en-ingenieria-informatica)

**[Universidad de Jaén](https://www.ujaen.es/)** · [Departamento de Informática](https://www.ujaen.es/departamentos/dinformatica/)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
---

## Descripción

Esta práctica introduce los fundamentos del desarrollo de agentes software utilizando **SPADE** (*Smart Python Agent Development Environment*), un framework basado en Python que implementa el estándar FIPA sobre el protocolo de comunicación XMPP. El objetivo es que el alumno adquiera las competencias necesarias para crear, configurar y ejecutar agentes que se comuniquen entre sí mediante mensajes FIPA-ACL.

El proyecto contiene un **sistema Emisor-Receptor** compuesto por dos agentes: un agente emisor que envía mensajes periódicos y un agente receptor que los recibe y muestra por consola. Adicionalmente, se incluye un agente `hola_mundo.py` como ejemplo mínimo para verificar que el entorno de desarrollo está correctamente configurado.

### Servidor XMPP de SPADE

SPADE incorpora su propio servidor XMPP (basado en [PyJabber](https://github.com/javipalanca/pyjabber)), lo que significa que **no es necesario instalar ni configurar ningún servidor XMPP externo** para esta práctica. El servidor se lanza como proceso independiente con el comando `spade run` en un terminal, y permanece activo mientras trabajamos con los agentes.

Cuando se utiliza el servidor de SPADE, los JIDs de los agentes deben usar el dominio `localhost` (por ejemplo, `emisor@localhost`, `receptor@localhost`). Los agentes se registran automáticamente al conectarse y las contraseñas pueden ser cualquier cadena de texto, ya que el servidor las acepta sin validación previa.

> **Nota para prácticas posteriores:** En prácticas avanzadas se trabajará con servidores XMPP externos (como [Prosody IM](https://prosody.im/doc) o servidores públicos como `jabber.fr`) para experimentar con entornos distribuidos y gestión de identidades reales. En esos casos será necesario crear cuentas manualmente en el servidor y utilizar los JIDs y contraseñas correspondientes.

## Requisitos previos

Para poder trabajar con este proyecto, el alumno necesita tener instalados y configurados los siguientes elementos:

- **Python 3.12** (recomendado) instalado en el sistema. Esta versión ofrece soporte activo de seguridad hasta 2028 y mejoras significativas de rendimiento. Versiones ≥ 3.9 son compatibles con SPADE, pero se recomienda 3.12 por estabilidad y soporte a largo plazo.
- **PyCharm** (Community o Professional) como entorno de desarrollo integrado. Los estudiantes de la Universidad de Jaén pueden obtener una licencia educativa gratuita de la versión Professional a través de [JetBrains Education](https://www.jetbrains.com/community/education/#students) usando su correo `@red.ujaen.es`.

> **No es necesario instalar un servidor XMPP externo.** Esta práctica utiliza el servidor XMPP que SPADE incluye de serie, lanzado con el comando `spade run`. En prácticas posteriores se indicará cómo configurar un servidor externo cuando sea necesario.

## Estructura del proyecto

```
practica1-spade/
├── .gitignore           # Archivos y carpetas excluidos del control de versiones
├── README.md            # Este archivo: descripción, instrucciones y propuestas
├── requirements.txt     # Dependencias del proyecto (SPADE)
├── hola_mundo.py        # Agente básico de verificación del entorno
├── emisor.py            # Agente Emisor (PeriodicBehaviour)
├── receptor.py          # Agente Receptor (CyclicBehaviour)
└── main.py              # Script principal que orquesta el sistema
```

## Instalación y configuración

### Paso 1: Abrir el proyecto en PyCharm

Abre PyCharm y selecciona **File → Open** para abrir la carpeta `practica1-spade/`. Si prefieres crear un proyecto nuevo, usa **File → New Project**, selecciona la ubicación deseada y asegúrate de configurar un entorno virtual con **Virtualenv**.

### Paso 2: Configurar el entorno virtual

Si el proyecto no tiene ya un entorno virtual configurado, créalo desde **File → Settings → Project → Python Interpreter**. Selecciona **"Add Interpreter" → Virtualenv Environment → New**. La carpeta `venv/` se creará automáticamente dentro del proyecto. Esta carpeta no debe subirse al repositorio (ya está incluida en el `.gitignore`).

### Paso 3: Instalar SPADE

Existen dos opciones para instalar la biblioteca SPADE en el entorno virtual:

**Opción A — Interfaz gráfica de PyCharm (recomendada):** Accede a **File → Settings → Project → Python Interpreter**, haz clic en el botón **"+"** para añadir un paquete, busca `spade` e instálalo.

**Opción B — Terminal integrado:** Abre el terminal de PyCharm con `Alt+F12` y ejecuta:

```bash
pip install -r requirements.txt
```

Para verificar que la instalación es correcta:

```bash
python -c "import spade; print(spade.__version__)"
```

### Paso 4: Comprender la configuración de los JIDs

Los agentes ya vienen configurados para usar el servidor XMPP de SPADE. En `main.py` encontrarás la sección de configuración con los JIDs predefinidos:

```python
EMISOR_JID = "emisor@localhost"
EMISOR_PASS = "password_emisor"
RECEPTOR_JID = "receptor@localhost"
RECEPTOR_PASS = "password_receptor"
```

Al utilizar el servidor XMPP de SPADE, el dominio siempre es `localhost` y los agentes se registran automáticamente, por lo que las contraseñas pueden ser cualquier cadena. Si deseas añadir más agentes en las mejoras, simplemente elige un nombre de usuario único (por ejemplo, `logger@localhost`) y asígnale cualquier contraseña.

## Ejecución

### Arrancar el servidor XMPP

Antes de ejecutar cualquier agente, es necesario arrancar el servidor XMPP. Abre un terminal en PyCharm (`Alt+F12`) y ejecuta:

```
(venv) $ spade run
```

El servidor quedará en primer plano mostrando un log de actividad. **No cierres este terminal** mientras trabajes con los agentes. Abre un segundo terminal pulsando el botón "+" en la barra de pestañas del terminal.

### Verificación del entorno con Hola Mundo

Antes de trabajar con el sistema completo, ejecuta el agente `hola_mundo.py` en el segundo terminal para comprobar que todo está correctamente configurado:

```
(venv) $ python hola_mundo.py
```

También puedes hacer clic derecho sobre el archivo en PyCharm y seleccionar **Run 'hola_mundo'**, o usar el atajo `Ctrl+Shift+F10`.

La salida esperada es:

```
Agente holamundo@localhost iniciando...
========================================
¡Hola Mundo desde SPADE!
Soy el agente: holamundo@localhost
========================================
```

> **Nota:** Si al ejecutar el agente obtienes un error de conexión, comprueba que el servidor XMPP está activo en el primer terminal (el que ejecuta `spade run`). El servidor debe estar arrancado antes de lanzar cualquier agente.

### Ejecución del sistema Emisor-Receptor

Para iniciar el sistema completo, ejecuta el archivo `main.py` (con el servidor XMPP activo en otro terminal). Este script crea ambos agentes, inicia primero el receptor (para que esté escuchando) y después el emisor, que comienza a enviar mensajes cada 3 segundos.

La salida esperada en la consola de PyCharm es:

```
[RECEPTOR] Agente receptor@localhost iniciado
[RECEPTOR] Web: http://localhost:10002/spade
[EMISOR] Agente emisor@localhost iniciado
[EMISOR] Web: http://localhost:10001/spade
Sistema activo. Presiona Ctrl+C para detener.
[EMISOR] Enviado: Mensaje #1
[RECEPTOR] Recibido de emisor@localhost:
           Contenido: Mensaje #1
           Performativa: inform
[EMISOR] Enviado: Mensaje #2
...
```

### Interfaz web de monitorización

Cada agente expone una interfaz web de monitorización que SPADE genera automáticamente. Mientras el sistema esté en ejecución, puedes acceder a ellas en tu navegador:

- **Agente Emisor:** [http://localhost:10001/spade](http://localhost:10001/spade)
- **Agente Receptor:** [http://localhost:10002/spade](http://localhost:10002/spade)

En estas interfaces podrás consultar el estado del agente, los behaviours activos y el historial de mensajes.

Para detener el sistema, presiona `Ctrl+C` en la consola de PyCharm o utiliza el botón rojo de Stop del IDE.

---

## Conceptos clave utilizados

A lo largo de esta práctica se trabajan los siguientes conceptos fundamentales de la programación de agentes con SPADE, que el alumno debe comprender antes de abordar las propuestas de mejora:

**Agente (`Agent`):** Entidad software autónoma identificada por un JID (*Jabber ID*) único en la red XMPP. Cada agente posee un método `setup()` que se ejecuta automáticamente al iniciarse y donde se configuran sus behaviours.

**Behaviour (Comportamiento):** Unidad lógica que define la actuación del agente. En esta práctica se utilizan tres tipos: `OneShotBehaviour` (se ejecuta una única vez), `PeriodicBehaviour` (se ejecuta de forma periódica con un intervalo configurable) y `CyclicBehaviour` (se ejecuta en bucle infinito, típicamente para escuchar mensajes).

**Mensaje FIPA-ACL (`Message`):** Estructura de comunicación entre agentes conforme al estándar FIPA. Incluye un destinatario (`to`), un cuerpo (`body`), y metadatos como la performativa (`inform`, `request`, `query-if`, `confirm`, etc.) que indica la intención comunicativa del mensaje.

**Programación asíncrona (`async/await`):** SPADE se basa en el módulo `asyncio` de Python. Los métodos `run()`, `setup()`, `send()` y `receive()` son funciones asíncronas que permiten la ejecución concurrente sin bloquear el hilo principal.

---

## Propuestas de mejora — Ejercicio práctico evaluable

Las siguientes propuestas de mejora constituyen el **ejercicio evaluable** de esta práctica. La evaluación se realizará de forma **incremental**: cuantas más mejoras implemente el alumno correctamente, mayor será la calificación obtenida. Cada propuesta está clasificada por nivel de dificultad.

> **Importante — Documentación obligatoria:** Para cada mejora implementada, el alumno deberá entregar, además del código fuente funcional, la **documentación de análisis y diseño** correspondiente. Esta documentación debe incluir, como mínimo: la descripción del problema que resuelve la mejora, la identificación y descripción de los agentes involucrados (nuevos o modificados), los behaviours utilizados y su justificación, los mensajes intercambiados con sus performativas, y un diagrama que refleje la interacción entre agentes (diagrama de secuencia, diagrama de comunicación AUML, o similar). Sin esta documentación, la mejora no se considerará completa a efectos de evaluación.

---

### Mejora 1 — Respuesta del receptor ⭐ Fácil

**Descripción:** Actualmente el receptor se limita a mostrar por consola los mensajes recibidos. Esta mejora consiste en modificar el agente receptor para que, cada vez que reciba un mensaje, envíe un mensaje de confirmación de vuelta al emisor utilizando la performativa `confirm`.

**Qué se espera que el alumno aprenda:** Uso bidireccional de la comunicación entre agentes, construcción de mensajes de respuesta a partir del mensaje recibido (`msg.sender`), y uso de diferentes performativas FIPA-ACL.

**Pistas de implementación:** Dentro del `run()` del `RecibirMensajeBehaviour`, tras procesar el mensaje recibido, crea un nuevo `Message` dirigido a `str(msg.sender)` con performativa `"confirm"`. El emisor, por su parte, necesitará un behaviour adicional (por ejemplo, un `CyclicBehaviour`) dedicado a escuchar estas confirmaciones. Ten en cuenta que un agente puede tener múltiples behaviours activos simultáneamente.

**Documentación requerida:** Diagrama de secuencia que muestre el flujo de mensajes `inform` → `confirm` entre ambos agentes, y descripción del nuevo behaviour del emisor para recibir confirmaciones.

---

### Mejora 2 — Mensajes con timestamp ⭐ Fácil

**Descripción:** Añadir la fecha y hora actual al cuerpo de cada mensaje enviado por el emisor, de forma que el receptor pueda conocer el momento exacto en que fue generado el mensaje.

**Qué se espera que el alumno aprenda:** Uso del módulo `datetime` de Python, enriquecimiento del contenido de los mensajes y formateo de cadenas de texto.

**Pistas de implementación:** Importa `datetime` del módulo estándar de Python y utiliza `datetime.now().strftime(...)` para generar una cadena con la fecha y hora formateada. Incluye esta información en el `body` del mensaje o como un metadato adicional mediante `msg.set_metadata("timestamp", ...)`. Valora qué formato de fecha/hora resulta más adecuado para facilitar su procesamiento posterior.

**Documentación requerida:** Descripción del formato de los mensajes antes y después de la mejora, con ejemplos concretos.

---

### Mejora 3 — Contador de mensajes con parada automática ⭐⭐ Media

**Descripción:** Modificar el agente receptor para que lleve un registro del número total de mensajes recibidos y se detenga automáticamente después de alcanzar un umbral configurable (por ejemplo, 10 mensajes). Al detenerse el receptor, el emisor también debería detectar esta situación y finalizar de forma ordenada.

**Qué se espera que el alumno aprenda:** Gestión de estado interno del agente, uso de atributos de instancia compartidos entre el agente y sus behaviours, finalización coordinada de agentes y control del ciclo de vida (`stop()`).

**Pistas de implementación:** Añade un atributo `self.mensajes_recibidos = 0` en el `__init__` o `setup()` del receptor, e increméntalo en cada recepción. Cuando alcance el umbral, invoca `await self.agent.stop()`. Para la parada coordinada del emisor, considera que una posibilidad es que el receptor envíe un mensaje especial (con performativa distinta, por ejemplo `cancel`) justo antes de detenerse, y que el emisor tenga un behaviour que escuche este tipo de mensajes.

**Documentación requerida:** Diagrama de secuencia que refleje el flujo completo incluyendo el mensaje de finalización, descripción del mecanismo de parada coordinada y justificación de las performativas elegidas.

---

### Mejora 4 — Tercer agente intermediario (Logger) ⭐⭐ Media

**Descripción:** Incorporar al sistema un tercer agente denominado **Logger** cuya función sea recibir copias de todos los mensajes que se intercambian entre el emisor y el receptor, y almacenarlos en un archivo de texto plano a modo de registro de actividad (*log*).

**Qué se espera que el alumno aprenda:** Diseño de sistemas con más de dos agentes, implementación de patrones de observación o auditoría, escritura de archivos en Python y coordinación de múltiples agentes en el script principal.

**Pistas de implementación:** Crea un nuevo archivo `logger.py` con una clase `AgenteLogger` que herede de `Agent`. El emisor deberá modificar su behaviour para enviar una copia de cada mensaje también al Logger (o bien el receptor reenvía los mensajes recibidos al Logger). El Logger utilizará un `CyclicBehaviour` para recibir mensajes y los escribirá en un archivo usando `open("log.txt", "a")`. No olvides registrar al nuevo agente en `main.py` con su propio JID (por ejemplo, `logger@localhost`) y contraseña.

**Documentación requerida:** Diagrama de la nueva arquitectura del sistema con tres agentes, descripción detallada del agente Logger (análisis de sus responsabilidades, diseño de sus behaviours), formato del fichero de log generado y justificación de la estrategia elegida para que el Logger reciba los mensajes (envío directo, reenvío, etc.).

---

### Mejora 5 — Protocolo pregunta-respuesta ⭐⭐⭐ Difícil

**Descripción:** Transformar el sistema para que el emisor actúe como un agente que formula preguntas y el receptor como un agente que las responde. El emisor enviará preguntas utilizando la performativa `query-if` y el receptor responderá con `inform` consultando una base de conocimiento simple (por ejemplo, un diccionario Python con pares clave-valor).

**Qué se espera que el alumno aprenda:** Uso de diferentes performativas del estándar FIPA-ACL más allá de `inform`, diseño de protocolos de interacción, implementación de bases de conocimiento simples y filtrado de mensajes mediante plantillas (*Templates*).

**Pistas de implementación:** Define en el receptor un diccionario con información, por ejemplo: `{"capital_españa": "Madrid", "lenguaje_spade": "Python", ...}`. El emisor enviará mensajes con performativa `"query-if"` y en el cuerpo incluirá la clave de la pregunta. El receptor buscará la respuesta en su diccionario y responderá con `inform` si la conoce o con `failure` si no la encuentra. Para el filtrado de mensajes, investiga el uso de `Template` en SPADE, que permite a un behaviour recibir solo los mensajes que cumplan ciertas condiciones de metadatos.

**Documentación requerida:** Especificación completa del protocolo de interacción (diagrama AUML o diagrama de secuencia detallado), descripción de la base de conocimiento, análisis de todas las performativas utilizadas con justificación de su elección según el estándar FIPA-ACL, y diseño de los Templates empleados para el filtrado.

---

### Mejora 6 — Interfaz web personalizada ⭐⭐⭐ Difícil

**Descripción:** Diseñar y desarrollar una interfaz web propia (independiente de la interfaz de monitorización que SPADE proporciona por defecto) que muestre en tiempo real el estado del sistema multiagente: mensajes enviados, mensajes recibidos, estado de cada agente y estadísticas de comunicación.

**Qué se espera que el alumno aprenda:** Integración de un servidor web con un sistema multiagente, diseño de interfaces de usuario para monitorización, comunicación entre una aplicación web y agentes vía mensajes XMPP, y uso de bibliotecas web de Python como Flask o las capacidades web integradas de SPADE.

**Pistas de implementación:** SPADE permite registrar rutas web personalizadas en cada agente mediante `self.web.add_get(ruta, controlador, template)`. Alternativamente, puedes crear un servidor Flask independiente que actúe como un agente más del sistema y que reciba información del emisor y el receptor para presentarla en una página HTML. Si optas por Flask, asegúrate de que la aplicación web y los agentes SPADE coexistan correctamente en el bucle de eventos asíncrono. Incluye al menos: un panel con el número de mensajes enviados y recibidos, el último mensaje intercambiado y el estado (activo/inactivo) de cada agente.

**Documentación requerida:** Diseño de la arquitectura web (diagrama de componentes), descripción de las rutas y controladores implementados, bocetos o capturas de la interfaz de usuario, análisis de cómo se integra la parte web con los agentes del sistema y descripción de la tecnología web utilizada con justificación de la elección.

---

## Criterios de evaluación

La evaluación de esta práctica se divide en **dos partes independientes**, cada una calificada de **0 a 10 puntos**. Ambas partes son obligatorias y se evalúan por separado.

---

### Parte 1 — Análisis y Diseño (0 a 10 puntos)

Esta parte evalúa la calidad de la documentación de análisis y diseño entregada para cada mejora implementada. Se valora la capacidad del alumno para identificar, modelar y justificar las decisiones tomadas antes y durante el desarrollo.

| Aspecto | Peso | Descripción |
|---------|------|-------------|
| **Identificación de agentes y responsabilidades** | 25% | Se describen correctamente todos los agentes involucrados (nuevos o modificados), sus roles dentro del sistema y las responsabilidades asignadas a cada uno. |
| **Especificación de mensajes y performativas** | 25% | Se detallan los mensajes intercambiados entre agentes, incluyendo las performativas FIPA-ACL utilizadas, el contenido de los mensajes y la justificación de cada elección según el estándar. |
| **Diagramas de interacción** | 30% | Se incluyen diagramas (de secuencia, comunicación AUML o similares) que representan fielmente la interacción entre agentes. Los diagramas son claros, completos y coherentes con la implementación realizada. |
| **Justificación de decisiones de diseño** | 20% | Se argumentan de forma razonada las decisiones adoptadas: elección de tipos de behaviour, estrategias de coordinación, patrones de comunicación y cualquier alternativa considerada. |

La calificación de análisis y diseño se determina de forma incremental según las mejoras documentadas:

| Mejoras documentadas | Calificación máxima |
|----------------------|---------------------|
| Ejemplo base (sin mejoras documentadas) | 5.0 |
| 1 mejora fácil | 6.0 |
| 2 mejoras fáciles | 6.5 |
| 2 fáciles + 1 media | 7.5 |
| 2 fáciles + 2 medias | 8.5 |
| 2 fáciles + 2 medias + 1 difícil | 9.5 |
| Todas las mejoras | 10.0 |

> **Nota:** La documentación del ejemplo base consiste en describir la arquitectura del sistema emisor-receptor proporcionado, identificando los agentes, sus behaviours y el flujo de mensajes. Esta documentación mínima es necesaria para obtener el aprobado en esta parte.

---

### Parte 2 — Implementación (0 a 10 puntos)

Esta parte evalúa la calidad técnica del código entregado, tanto en su correcto funcionamiento como en su organización y estilo.

| Aspecto | Peso | Descripción |
|---------|------|-------------|
| **Código funcional** | 60% | El código se ejecuta correctamente, sin errores, y cumple con todos los requisitos de la mejora propuesta. Los agentes se comunican según lo especificado y el sistema se comporta de forma estable. |
| **Calidad y estilo del código** | 25% | El código está bien organizado, sigue las convenciones de Python (PEP 8), utiliza nombres descriptivos para clases, métodos y variables, e incluye comentarios que facilitan la comprensión. |
| **Robustez y buenas prácticas** | 15% | Se gestionan adecuadamente los posibles errores (conexiones fallidas, mensajes inesperados, etc.), se utiliza correctamente la programación asíncrona y se siguen buenas prácticas de desarrollo con SPADE. |

La calificación de implementación se determina de forma incremental según las mejoras implementadas y funcionales:

| Mejoras implementadas | Calificación máxima |
|-----------------------|---------------------|
| Ejemplo base funcional (sin mejoras) | 5.0 |
| 1 mejora fácil | 6.0 |
| 2 mejoras fáciles | 6.5 |
| 2 fáciles + 1 media | 7.5 |
| 2 fáciles + 2 medias | 8.5 |
| 2 fáciles + 2 medias + 1 difícil | 9.5 |
| Todas las mejoras | 10.0 |

> **Nota:** Una mejora cuyo código no funciona correctamente se considerará no completada a efectos de esta calificación, independientemente del esfuerzo invertido.

---

## Bibliografía y recursos

**Libros de referencia:**

- Mas, A. (2005). *Agentes Software y Sistemas Multi-Agente: Conceptos, Arquitecturas y Aplicaciones*. Pearson Prentice Hall.
- Bellifemine, F., Caire, G. & Greenwood, D. (2007). *Developing Multi-Agent Systems with JADE*. John Wiley & Sons.
- Saint-Andre, P., Smith, K. & Tronçon, R. (2009). *XMPP: The Definitive Guide*. O'Reilly Media.

**Documentación y herramientas en línea:**

- [Documentación oficial de SPADE](https://spade-mas.readthedocs.io/en/latest/) — Framework principal de la práctica.
- [Repositorio GitHub de SPADE](https://github.com/javipalanca/spade) — Código fuente y ejemplos.
- [Guía de inicio rápido de PyCharm](https://www.jetbrains.com/help/pycharm/quick-start-guide.html) — IDE utilizado en la práctica.
- [Documentación de Prosody IM](https://prosody.im/doc) — Servidor XMPP recomendado.
- [Documentación oficial de asyncio](https://docs.python.org/3/library/asyncio.html) — Programación asíncrona en Python.
- [IEEE PES MAS: Standards & Interoperability](https://site.ieee.org/pes-mas/agent-technology/standards-and-interoperability/) — Estándares FIPA-ACL.

**Materiales del curso:**

- [Repositorio GitLab del curso](https://gitlab.com/ssmmaa) — Materiales de prácticas y ejemplos.
- [Servidor de prácticas (Suleiman)](http://suleiman.ujaen.es:8011) — Instrucciones detalladas y rúbricas.

