import asyncio

from emisor import AgenteEmisor
from logger import AgenteLogger
from receptor import AgenteReceptor

# Configuracion JIDs
EMISOR_JID = "emisor@localhost"
EMISOR_PASS = "password_emisor"
RECEPTOR_JID = "receptor@localhost"
RECEPTOR_PASS = "password_receptor"
LOGGER_JID = "logger@localhost"
LOGGER_PASS = "password_logger"


async def main():
    shutdown_event = asyncio.Event()

    logger = AgenteLogger(LOGGER_JID, LOGGER_PASS)
    receptor = AgenteReceptor(RECEPTOR_JID, RECEPTOR_PASS, LOGGER_JID)
    emisor = AgenteEmisor(EMISOR_JID, EMISOR_PASS, RECEPTOR_JID, LOGGER_JID, shutdown_event)

    await logger.start()
    await receptor.start()
    await emisor.start()

    print("Sistema activo (Mejora 5). Se cerrara automaticamente al completar todas las preguntas y respuestas o con Ctrl+C.")

    try:
        await shutdown_event.wait()
    except KeyboardInterrupt:
        print("\nDeteniendo agentes...")

    await emisor.stop()
    await receptor.stop()
    await logger.stop()


if __name__ == "__main__":
    asyncio.run(main())

