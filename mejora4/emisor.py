from spade.agent import Agent
from spade.behaviour import PeriodicBehaviour, CyclicBehaviour
from spade.message import Message
from datetime import datetime


class AgenteEmisor(Agent):
    """Agente que envía mensajes periódicos y reporta al Logger."""

    def __init__(self, jid, password, receptor_jid, logger_jid, shutdown_event=None):
        super().__init__(jid, password)
        self.receptor_jid = receptor_jid
        self.logger_jid = logger_jid  # Añadido en Mejora 4
        self.contador_envios = 0
        self.shutdown_event = shutdown_event

    # --- MÉTODO AUXILIAR PARA EL LOGGER (Mejora 4) ---
    async def enviar_al_logger(self, original_msg, behaviour):
        """Genera una copia del mensaje y la envía al agente auditor."""
        log_msg = Message(to=self.logger_jid)
        log_msg.set_metadata("performative", "inform")
        log_msg.set_metadata("log_type", "audit")

        timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        performativa = original_msg.get_metadata("performative")

        # Formateamos el texto que se escribirá en el txt
        log_msg.body = f"[{timestamp}] {self.jid} -> {original_msg.to} [{performativa}]: {original_msg.body}"

        await behaviour.send(log_msg)

    class EnviarMensajeBehaviour(PeriodicBehaviour):
        async def run(self):
            self.agent.contador_envios += 1

            # Crear mensaje original (Mejora 1)
            msg = Message(to=self.agent.receptor_jid)
            msg.set_metadata("performative", "inform")

            # Añadir timestamp (Mejora 2)
            msg.set_metadata("timestamp", datetime.now().strftime("%Y-%m-%dT%H:%M:%S"))
            msg.body = f"Hola receptor, este es mi mensaje número {self.agent.contador_envios}"

            # 1. Enviar al Receptor
            await self.send(msg)
            print(f"[EMISOR] Mensaje {self.agent.contador_envios} enviado al receptor.")

            # 2. Enviar copia al Logger (Mejora 4)
            await self.agent.enviar_al_logger(msg, self)

    class RecibirRespuestaBehaviour(CyclicBehaviour):
        async def run(self):
            msg = await self.receive(timeout=10)

            if msg:
                performativa = msg.get_metadata("performative")

                if performativa == "confirm":
                    print(f"[EMISOR] Acuse de recibo de {msg.sender}: {msg.body}\n")

                # Mejora 3: Parada coordinada
                elif performativa == "cancel":
                    print(f"[EMISOR] ALERTA: {msg.body}. Deteniendo agente...")
                    if self.agent.shutdown_event is not None:
                        self.agent.shutdown_event.set()
                    await self.agent.stop()

    async def setup(self):
        print(f"[EMISOR] Agente iniciado")

        # Comportamiento de escucha
        recv_behaviour = self.RecibirRespuestaBehaviour()
        self.add_behaviour(recv_behaviour)

        # Comportamiento de envío (cada 3 segundos)
        send_behaviour = self.EnviarMensajeBehaviour(period=3)
        self.add_behaviour(send_behaviour)