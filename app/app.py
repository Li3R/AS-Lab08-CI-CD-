"""Aplicación web Flask con contador de visitas en Redis."""

import time
import redis  # pylint: disable=import-error
from flask import Flask  # pylint: disable=import-error

app = Flask(__name__)
cache = redis.Redis(host="redis", port=6379)


def get_hit_count():
    """Incrementa y devuelve el contador de visitas en Redis."""
    retries = 5
    while True:
        try:
            return cache.incr("hits")
        except redis.exceptions.ConnectionError as exc:
            if retries == 0:
                raise exc
            retries -= 1
            time.sleep(0.5)


@app.route("/")
def hello():
    """Muestra el mensaje de bienvenida con el número de visitas."""
    count = get_hit_count()
    return f"Hola! Este sitio se ha visitado {count} veces.\n"
