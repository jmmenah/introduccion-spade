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
primerapractica/
├── .gitignore           # Archivos y carpetas excluidos del control de versiones
├── README.md            # Este archivo: descripción, instrucciones y propuestas
├── requirements.txt     # Dependencias del proyecto (SPADE)
├── hola_mundo.py        # Agente básico de verificación del entorno
├── emisor.py            # Agente Emisor (PeriodicBehaviour)
├── receptor.py          # Agente Receptor (CyclicBehaviour)
└── main.py              # Script principal que orquesta el sistema
```

## Instalación y configuración

### Paso 1: Clonar el repositorio y abrir el proyecto en PyCharm

El código fuente de esta práctica se encuentra alojado en el repositorio GitLab de la asignatura. El repositorio forma parte del espacio de materiales del curso actual: [https://gitlab.com/ssmmaa/curso2025-26](https://gitlab.com/ssmmaa/curso2025-26).

GitLab ofrece dos protocolos para clonar repositorios: **HTTPS** y **SSH**. A continuación se describe cada uno de ellos, incluyendo los requisitos previos, la configuración necesaria en GitLab y en PyCharm, y el procedimiento de clonado.

#### Opción A — Clonar por HTTPS (recomendada para principiantes)

El protocolo HTTPS es la forma más sencilla de empezar, ya que no requiere generar claves criptográficas. La autenticación se realiza mediante las credenciales de tu cuenta de GitLab.

**Requisitos previos:**

1. Disponer de una cuenta en [GitLab](https://gitlab.com/users/sign_up). Si no tienes una, regístrate de forma gratuita.
2. Tener **Git** instalado en el sistema. Puedes verificarlo abriendo un terminal y ejecutando `git --version`. Si no está instalado, descárgalo desde [https://git-scm.com/downloads](https://git-scm.com/downloads).

**Configuración en GitLab — Token de acceso personal:**

GitLab no permite autenticarse por HTTPS con la contraseña de la cuenta directamente. Es necesario generar un *Personal Access Token* (PAT) que actuará como contraseña durante las operaciones Git. Para crearlo:

1. Inicia sesión en GitLab y accede a **Edit Profile** (icono de tu avatar → *Edit profile*).
2. En el menú lateral izquierdo, selecciona **Access Tokens**.
3. Haz clic en **Add new token** y configúralo con los siguientes valores: asígnale un nombre descriptivo (por ejemplo, `PyCharm SMA`), establece una fecha de expiración (el máximo permitido es un año), y selecciona los *scopes* **read_repository** y **write_repository**.
4. Haz clic en **Create personal access token** y **copia el token generado inmediatamente**, ya que GitLab no lo mostrará de nuevo.

> **Importante:** Guarda el token en un lugar seguro. Si lo pierdes, deberás generar uno nuevo.

**Clonado desde PyCharm por HTTPS:**

1. Abre PyCharm y selecciona **Git → Clone** (o **VCS → Get from Version Control** en versiones anteriores).
2. En el campo **URL**, introduce la dirección HTTPS del repositorio:

```
https://gitlab.com/ssmmaa/curso2025-26/primerapractica.git
```

3. Selecciona el directorio local donde deseas clonar el proyecto y haz clic en **Clone**.
4. PyCharm solicitará las credenciales de autenticación. Introduce tu **nombre de usuario de GitLab** y, como contraseña, pega el **Personal Access Token** generado anteriormente.
5. Si deseas que PyCharm recuerde las credenciales, asegúrate de tener activado el almacén de credenciales en **File → Settings → Appearance & Behavior → System Settings → Passwords** (selecciona *In KeePass* o *In native Keychain*).

**Clonado desde terminal por HTTPS:**

Alternativamente, puedes clonar el repositorio desde la línea de comandos y después abrir la carpeta en PyCharm con **File → Open**:

```bash
git clone https://gitlab.com/ssmmaa/curso2025-26/primerapractica.git
```

Git solicitará tu nombre de usuario y el token de acceso personal como contraseña. Para evitar introducirlos cada vez, puedes activar el almacenamiento de credenciales con:

```bash
git config --global credential.helper store
```

> **Nota:** El comando `credential.helper store` guarda las credenciales en texto plano en el fichero `~/.git-credentials`. En entornos compartidos o de laboratorio, considera usar `credential.helper cache --timeout=3600` para almacenarlas en memoria durante un tiempo limitado (en este ejemplo, una hora).

#### Opción B — Clonar por SSH (recomendada para uso habitual)

El protocolo SSH utiliza un par de claves criptográficas (pública y privada) para autenticarse de forma automática, sin necesidad de introducir credenciales en cada operación. Es la opción más cómoda para el trabajo diario una vez configurada.

**Requisitos previos:**

1. Disponer de una cuenta en [GitLab](https://gitlab.com/users/sign_up).
2. Tener **Git** instalado en el sistema.
3. Disponer de un cliente SSH. En Linux y macOS viene preinstalado. En Windows se incluye con Git for Windows o puede habilitarse desde **Configuración → Aplicaciones → Características opcionales → Cliente OpenSSH**.

**Generación del par de claves SSH:**

Si aún no dispones de un par de claves SSH, genera uno abriendo un terminal y ejecutando:

```bash
ssh-keygen -t ed25519 -C "tu_correo@red.ujaen.es"
```

El comando solicitará la ubicación del fichero (acepta la ruta por defecto `~/.ssh/id_ed25519` pulsando *Enter*) y una frase de paso (*passphrase*) opcional que añade una capa adicional de seguridad. Se generarán dos ficheros: la clave privada (`id_ed25519`), que nunca debe compartirse, y la clave pública (`id_ed25519.pub`), que es la que se registra en GitLab.

> **Nota:** Si tu sistema no soporta el algoritmo Ed25519, puedes usar RSA como alternativa: `ssh-keygen -t rsa -b 4096 -C "tu_correo@red.ujaen.es"`.

**Configuración en GitLab — Registro de la clave pública:**

1. Copia el contenido de la clave pública al portapapeles. En Linux/macOS ejecuta `cat ~/.ssh/id_ed25519.pub` y copia la salida. En Windows, ejecuta `type %USERPROFILE%\.ssh\id_ed25519.pub` en PowerShell o CMD.
2. Inicia sesión en GitLab y accede a **Edit Profile** (icono de tu avatar → *Edit profile*).
3. En el menú lateral izquierdo, selecciona **SSH Keys**.
4. Haz clic en **Add new key**, pega el contenido de la clave pública en el campo **Key**, asígnale un título descriptivo (por ejemplo, `Portátil personal`) y, opcionalmente, establece una fecha de expiración.
5. Haz clic en **Add key**.

Para verificar que la configuración es correcta, ejecuta en un terminal:

```bash
ssh -T git@gitlab.com
```

Si todo está bien configurado, GitLab responderá con un mensaje de bienvenida: `Welcome to GitLab, @tu_usuario!`.

**Configuración en PyCharm para SSH:**

PyCharm utiliza la configuración SSH del sistema operativo de forma nativa. Asegúrate de que la clave privada está en la ubicación estándar (`~/.ssh/id_ed25519`). Si utilizas una ruta diferente o una frase de paso, configura el agente SSH del sistema:

En Linux/macOS, inicia el agente y añade la clave:

```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

