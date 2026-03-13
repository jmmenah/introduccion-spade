from datetime import datetime

from spade.agent import Agent
from spade.behaviour import CyclicBehaviour
from spade.message import Message
from spade.template import Template


class AgenteReceptor(Agent):
    """Agente que actúa como sistema experto y controla el cierre coordinado."""

    def __init__(self, jid, password, logger_jid):
        super().__init__(jid, password)
        self.logger_jid = logger_jid

        # --- INICIO MEJORA 5: Base de conocimiento ---
        self.conocimiento = {
            "capital_españa": "Madrid",
            "lenguaje_spade": "Python",
            "protocolo_agentes": "FIPA-ACL",
            "creador_python": "Guido van Rossum",
            "nombre_universidad": "Universidad de Jaén"
        }
        # --- FIN MEJORA 5 ---

        self.consultas_recibidas = 0

    async def enviar_al_logger(self, original_msg, behaviour):
        """Genera una copia de auditoria para el agente logger."""
        log_msg = Message(to=self.logger_jid)
        log_msg.set_metadata("performative", "inform")
        log_msg.set_metadata("log_type", "audit")

        timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        performativa = original_msg.get_metadata("performative")
        log_msg.body = f"[{timestamp}] {self.jid} -> {original_msg.to} [{performativa}]: {original_msg.body}"

        await behaviour.send(log_msg)

    class ResponderConsultasBehaviour(CyclicBehaviour):
        async def run(self):
            # El Template garantiza que aqui SOLO llegan mensajes "query-if"
            msg = await self.receive(timeout=10)

            if msg:
                if msg.get_metadata("performative") == "query-if" and msg.get_metadata("log_type") != "audit":
                    self.agent.consultas_recibidas += 1
                    pregunta = msg.body

                    print(f"[RECEPTOR] Consulta recibida de {msg.sender}: '{pregunta}'")
                    print(f"           Consultas procesadas: {self.agent.consultas_recibidas}")

                    reply = Message(to=str(msg.sender))
                    reply.set_metadata("timestamp", datetime.now().strftime("%Y-%m-%dT%H:%M:%S"))

                    # --- INICIO MEJORA 5: Logica de busqueda y respuesta ---
                    # Buscar en la base de conocimiento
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
            else:
                print("[RECEPTOR] Esperando consultas...")

    async def setup(self):
        print(f"[RECEPTOR] Agente {self.jid} iniciado")

        # --- INICIO MEJORA 5: Uso de Templates ---
        template_consultas = Template()
        template_consultas.set_metadata("performative", "query-if")

        # Añadimos el behaviour vinculándolo a su template
        comportamiento = self.ResponderConsultasBehaviour()
        self.add_behaviour(comportamiento, template_consultas)
        # --- FIN MEJORA 5 ---