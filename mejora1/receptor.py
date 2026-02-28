"""
Agente Receptor
===============
Agente que escucha y recibe mensajes del Agente Emisor
utilizando un CyclicBehaviour para escucha continua.
"""

from spade.agent import Agent
from spade.behaviour import CyclicBehaviour
from spade.message import Message  # NUEVO: Importación necesaria para responder

class AgenteReceptor(Agent):
    """Agente que recibe y procesa mensajes entrantes."""

    class RecibirMensajeBehaviour(CyclicBehaviour):
        """Behaviour cíclico que escucha mensajes entrantes."""

        async def run(self):
            """Espera y procesa un mensaje entrante."""
            # Esperar mensaje con timeout de 10 segundos
            msg = await self.receive(timeout=10)

            if msg:
                print(f"[RECEPTOR] Recibido de {msg.sender}:")
                print(f"           Contenido: {msg.body}")
                print(f"           Performativa: {msg.get_metadata('performative')}")

                # --- INICIO MEJORA 1 ---
                # Crear respuesta dirigida al remitente original
                reply = Message(to=str(msg.sender))
                reply.set_metadata("performative", "confirm")
                reply.body = "Mensaje recibido y procesado correctamente."

                await self.send(reply)
                print(f"[RECEPTOR] Confirmación enviada a {msg.sender}\n")
                # --- FIN MEJORA 1 ---
            else:
                print("[RECEPTOR] Esperando mensajes...")

    async def setup(self):
        """Configura el agente: activa la interfaz web y añade el behaviour."""
        print(f"[RECEPTOR] Agente {self.jid} iniciado")

        self.web.start(hostname="localhost", port=10002)
        print("[RECEPTOR] Web: http://localhost:10002/spade")

        behaviour = self.RecibirMensajeBehaviour()
        self.add_behaviour(behaviour)