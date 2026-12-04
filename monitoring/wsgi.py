# Envoltorio de monitorización: NO modifica app.py (la versión corregida).
# Agrega métricas Prometheus (/metrics) y un contador de intentos de XSS.
from flask import request
from prometheus_client import Counter
from prometheus_flask_exporter import PrometheusMetrics

from app import app

metrics = PrometheusMetrics(app)
metrics.info("app_info", "Aplicación Flask EVA3 (XSS corregido)", version="1.0")

xss_attempts = Counter(
    "xss_attempts", "Peticiones con patrones típicos de XSS en el parámetro input"
)

PATRONES = ("<script", "onerror=", "onload=", "javascript:", "<img", "<svg", "<iframe")


@app.before_request
def detectar_xss():
    valor = request.args.get("input", "").lower()
    if any(p in valor for p in PATRONES):
        xss_attempts.inc()
