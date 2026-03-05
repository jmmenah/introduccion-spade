from spade.agent import Agent
from spade.behaviour import CyclicBehaviour
from spade.message import Message


class AgenteReceptor(Agent):
    """Agente que recibe, procesa mensajes y controla el límite de recepciones."""

    def __init__(self, jid, password):
        super().__init__(jid, password)
        # --- INICIO MEJORA 3: Estado interno del agente ---
        self.mensajes_recibidos = 0
        self.UMBRAL_MENSAJES = 5  # Configurado a 5 para pruebas rápidas
        # --- FIN MEJORA 3 ---

    class RecibirMensajeBehaviour(CyclicBehaviour):
        async def run(self):
            msg = await self.receive(timeout=10)

            if msg:
                # Mejora 3: Incrementar contador del agente
                self.agent.mensajes_recibidos += 1

                print(f"[RECEPTOR] Recibido de {msg.sender}:")
                print(f"           Contenido: {msg.body}")
                print(f"           Timestamp: {msg.get_metadata('timestamp')}")
                print(f"           Progreso: {self.agent.mensajes_recibidos}/{self.agent.UMBRAL_MENSAJES}")

                # --- INICIO MEJORA 3: Lógica de parada ---
                if self.agent.mensajes_recibidos >= self.agent.UMBRAL_MENSAJES:
                    print("\n[RECEPTOR] Umbral máximo alcanzado. Iniciando parada coordinada...")

                    # Enviar mensaje de cancelación
                    reply = Message(to=str(msg.sender))
                    reply.set_metadata("performative", "cancel")
                    reply.body = "Límite de mensajes alcanzado. Deteniendo operaciones."
                    await self.send(reply)

                    # Detener el agente receptor
                    await self.agent.stop()
                # --- FIN MEJORA 3 ---
                else:
                    # Mejora 1: Enviar confirmación normal si no se ha llegado al límite
                    reply = Message(to=str(msg.sender))
                    reply.set_metadata("performative", "confirm")
                    reply.body = "Mensaje recibido y procesado correctamente."
                    await self.send(reply)
                    print(f"[RECEPTOR] Confirmación enviada a {msg.sender}\n")
            else:
                print("[RECEPTOR] Esperando mensajes...")

    async def setup(self):
        print(f"[RECEPTOR] Agente {self.jid} iniciado")
        self.web.start(hostname="localhost", port=10002)
        print("[RECEPTOR] Web: http://localhost:10002/spade")

        behaviour = self.RecibirMensajeBehaviour()
        self.add_behaviour(behaviour)