En Windows, asegúrate de que el servicio **OpenSSH Authentication Agent** está habilitado y en ejecución desde *Servicios* (`services.msc`), y después ejecuta `ssh-add` en PowerShell.

PyCharm detectará automáticamente la configuración SSH al realizar operaciones Git. No es necesaria ninguna configuración adicional dentro del IDE.

**Clonado desde PyCharm por SSH:**

1. Abre PyCharm y selecciona **Git → Clone**.
2. En el campo **URL**, introduce la dirección SSH del repositorio:

```
git@gitlab.com:ssmmaa/curso2025-26/primerapractica.git
```

3. Selecciona el directorio local de destino y haz clic en **Clone**. Si configuraste una *passphrase* para la clave SSH, el sistema la solicitará en este momento.

**Clonado desde terminal por SSH:**

```bash
git clone git@gitlab.com:ssmmaa/curso2025-26/primerapractica.git
```

#### ¿Qué opción elegir?

Para esta primera práctica, la **Opción A (HTTPS)** es suficiente y permite comenzar a trabajar rápidamente. Sin embargo, se recomienda configurar el acceso por **SSH (Opción B)** durante las primeras semanas del curso, ya que simplifica significativamente el flujo de trabajo con Git a lo largo de todas las prácticas de la asignatura al eliminar la necesidad de introducir credenciales en cada operación.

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

## Entregas

