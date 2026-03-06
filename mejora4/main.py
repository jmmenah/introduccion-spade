import spade
import asyncio
from emisor import AgenteEmisor
from receptor import AgenteReceptor
from logger import AgenteLogger  # NUEVO

# Configuración JIDs
EMISOR_JID = "emisor@localhost"
EMISOR_PASS = "password_emisor"
RECEPTOR_JID = "receptor@localhost"
RECEPTOR_PASS = "password_receptor"
LOGGER_JID = "logger@localhost"  # NUEVO
LOGGER_PASS = "password_logger"  # NUEVO

async def main():
    shutdown_event = asyncio.Event()

    # Instanciar agentes (pasando el JID del logger a los que envían)
    logger = AgenteLogger(LOGGER_JID, LOGGER_PASS)
    receptor = AgenteReceptor(RECEPTOR_JID, RECEPTOR_PASS, LOGGER_JID)
    emisor = AgenteEmisor(EMISOR_JID, EMISOR_PASS, RECEPTOR_JID, LOGGER_JID, shutdown_event)

    # Iniciar infraestructura primero
    await logger.start()
    await receptor.start()
    await emisor.start()

    print("Sistema activo. Se cerrará automáticamente al recibir 'cancel' o con Ctrl+C.")

    try:
        await shutdown_event.wait()
    except KeyboardInterrupt:
        print("\nDeteniendo agentes...")

    await emisor.stop()
    await receptor.stop()
    await logger.stop() # NUEVO

if __name__ == "__main__":
    asyncio.run(main())