from flask import Flask
import os
import subprocess

app = Flask(__name__)
router_iface_ip = "10.255.255.254"

@app.route('/')
def hello_world():
    result = ["hello world", {"Configuration": "/router_config/", "Interfaces": "/router_interfaces/", "See freertr version" : "/version/"}]
    return result

@app.route('/router_config/')
def router_config():
    config = subprocess.run(["./cmd/show_running-config.exp", router_iface_ip], capture_output=True, text=True)
    config = (config.stdout)
    return config

@app.route('/router_interfaces/')
def router_interfaces():
    config = subprocess.run(["./cmd/show_interfaces.exp", router_iface_ip], capture_output=True, text=True)
    config = (config.stdout)
    return config

@app.route('/version/')
def router_version():
    version = subprocess.run(["./cmd/show_version.exp", router_iface_ip], capture_output=True, text=True)
    version = (version.stdout)
    return version

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)