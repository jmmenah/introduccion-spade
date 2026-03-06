from html import escape
from time import monotonic

from aiohttp import web
from spade.agent import Agent
from spade.behaviour import CyclicBehaviour, PeriodicBehaviour


class AgenteLogger(Agent):
    """Agente Monitor que audita el sistema y expone un Dashboard Web."""

    def __init__(self, jid, password, dashboard_cerrado_event):
        super().__init__(jid, password)
        self.dashboard_cerrado_event = dashboard_cerrado_event
        self.qa_completada = False
        self.sesiones_dashboard = {}
        self.timeout_sesion_segundos = 8

        # Estado interno para la web
        self.stats = {
            "total_mensajes": 0,
            "queries": 0,
            "informs": 0,
            "failures": 0,
            "estado_sistema": "Activo",
            "ultimo_mensaje": "Esperando trafico de red...",
            "historial_mensajes": [],
        }

    def _actualizar_sesion(self, sid):
        if sid:
            self.sesiones_dashboard[sid] = monotonic()

    def _desconectar_sesion(self, sid):
        if sid:
            self.sesiones_dashboard.pop(sid, None)

    def _evaluar_cierre_dashboard(self):
        if self.qa_completada and not self.sesiones_dashboard and not self.dashboard_cerrado_event.is_set():
            self.stats["estado_sistema"] = "Finalizado (Dashboard cerrado)"
            self.dashboard_cerrado_event.set()

    def marcar_qa_completada(self):
        self.qa_completada = True
        if self.sesiones_dashboard:
            self.stats["estado_sistema"] = "QA completada. Esperando cierre del dashboard..."
        else:
            self.stats["estado_sistema"] = "QA completada. Sin sesiones web activas."
        self._evaluar_cierre_dashboard()

    # --- CONTROLADORES WEB ---
    async def dashboard_controller(self, request):
        sid = request.query.get("sid")
        self._actualizar_sesion(sid)

        historial_html = "<br>".join(
            escape(linea) for linea in self.stats["historial_mensajes"]
        ) or "Sin mensajes todavia..."

        html_content = f"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <meta http-equiv="refresh" content="2">
            <title>Monitor del Sistema Multiagente</title>
            <style>
                body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f4f7f6; color: #333; margin: 40px; }}
                .container {{ max-width: 1000px; margin: auto; background: white; padding: 20px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }}
                h1 {{ color: #2c3e50; text-align: center; border-bottom: 2px solid #eee; padding-bottom: 10px; }}
                .grid {{ display: flex; justify-content: space-around; margin-top: 20px; }}
                .card {{ background: #ecf0f1; padding: 20px; border-radius: 8px; text-align: center; width: 23%; }}
                .card h3 {{ margin: 0 0 10px 0; color: #7f8c8d; font-size: 14px; text-transform: uppercase; }}
                .card p {{ font-size: 24px; font-weight: bold; margin: 0; color: #2980b9; }}
                .log-box {{ background: #2c3e50; color: #ecf0f1; padding: 15px; border-radius: 5px; font-family: monospace; margin-top: 20px; }}
                .status {{ text-align: center; font-size: 18px; margin-top: 20px; font-weight: bold; }}
                .history-box {{
                    background: #1f2a36;
                    color: #ecf0f1;
                    padding: 15px;
                    border-radius: 5px;
                    font-family: monospace;
                    margin-top: 20px;
                    max-height: 360px;
                    overflow-y: auto;
                    line-height: 1.5;
                }}
            </style>
            <script>
                (function () {{
                    var sid = sessionStorage.getItem("dashboard_sid");
                    if (!sid && window.crypto && window.crypto.randomUUID) {{
                        sid = window.crypto.randomUUID();
                    }}
                    if (!sid) {{
                        sid = Date.now().toString() + Math.random().toString(16).slice(2);
                    }}
                    sessionStorage.setItem("dashboard_sid", sid);

                    function ping(endpoint) {{
                        fetch(endpoint + "?sid=" + encodeURIComponent(sid), {{ method: "POST", keepalive: true }}).catch(function () {{}});
                    }}

                    ping("/dashboard/connect");
                    setInterval(function () {{ ping("/dashboard/heartbeat"); }}, 2000);
                    window.addEventListener("beforeunload", function () {{
                        navigator.sendBeacon("/dashboard/disconnect?sid=" + encodeURIComponent(sid));
                    }});
                }})();
            </script>
        </head>
        <body>
            <div class="container">
                <h1>Panel de Control XMPP</h1>

                <div class="status">
                    Estado del Sistema: {escape(self.stats['estado_sistema'])}
                </div>

                <div class="grid">
                    <div class="card">
                        <h3>Total Trafico</h3>
                        <p>{self.stats['total_mensajes']}</p>
                    </div>
                    <div class="card">
                        <h3>Consultas (query)</h3>
                        <p>{self.stats['queries']}</p>
                    </div>
                    <div class="card">
                        <h3>Respuestas (inform)</h3>
                        <p>{self.stats['informs']}</p>
                    </div>
                    <div class="card">
                        <h3>Fallos (failure)</h3>
                        <p>{self.stats['failures']}</p>
                    </div>
                </div>

                <div style="margin-top: 30px;">
                    <h3>Ultimo Mensaje Interceptado:</h3>
                    <div class="log-box">
                        {escape(self.stats['ultimo_mensaje'])}
                    </div>
                </div>

                <div style="margin-top: 20px;">
                    <h3>Historial Completo de Mensajes:</h3>
                    <div class="history-box">
                        {historial_html}
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
        return web.Response(text=html_content, content_type="text/html")

    async def dashboard_connect_controller(self, request):
        sid = request.query.get("sid")
        self._actualizar_sesion(sid)
        return web.Response(text="ok")

    async def dashboard_heartbeat_controller(self, request):
        sid = request.query.get("sid")
        self._actualizar_sesion(sid)
        return web.Response(text="ok")

    async def dashboard_disconnect_controller(self, request):
        sid = request.query.get("sid")
        self._desconectar_sesion(sid)
        self._evaluar_cierre_dashboard()
        return web.Response(text="ok")

    # --- BEHAVIOURS ---
    class MonitorizarSistemaBehaviour(CyclicBehaviour):
        async def run(self):
            msg = await self.receive(timeout=10)

            if msg:
                linea_log = msg.body
                with open("log.txt", "a", encoding="utf-8") as f:
                    f.write(linea_log + "\n")

                self.agent.stats["total_mensajes"] += 1
                self.agent.stats["ultimo_mensaje"] = linea_log
                self.agent.stats["historial_mensajes"].append(linea_log)

                if "[query-if]" in linea_log:
                    self.agent.stats["queries"] += 1
                elif "[inform]" in linea_log:
                    self.agent.stats["informs"] += 1
                elif "[failure]" in linea_log:
                    self.agent.stats["failures"] += 1
                elif "[cancel]" in linea_log:
                    self.agent.stats["estado_sistema"] = "Detenido (Parada coordinada)"

    class VigilarSesionesDashboardBehaviour(PeriodicBehaviour):
        async def run(self):
            ahora = monotonic()
            expiradas = [
                sid
                for sid, ultimo_ping in self.agent.sesiones_dashboard.items()
                if (ahora - ultimo_ping) > self.agent.timeout_sesion_segundos
            ]
            for sid in expiradas:
                self.agent.sesiones_dashboard.pop(sid, None)

            self.agent._evaluar_cierre_dashboard()

    async def setup(self):
        print(f"[LOGGER] Agente {self.jid} iniciado")

        self.web.start(hostname="localhost", port=10003)
        self.web.app.router.add_get("/dashboard", self.dashboard_controller)
        self.web.app.router.add_post("/dashboard/connect", self.dashboard_connect_controller)
        self.web.app.router.add_post("/dashboard/heartbeat", self.dashboard_heartbeat_controller)
        self.web.app.router.add_post("/dashboard/disconnect", self.dashboard_disconnect_controller)
        print("[LOGGER] Dashboard Web disponible en: http://localhost:10003/dashboard")

        self.add_behaviour(self.MonitorizarSistemaBehaviour())
        self.add_behaviour(self.VigilarSesionesDashboardBehaviour(period=2))
