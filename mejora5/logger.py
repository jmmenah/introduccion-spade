from spade.agent import Agent
from spade.behaviour import CyclicBehaviour


class AgenteLogger(Agent):
    """Agente centralizado que registra la actividad en un archivo."""

    class EscribirLogBehaviour(CyclicBehaviour):
        async def run(self):
            msg = await self.receive(timeout=10)

            if msg:
                linea_log = msg.body
                with open("log.txt", "a", encoding="utf-8") as archivo:
                    archivo.write(linea_log + "\n")
                print(f"[LOGGER] Evento registrado de {msg.sender}")

    async def setup(self):
        print(f"[LOGGER] Agente {self.jid} iniciado")
        self.web.start(hostname="localhost", port=10003)

        comportamiento = self.EscribirLogBehaviour()
        self.add_behaviour(comportamiento)

