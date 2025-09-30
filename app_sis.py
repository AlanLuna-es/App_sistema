from flask import Flask, render_template, request
import os
import platform
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():

    ip_address = request.remote_addr

    # fecha y hora actual y la formateamos
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # nombre de usuario
    try:
        user = os.environ.get('USER') or os.getlogin()
    except (OSError, AttributeError):
        user = "No disponible"

    # información detallada del sistema operativo
    system_info = platform.platform()

    return render_template(
        'index.html',
        ip=ip_address,
        time=current_time,
        user=user,
        system=system_info
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
