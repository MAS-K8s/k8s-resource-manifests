from flask import Flask
from prometheus_client import Counter, Histogram, generate_latest, REGISTRY
import time
import random

app = Flask(__name__)

# Define standard Prometheus metrics (no "flask_" prefix)
REQUESTS = Counter('http_requests_total', 'Total HTTP requests', ['method', 'status'])
LATENCY = Histogram('http_request_duration_seconds', 'HTTP request duration in seconds', ['method', 'status'])

@app.route('/')
def hello():
    start = time.time()
    # Simulate a tiny bit of work to make latency realistic
    time.sleep(random.uniform(0.001, 0.02))
    status = 200
    REQUESTS.labels(method='GET', status=status).inc()
    LATENCY.labels(method='GET', status=status).observe(time.time() - start)
    return "OK"

@app.route('/health')
def health():
    return "healthy", 200

@app.route('/metrics')
def metrics():
    return generate_latest(REGISTRY), 200, {'Content-Type': 'text/plain'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)