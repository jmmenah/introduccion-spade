from spade.agent import Agent
from spade.behaviour import CyclicBehaviour
from spade.message import Message
from datetime import datetime


class AgenteReceptor(Agent):
    """Agente que procesa mensajes, controla la parada coordinada y reporta al Logger."""

    def __init__(self, jid, password, logger_jid):
        super().__init__(jid, password)
        self.logger_jid = logger_jid  # Añadido en Mejora 4

        # Estado interno para la parada (Mejora 3)
        self.mensajes_recibidos = 0
        self.UMBRAL_MENSAJES = 5

    # --- MÉTODO AUXILIAR PARA EL LOGGER (Mejora 4) ---
    async def enviar_al_logger(self, original_msg, behaviour):
        """Genera una copia del mensaje y la envía al agente auditor."""
        log_msg = Message(to=self.logger_jid)
        log_msg.set_metadata("performative", "inform")
        log_msg.set_metadata("log_type", "audit")

        timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        performativa = original_msg.get_metadata("performative")

        log_msg.body = f"[{timestamp}] {self.jid} -> {original_msg.to} [{performativa}]: {original_msg.body}"

        await behaviour.send(log_msg)

    class RecibirMensajeBehaviour(CyclicBehaviour):
        async def run(self):
            msg = await self.receive(timeout=10)

            if msg:
                # Solo procesamos si no es una auditoría antigua y es un 'inform' del emisor
                if msg.get_metadata("performative") == "inform" and msg.get_metadata("log_type") != "audit":
                    self.agent.mensajes_recibidos += 1
                    print(
                        f"[RECEPTOR] Recibido: '{msg.body}' (Progreso: {self.agent.mensajes_recibidos}/{self.agent.UMBRAL_MENSAJES})")

                    # Preparamos la respuesta (para el emisor original)
                    reply = Message(to=str(msg.sender))
                    reply.set_metadata("timestamp", datetime.now().strftime("%Y-%m-%dT%H:%M:%S"))

                    # Mejora 3: Evaluar si hemos alcanzado el límite
                    if self.agent.mensajes_recibidos >= self.agent.UMBRAL_MENSAJES:
                        print("[RECEPTOR] Umbral alcanzado. Ordenando parada al Emisor.")
                        reply.set_metadata("performative", "cancel")
                        reply.body = "Límite de mensajes alcanzado. Fin de la simulación."

                        # Enviamos al emisor y al logger
                        await self.send(reply)
                        await self.agent.enviar_al_logger(reply, self)

                        # Detenemos el receptor
                        await self.agent.stop()
                        return

                    else:
                        # Mejora 1: Acuse de recibo normal
                        reply.set_metadata("performative", "confirm")
                        reply.body = f"Mensaje procesado correctamente por el receptor."

                        # Enviamos al emisor y al logger
                        await self.send(reply)
                        await self.agent.enviar_al_logger(reply, self)
                        print("[RECEPTOR] Acuse de recibo enviado.\n")

    async def setup(self):
        print(f"[RECEPTOR] Agente iniciado")
        comportamiento = self.RecibirMensajeBehaviour()
        self.add_behaviour(comportamiento)