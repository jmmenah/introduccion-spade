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


async def _stop_seguro(agent, nombre):
    if not agent.is_alive():
        return
    try:
        await agent.stop()
    except Exception as exc:
        print(f"[MAIN] Aviso al detener {nombre}: {exc}")


async def main():
    qa_completada_event = asyncio.Event()
    dashboard_cerrado_event = asyncio.Event()

    logger = AgenteLogger(LOGGER_JID, LOGGER_PASS, dashboard_cerrado_event)
    receptor = AgenteReceptor(RECEPTOR_JID, RECEPTOR_PASS, LOGGER_JID)
    emisor = AgenteEmisor(EMISOR_JID, EMISOR_PASS, RECEPTOR_JID, LOGGER_JID, qa_completada_event)

    await logger.start()
    await receptor.start()
    await emisor.start()

    print("Sistema activo (Mejora 6).")
    print("Dashboard: http://localhost:10003/dashboard")
    print("Al terminar preguntas, el dashboard seguira activo hasta parar desde consola (Ctrl+C).")

    try:
        await qa_completada_event.wait()

        logger.marcar_qa_completada()
        print("[MAIN] QA completada. Deteniendo emisor y receptor...")

        await _stop_seguro(emisor, "emisor")
        await _stop_seguro(receptor, "receptor")

        print("[MAIN] Dashboard activo. Pulsa Ctrl+C en consola para finalizar el sistema.")
        await asyncio.Event().wait()
    except asyncio.CancelledError:
        print("\n[MAIN] Solicitud de cierre recibida. Finalizando...")
    finally:
        await _stop_seguro(emisor, "emisor")
        await _stop_seguro(receptor, "receptor")
        await _stop_seguro(logger, "logger")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("[MAIN] Sistema detenido desde consola.")
