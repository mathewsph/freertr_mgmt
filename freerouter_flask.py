from flask import Flask, request, jsonify
import os
import subprocess

app = Flask(__name__)
router_iface_ip = "192.168.160.51"
router_port = "2323"

@app.route('/')
def hello_world():
    result = ["hello world", {"Configuration": "/router_config/", "Interfaces": "/router_interfaces/", "See freertr version" : "/version/"}]
    return result

@app.route('/router_config/', methods=["POST"])
def router_config():
    data_info = request.get_json()
    if data_info and 'p4_address' in data_info:
        p4_address = data_info['p4_address']
        p4_port = data_info['p4_port']
        #return jsonify({"mensagem": f"Realizando consulta de configuracoes para o switch {p4_ip}"}), 201
        config = subprocess.run(["./cmd/show_running-config.exp", p4_address, p4_port], capture_output=True, text=True)
        config = (config.stdout)
        return config
    else:
        return jsonify({"erro": "Dados inválidos. 'router_iface_ip' e obrigatório."}), 400

@app.route('/router_interfaces/', methods=["POST"])
def router_interfaces():
    data_info = request.get_json()
    if data_info and 'p4_address' in data_info:
        p4_address = data_info['p4_address']
        p4_port = data_info['p4_port']
        #return jsonify({"mensagem": f"Realizando consulta de configuracoes para o switch {p4_ip}"}), 201
        ifaces_list = subprocess.run(["./cmd/show_interfaces.exp", p4_address, p4_port], capture_output=True, text=True)
        ifaces_list = (ifaces_list.stdout)
        return ifaces_list
    else:
        return jsonify({"erro": "Dados inválidos. 'router_iface_ip' e obrigatório."}), 400

@app.route('/version/', methods=["POST"])
def router_version():
    data_info = request.get_json()
    if data_info and 'p4_address' in data_info:
        p4_address = data_info['p4_address']
        p4_port = data_info['p4_port']
        #return jsonify({"mensagem": f"Realizando consulta de configuracoes para o switch {p4_ip}"}), 201
        version = subprocess.run(["./cmd/show_version.exp", p4_address, p4_port], capture_output=True, text=True)
        version = (version.stdout)
        return version
    else:
        return jsonify({"erro": "Dados inválidos. 'router_iface_ip' e obrigatório."}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)