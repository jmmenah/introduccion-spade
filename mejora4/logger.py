from spade.agent import Agent
from spade.behaviour import CyclicBehaviour


class AgenteLogger(Agent):
    """Agente centralizado que registra toda la actividad del sistema en un archivo."""

    class EscribirLogBehaviour(CyclicBehaviour):
        async def run(self):
            # Esperar mensajes de auditoría
            msg = await self.receive(timeout=10)

            if msg:
                # Extraemos el contenido preparado por el agente remitente
                linea_log = msg.body

                # Guardar en archivo de forma segura
                with open("log.txt", "a", encoding="utf-8") as f:
                    f.write(linea_log + "\n")

                print(f"[LOGGER] Evento registrado de {msg.sender}")

    async def setup(self):
        print(f"[LOGGER] Agente {self.jid} iniciado")
        self.web.start(hostname="localhost", port=10003)

        # Añadir el behaviour de escucha continua
        b = self.EscribirLogBehaviour()
        self.add_behaviour(b)