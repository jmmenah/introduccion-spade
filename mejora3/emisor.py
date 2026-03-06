from spade.agent import Agent
from spade.behaviour import PeriodicBehaviour, CyclicBehaviour
from spade.message import Message
from datetime import datetime


class AgenteEmisor(Agent):
    """Agente que envía mensajes periódicos y escucha órdenes de parada."""

    def __init__(self, jid, password, receptor_jid, shutdown_event=None):
        super().__init__(jid, password)
        self.receptor_jid = receptor_jid
        self.contador = 0
        self.shutdown_event = shutdown_event

    class EnviarMensajeBehaviour(PeriodicBehaviour):
        async def run(self):
            self.agent.contador += 1
            timestamp_actual = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

            msg = Message(to=self.agent.receptor_jid)
            msg.set_metadata("performative", "inform")
            msg.set_metadata("timestamp", timestamp_actual)
            msg.body = f"Mensaje #{self.agent.contador} (Generado: {timestamp_actual})"

            await self.send(msg)
            print(f"[EMISOR] Enviado: {msg.body}")

    class RecibirConfirmacionBehaviour(CyclicBehaviour):
        async def run(self):
            msg = await self.receive(timeout=10)

            if msg:
                performativa = msg.get_metadata("performative")

                # Gestión de respuestas normales (Mejora 1)
                if performativa == "confirm":
                    print(f"[EMISOR] Acuse de recibo de {msg.sender}: '{msg.body}'\n")

                # --- INICIO MEJORA 3: Gestión de orden de parada ---
                elif performativa == "cancel":
                    print(f"\n[EMISOR] ALERTA DE SISTEMA: Recibida orden de {msg.sender}")
                    print(f"         Motivo: {msg.body}")
                    print("[EMISOR] Deteniendo agente de forma ordenada...")
                    if self.agent.shutdown_event is not None:
                        self.agent.shutdown_event.set()
                    await self.agent.stop()
                # --- FIN MEJORA 3 ---

    async def setup(self):
        print(f"[EMISOR] Agente {self.jid} iniciado")

        # Iniciar escucha primero
        recv_behaviour = self.RecibirConfirmacionBehaviour()
        self.add_behaviour(recv_behaviour)

        # Iniciar envíos
        send_behaviour = self.EnviarMensajeBehaviour(period=3)
        self.add_behaviour(send_behaviour)