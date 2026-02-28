"""
Agente Emisor
=============
Agente que envía mensajes periódicos al Agente Receptor
utilizando el protocolo FIPA-ACL sobre XMPP.
"""

from spade.agent import Agent
from spade.behaviour import PeriodicBehaviour, CyclicBehaviour
from spade.message import Message
from datetime import datetime  # NUEVO: Importación para la Mejora 2

class AgenteEmisor(Agent):
    """Agente que envía mensajes periódicos a un receptor."""

    def __init__(self, jid, password, receptor_jid):
        super().__init__(jid, password)
        self.receptor_jid = receptor_jid
        self.contador = 0

    class EnviarMensajeBehaviour(PeriodicBehaviour):
        """Behaviour periódico que envía mensajes al receptor."""

        async def run(self):
            """Envía un mensaje con un contador incremental y timestamp."""
            self.agent.contador += 1
            
            # --- INICIO MEJORA 2 ---
            # Generar timestamp
            timestamp_actual = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
            # --- FIN MEJORA 2 ---

            msg = Message(to=self.agent.receptor_jid)
            msg.set_metadata("performative", "inform")
            
            # Añadir timestamp como metadato (para procesamiento máquina)
            msg.set_metadata("timestamp", timestamp_actual)
            
            # Añadir timestamp al cuerpo (para lectura humana)
            msg.body = f"Mensaje #{self.agent.contador} (Generado: {timestamp_actual})"

            await self.send(msg)
            print(f"[EMISOR] Enviado: {msg.body}")

    class RecibirConfirmacionBehaviour(CyclicBehaviour):
        """Behaviour cíclico que escucha confirmaciones del receptor (Mejora 1)."""
        async def run(self):
            msg = await self.receive(timeout=10)
            if msg and msg.get_metadata("performative") == "confirm":
                print(f"[EMISOR] Acuse de recibo de {msg.sender}: '{msg.body}'\n")

    async def setup(self):
        """Configura el agente: activa la interfaz web y añade los behaviours."""
        print(f"[EMISOR] Agente {self.jid} iniciado")
        self.web.start(hostname="localhost", port=10001)
        print("[EMISOR] Web: http://localhost:10001/spade")

        recv_behaviour = self.RecibirConfirmacionBehaviour()
        self.add_behaviour(recv_behaviour)

        send_behaviour = self.EnviarMensajeBehaviour(period=3)
        self.add_behaviour(send_behaviour)