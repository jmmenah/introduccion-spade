from datetime import datetime

from spade.agent import Agent
from spade.behaviour import CyclicBehaviour, PeriodicBehaviour
from spade.message import Message
from spade.template import Template


class AgenteEmisor(Agent):
    """Agente que realiza preguntas periodicas y cierra al completar respuestas."""

    def __init__(self, jid, password, receptor_jid, logger_jid, shutdown_event=None):
        super().__init__(jid, password)
        self.receptor_jid = receptor_jid
        self.logger_jid = logger_jid
        self.shutdown_event = shutdown_event

        # Incluye casos conocidos y desconocidos para validar inform/failure.
        self.preguntas = [
            "capital_españa",
            "lenguaje_spade",
            "edad_universo",
            "protocolo_agentes",
            "creador_python",
            "nombre_universidad",
        ]
        self.indice_pregunta = 0
        self.respuestas_recibidas = 0

    async def enviar_al_logger(self, original_msg, behaviour):
        """Envia una copia de auditoria al logger (Mejora 4)."""
        log_msg = Message(to=self.logger_jid)
        log_msg.set_metadata("performative", "inform")
        log_msg.set_metadata("log_type", "audit")

        timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        performativa = original_msg.get_metadata("performative")
        log_msg.body = f"[{timestamp}] {self.jid} -> {original_msg.to} [{performativa}]: {original_msg.body}"

        await behaviour.send(log_msg)

    class PreguntarBehaviour(PeriodicBehaviour):
        async def run(self):
            if self.agent.indice_pregunta < len(self.agent.preguntas):
                concepto = self.agent.preguntas[self.agent.indice_pregunta]
                self.agent.indice_pregunta += 1

                msg = Message(to=self.agent.receptor_jid)
                msg.set_metadata("performative", "query-if")
                msg.set_metadata("timestamp", datetime.now().strftime("%Y-%m-%dT%H:%M:%S"))
                msg.body = concepto

                await self.send(msg)
                await self.agent.enviar_al_logger(msg, self)
                print(f"[EMISOR] Preguntando por: '{concepto}'...")
            else:
                self.kill()

    class RecibirRespuestasBehaviour(CyclicBehaviour):
        async def run(self):
            msg = await self.receive(timeout=10)

            if msg:
                performativa = msg.get_metadata("performative")

                if performativa == "inform":
                    print(f"[EMISOR] Respuesta EXITOSA de {msg.sender}: '{msg.body}'\n")
                    self.agent.respuestas_recibidas += 1
                elif performativa == "failure":
                    print(f"[EMISOR] Respuesta FALLIDA de {msg.sender}: '{msg.body}'\n")
                    self.agent.respuestas_recibidas += 1

                if self.agent.respuestas_recibidas >= len(self.agent.preguntas):
                    print("[EMISOR] Todas las preguntas han sido respondidas. Notificando al main...")
                    if self.agent.shutdown_event is not None:
                        self.agent.shutdown_event.set()
                    # Main coordina la parada final para evitar condiciones de carrera.
                    self.kill()

    async def setup(self):
        print(f"[EMISOR] Agente {self.jid} iniciado")

        template_inform = Template()
        template_inform.set_metadata("performative", "inform")

        template_failure = Template()
        template_failure.set_metadata("performative", "failure")

        template_general = template_inform | template_failure

        recv_behaviour = self.RecibirRespuestasBehaviour()
        self.add_behaviour(recv_behaviour, template_general)

        send_behaviour = self.PreguntarBehaviour(period=4)
        self.add_behaviour(send_behaviour)

