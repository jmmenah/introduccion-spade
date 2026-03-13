from datetime import datetime

from spade.agent import Agent
from spade.behaviour import CyclicBehaviour
from spade.message import Message
from spade.template import Template


class AgenteReceptor(Agent):
    """Agente sistema experto que responde consultas y audita al logger."""

    def __init__(self, jid, password, logger_jid):
        super().__init__(jid, password)
        self.logger_jid = logger_jid
        self.consultas_recibidas = 0

        self.conocimiento = {
            "capital_españa": "Madrid",
            "lenguaje_spade": "Python",
            "protocolo_agentes": "FIPA-ACL",
            "creador_python": "Guido van Rossum",
            "nombre_universidad": "Universidad de Jaen",
        }

    async def enviar_al_logger(self, original_msg, behaviour):
        """Envia una copia de auditoria al logger (Mejora 4)."""
        log_msg = Message(to=self.logger_jid)
        log_msg.set_metadata("performative", "inform")
        log_msg.set_metadata("log_type", "audit")

        timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        performativa = original_msg.get_metadata("performative")
        log_msg.body = f"[{timestamp}] {self.jid} -> {original_msg.to} [{performativa}]: {original_msg.body}"

        await behaviour.send(log_msg)

    class ResponderConsultasBehaviour(CyclicBehaviour):
        async def run(self):
            msg = await self.receive(timeout=10)

            if msg:
                if msg.get_metadata("performative") == "query-if" and msg.get_metadata("log_type") != "audit":
                    self.agent.consultas_recibidas += 1
                    pregunta = msg.body

                    print(f"[RECEPTOR] Consulta recibida de {msg.sender}: '{pregunta}'")
                    print(f"           Consultas procesadas: {self.agent.consultas_recibidas}")

                    reply = Message(to=str(msg.sender))
                    reply.set_metadata("timestamp", datetime.now().strftime("%Y-%m-%dT%H:%M:%S"))

                    respuesta = self.agent.conocimiento.get(pregunta)
                    if respuesta:
                        reply.set_metadata("performative", "inform")
                        reply.body = respuesta
                        print(f"[RECEPTOR] Respondiendo: '{respuesta}'\n")
                    else:
                        reply.set_metadata("performative", "failure")
                        reply.body = f"Desconozco la respuesta para '{pregunta}'"
                        print("[RECEPTOR] No tengo esa informacion. Enviando failure.\n")

                    await self.send(reply)
                    await self.agent.enviar_al_logger(reply, self)
                else:
                    print("[RECEPTOR] Mensaje ignorado (no es query-if o es auditoria).")
            # Sin else: evitar spam de 'Esperando consultas...' por cada timeout.

    async def setup(self):
        print(f"[RECEPTOR] Agente {self.jid} iniciado")

        template_consultas = Template()
        template_consultas.set_metadata("performative", "query-if")

        comportamiento = self.ResponderConsultasBehaviour()
        self.add_behaviour(comportamiento, template_consultas)
