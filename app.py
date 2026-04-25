from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

clients = []

@app.route("/")
def index():
    return render_template("index.html")

@socketio.on("join")
def join():
    clients.append(request.sid)
    if len(clients) == 1:
        emit("role", "sender")
    else:
        emit("role", "receiver")

@socketio.on("signal")
def signal(data):
    emit("signal", data, broadcast=True, include_self=False)

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000)