La entrega de esta práctica se gestiona a través del servidor GitLab de prácticas de la asignatura, alojado en la máquina virtual del departamento: [http://suleiman.ujaen.es:8011](http://suleiman.ujaen.es:8011). Cada alumno debe disponer de una cuenta activa en este servidor.

**Creación de la cuenta:** Para registrarte, accede a [http://suleiman.ujaen.es:8011](http://suleiman.ujaen.es:8011) y haz clic en **Register**. Utiliza tu dirección de correo electrónico de alumno de la Universidad de Jaén (`@red.ujaen.es`) para completar el formulario de registro. Tras enviarlo, recibirás un **correo electrónico de confirmación** en tu bandeja de entrada; haz clic en el enlace de activación que contiene para completar el proceso. Si el correo de confirmación no llega pasados unos minutos (revisa también la carpeta de *spam* o *correo no deseado*), ponte en contacto con el profesor para que active tu cuenta manualmente.

El trabajo se organiza en un **único repositorio** con **dos ramas** diferenciadas, una para cada parte de la evaluación. Además, es obligatorio registrar la entrega en PLATEA mediante la subida de un fichero PDF con el enlace al repositorio.

---

### Paso 1 — Crear el repositorio en el servidor de prácticas

Una vez dispongas de tu cuenta en el servidor GitLab de prácticas, crea un nuevo proyecto donde alojarás todo el trabajo de esta práctica:

1. Accede a [http://suleiman.ujaen.es:8011](http://suleiman.ujaen.es:8011) e inicia sesión con tu cuenta.
2. Haz clic en **New project → Create blank project**.
3. Asígnale el nombre `practica1` (o el nombre que el profesor indique).
4. Establece la visibilidad como **Private**.
5. **Desmarca** la opción *Initialize repository with a README* para que el repositorio se cree vacío.
6. Haz clic en **Create project**.

La configuración de acceso por HTTPS o SSH al servidor de prácticas sigue los mismos pasos descritos en el Paso 1 de la sección *Instalación y configuración* de este documento, sustituyendo `gitlab.com` por `suleiman.ujaen.es:8011` en las URLs y, en el caso de SSH, generando una clave específica o registrando la clave pública existente también en el GitLab del servidor de prácticas.

### Paso 2 — Subir la estructura inicial del proyecto clonado

El punto de partida de tu repositorio debe ser el **código base proporcionado** en el repositorio de la asignatura. Para vincularlo con tu repositorio en el servidor de prácticas, abre un terminal en la carpeta del proyecto clonado (Paso 1 de la sección *Instalación y configuración*) y ejecuta los siguientes comandos:

```bash
# Situarse en la carpeta del proyecto clonado
cd primerapractica

# Eliminar el remoto original (el repositorio público de la asignatura)
git remote remove origin

# Añadir como remoto tu repositorio personal en el servidor de prácticas
# Sustituye TU_USUARIO por tu nombre de usuario en el servidor GitLab de prácticas
git remote add origin http://suleiman.ujaen.es:8011/TU_USUARIO/practica1.git

# Subir la estructura inicial a la rama main
git push -u origin main
```

> **Nota:** Si la rama principal de tu repositorio se llama `master` en lugar de `main`, sustituye `main` por `master` en el comando anterior. Puedes comprobar el nombre de la rama activa con `git branch`.

Tras este paso, tu repositorio en el servidor de prácticas contendrá en la rama `main` la estructura inicial del proyecto tal como fue proporcionada: `hola_mundo.py`, `emisor.py`, `receptor.py`, `main.py`, `requirements.txt`, `.gitignore` y este `README.md`. Esta rama actúa como **línea base** y no debe modificarse durante el desarrollo; todo el trabajo se realizará en las ramas específicas que se describen a continuación.

### Paso 3 — Crear las ramas de trabajo

A partir de la rama `main` con el proyecto base, crea las dos ramas de trabajo correspondientes a cada parte de la evaluación:

```bash
# Crear la rama para Análisis y Diseño
git checkout -b analisis-diseno

# Volver a main para crear la segunda rama
git checkout main

# Crear la rama para Implementación
git checkout -b implementacion
```

Alternativamente, puedes crear las ramas directamente desde la interfaz web de GitLab en **Repository → Branches → New branch**, seleccionando `main` como rama de origen.

A partir de este momento, cada parte del trabajo se desarrolla exclusivamente en su rama correspondiente. Cambia entre ramas con `git checkout analisis-diseno` o `git checkout implementacion` según la parte en la que estés trabajando.

---

### Rama `analisis-diseno` — Entrega de Análisis y Diseño

Esta rama contiene la documentación de análisis y diseño de las mejoras realizadas. Sitúate en ella con `git checkout analisis-diseno` y añade toda la documentación requerida.

**Contenido esperado:**

La rama debe contener un documento principal (en formato PDF, Markdown o similar) que incluya, para cada mejora abordada, la documentación de análisis y diseño especificada en su enunciado. Como mínimo, es obligatorio documentar el sistema base (emisor-receptor proporcionado) junto con **al menos una mejora de nivel fácil** para obtener el aprobado. Para cada mejora, el documento debe recoger la identificación de agentes y responsabilidades, la especificación de mensajes y performativas FIPA-ACL, los diagramas de interacción (secuencia, AUML o similares) y la justificación de las decisiones de diseño adoptadas.

Los diagramas pueden elaborarse con cualquier herramienta (draw.io, PlantUML, Mermaid, herramientas UML, o incluso diagramas dibujados a mano y escaneados con buena legibilidad). Se recomienda incluirlos como imágenes incrustadas en el documento principal o como ficheros independientes dentro de una carpeta `diagramas/`.

**Estructura recomendada de la rama:**

```
analisis-diseno
├── (ficheros base del proyecto heredados de main)
├── analisis-diseno.pdf      # Documento principal (alternativa: .md)
└── diagramas/               # Diagramas de interacción y arquitectura
    ├── secuencia-mejora1.png
    ├── secuencia-mejora3.png
    └── arquitectura-mejora4.png
```

**Subida de cambios:**

```bash
git checkout analisis-diseno
git add .
git commit -m "Añadir documentación de análisis y diseño de la Mejora 1"
git push origin analisis-diseno
```

---

### Rama `implementacion` — Entrega de Implementación

Esta rama contiene el código fuente funcional de la práctica, incluyendo tanto el sistema base como todas las mejoras implementadas. Sitúate en ella con `git checkout implementacion` y desarrolla todo el código sobre esta rama.

**Contenido esperado:**

La rama debe contener todo el código necesario para ejecutar el sistema, incluyendo el fichero `requirements.txt` actualizado con las dependencias necesarias y el código fuente de los agentes organizado de forma clara. Como mínimo, el código debe incluir el sistema base funcional junto con **al menos una mejora de nivel fácil** correctamente implementada para obtener el aprobado. El código debe ejecutarse correctamente sin errores y cumplir con los requisitos de cada mejora implementada.

Se recomienda actualizar el `README.md` en esta rama para incluir una breve descripción de las mejoras implementadas, las instrucciones para ejecutar el sistema y cualquier consideración especial que el evaluador deba tener en cuenta (puertos utilizados, ficheros de configuración adicionales, etc.).

**Estructura recomendada de la rama:**

```
implementacion
├── README.md              # Actualizado con instrucciones y mejoras implementadas
├── requirements.txt       # Dependencias del proyecto (actualizado si es necesario)
├── .gitignore             # Exclusión de venv/, __pycache__/, .idea/, etc.
├── hola_mundo.py          # Agente de verificación del entorno
├── emisor.py              # Agente Emisor (con mejoras aplicadas)
├── receptor.py            # Agente Receptor (con mejoras aplicadas)
├── main.py                # Script principal de orquestación
├── logger.py              # (si se implementa la Mejora 4)
└── ...                    # Ficheros adicionales según las mejoras
```

**Subida de cambios:**

```bash
git checkout implementacion
git add .
git commit -m "Implementar Mejora 1: respuesta del receptor con confirm"
git push origin implementacion
```

> **Importante:** No incluyas en el repositorio la carpeta del entorno virtual (`venv/`), ficheros de caché de Python (`__pycache__/`), ni ficheros de configuración del IDE (`.idea/`). Todos ellos deben estar recogidos en el `.gitignore` heredado del proyecto base. El evaluador creará su propio entorno virtual e instalará las dependencias a partir del `requirements.txt`.

---

### Entrega en PLATEA

Además del trabajo en el servidor GitLab de prácticas, es obligatorio registrar la entrega en la plataforma de docencia virtual **PLATEA**. Para ello, el alumno deberá subir a la tarea correspondiente un fichero PDF que contenga, como mínimo, la siguiente información:

1. **Nombre completo** del alumno y **curso académico**.
2. **Enlace al repositorio** en el servidor GitLab de prácticas, con el formato `http://suleiman.ujaen.es:8011/TU_USUARIO/practica1`.
3. **Confirmación** de que el repositorio contiene las dos ramas de trabajo (`analisis-diseno` e `implementacion`) con el contenido actualizado.
4. Opcionalmente, un **resumen breve** de las mejoras abordadas en cada rama.

> **Importante:** La subida del PDF en PLATEA es un requisito imprescindible para que la práctica se considere entregada. Un repositorio correctamente completado en el servidor de prácticas pero sin el correspondiente registro en PLATEA no será evaluado.

---

### Consideraciones generales sobre las entregas

El repositorio debe estar creado en el servidor GitLab de prácticas de la asignatura ([http://suleiman.ujaen.es:8011](http://suleiman.ujaen.es:8011)), no en GitLab.com ni en ningún otro servicio externo. El contenido evaluable de cada rama será el que se encuentre en el servidor en el momento de la fecha límite de entrega; los *commits* posteriores a dicha fecha no se tendrán en cuenta.

Se valorará positivamente el uso adecuado de Git a lo largo del desarrollo. Cada *commit* debe representar un **avance significativo y coherente** en el trabajo: la adición de una funcionalidad concreta, la corrección de un error identificado, la incorporación de un nuevo diagrama, etc. El mensaje del *commit* debe describir con claridad qué progreso aporta (por ejemplo, `"Implementar envío de confirmación con performativa confirm"` o `"Añadir diagrama de secuencia de la Mejora 3"`). Git es una herramienta de **control de versiones**, no un sistema de copias de seguridad; *commits* con mensajes genéricos como `"cambios"`, `"copia"`, `"backup"` o `"versión final v2"` reflejan un uso inadecuado de la herramienta y se valorarán negativamente. El historial de *commits* debe permitir reconstruir el proceso de desarrollo seguido por el alumno de forma clara y ordenada.

El **plazo máximo de entrega** y cualquier consideración adicional relativa a las entregas estarán detallados en la actividad correspondiente de PLATEA asociada a esta práctica. Es responsabilidad del alumno consultar dicha actividad para conocer las fechas y condiciones vigentes. Ante cualquier problema con el acceso al servidor GitLab de prácticas, contacta con el profesor lo antes posible y no esperes a la fecha límite para comunicar incidencias técnicas. Ten en cuenta que la atención del profesor solo está garantizada de **lunes a viernes en días laborables**; no se garantiza respuesta durante fines de semana ni festivos.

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
| 1 mejora fácil | 5.0 |
| 2 mejoras fáciles | 6.5 |
| 2 fáciles + 1 media | 7.5 |
| 2 fáciles + 2 medias | 8.5 |
| 2 fáciles + 2 medias + 1 difícil | 9.5 |
| Todas las mejoras | 10.0 |

> **Nota:** La documentación mínima para obtener el aprobado debe incluir la descripción de la arquitectura del sistema emisor-receptor proporcionado (identificando los agentes, sus behaviours y el flujo de mensajes) junto con la documentación completa de al menos una mejora de nivel fácil. Entregar únicamente la documentación del ejemplo base sin ninguna mejora no alcanza la calificación mínima para aprobar.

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
| 1 mejora fácil | 5.0 |
| 2 mejoras fáciles | 6.5 |
| 2 fáciles + 1 media | 7.5 |
| 2 fáciles + 2 medias | 8.5 |
| 2 fáciles + 2 medias + 1 difícil | 9.5 |
| Todas las mejoras | 10.0 |

> **Nota:** Una mejora cuyo código no funciona correctamente se considerará no completada a efectos de esta calificación, independientemente del esfuerzo invertido. Entregar únicamente el ejemplo base funcional sin ninguna mejora implementada no alcanza la calificación mínima para aprobar.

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

- [Repositorio GitLab de la asignatura (curso 2025-26)](https://gitlab.com/ssmmaa/curso2025-26) — Materiales de prácticas y ejemplos del curso actual.
- [Repositorio de esta práctica](https://gitlab.com/ssmmaa/curso2025-26/primerapractica) — Código fuente y enunciado de la Práctica 1.
- [Servidor de prácticas (Suleiman)](http://suleiman.ujaen.es:8011) — Instrucciones detalladas y rúbricas.