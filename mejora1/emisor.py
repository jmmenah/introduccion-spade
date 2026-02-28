"""
Agente Emisor
=============
Agente que envía mensajes periódicos al Agente Receptor
utilizando el protocolo FIPA-ACL sobre XMPP.
"""

from spade.agent import Agent
# NUEVO: Se añade CyclicBehaviour a las importaciones
from spade.behaviour import PeriodicBehaviour, CyclicBehaviour
from spade.message import Message


class AgenteEmisor(Agent):
    """Agente que envía mensajes periódicos a un receptor."""

    def __init__(self, jid, password, receptor_jid):

        super().__init__(jid, password)
        self.receptor_jid = receptor_jid
        self.contador = 0

    class EnviarMensajeBehaviour(PeriodicBehaviour):
        """Behaviour periódico que envía mensajes al receptor."""

        async def run(self):
            """Envía un mensaje con un contador incremental."""
            self.agent.contador += 1
            msg = Message(to=self.agent.receptor_jid)
            msg.set_metadata("performative", "inform")
            msg.body = f"Mensaje #{self.agent.contador}"

            await self.send(msg)
            print(f"[EMISOR] Enviado: {msg.body}")

    # --- INICIO MEJORA 1 ---
    class RecibirConfirmacionBehaviour(CyclicBehaviour):
        """Behaviour cíclico que escucha confirmaciones del receptor."""

        async def run(self):
            # Escucha con un pequeño timeout
            msg = await self.receive(timeout=10)

            # Si hay mensaje y su performativa es "confirm"
            if msg and msg.get_metadata("performative") == "confirm":
                print(f"[EMISOR] Acuse de recibo de {msg.sender}: '{msg.body}'\n")
    # --- FIN MEJORA 1 ---

    async def setup(self):
        """Configura el agente: activa la interfaz web y añade los behaviours."""
        print(f"[EMISOR] Agente {self.jid} iniciado")

        self.web.start(hostname="localhost", port=10001)
        print("[EMISOR] Web: http://localhost:10001/spade")

        # NUEVO: Añadir behaviour de recepción de confirmaciones PRIMERO
        # para que esté activo antes de empezar a enviar.
        recv_behaviour = self.RecibirConfirmacionBehaviour()
        self.add_behaviour(recv_behaviour)

        # Enviar mensaje cada 3 segundos
        send_behaviour = self.EnviarMensajeBehaviour(period=3)
        self.add_behaviour(send_behaviour)