from flask import Flask, render_template, jsonify, request
from data import PROJETOS, CLIENTES, STATS, OPORTUNIDADES, EVENTOS, STOCK

app = Flask(__name__)

# ── PÁGINAS ──────────────────────────────────────────────────
@app.route("/")
def dashboard():
    return render_template("index.html", modulo="dashboard")

@app.route("/projetos")
def projetos():
    return render_template("index.html", modulo="projetos")

@app.route("/crm")
def crm():
    return render_template("index.html", modulo="crm")

@app.route("/eventos")
def eventos():
    return render_template("index.html", modulo="eventos")

@app.route("/stock")
def stock():
    return render_template("index.html", modulo="stock")

@app.route("/clientes")
def clientes():
    return render_template("index.html", modulo="clientes")

@app.route("/equipa")
def equipa():
    return render_template("index.html", modulo="equipa")

@app.route("/financeiro")
def financeiro():
    return render_template("index.html", modulo="financeiro")

# ── API DE DADOS ──────────────────────────────────────────────
@app.route("/api/stats")
def api_stats():
    return jsonify(STATS)

@app.route("/api/projetos")
def api_projetos():
    return jsonify(PROJETOS)

@app.route("/api/clientes")
def api_clientes():
    return jsonify(CLIENTES)

@app.route("/api/oportunidades")
def api_oportunidades():
    return jsonify(OPORTUNIDADES)

@app.route("/api/eventos")
def api_eventos():
    return jsonify(EVENTOS)

@app.route("/api/stock")
def api_stock():
    return jsonify(STOCK)

# ── CRUD PROJETOS ─────────────────────────────────────────────
@app.route("/api/projetos", methods=["POST"])
def criar_projeto():
    dados = request.get_json()
    novo = {
        "id": len(PROJETOS) + 1,
        "name": dados.get("name", ""),
        "type": dados.get("type", ""),
        "status": dados.get("status", "PROPOSTA"),
        "prog": dados.get("prog", 0),
        "cliente": dados.get("cliente", ""),
        "valor": dados.get("valor", ""),
    }
    PROJETOS.append(novo)
    return jsonify(novo), 201

@app.route("/api/projetos/<int:pid>", methods=["PUT"])
def atualizar_projeto(pid):
    dados = request.get_json()
    for p in PROJETOS:
        if p["id"] == pid:
            p.update(dados)
            return jsonify(p)
    return jsonify({"erro": "Não encontrado"}), 404

@app.route("/api/projetos/<int:pid>", methods=["DELETE"])
def eliminar_projeto(pid):
    global PROJETOS
    PROJETOS = [p for p in PROJETOS if p["id"] != pid]
    return jsonify({"ok": True})

# ── CRUD STOCK ────────────────────────────────────────────────
@app.route("/api/stock", methods=["POST"])
def criar_stock():
    dados = request.get_json()
    novo = {
        "id": len(STOCK) + 1,
        "nome": dados.get("nome", ""),
        "ref": dados.get("ref", ""),
        "categoria": dados.get("categoria", ""),
        "qtd": dados.get("qtd", 0),
        "qtdMin": dados.get("qtdMin", 0),
        "fornecedor": dados.get("fornecedor", ""),
        "estado": dados.get("estado", "OK"),
        "preco": dados.get("preco", 0),
    }
    STOCK.append(novo)
    return jsonify(novo), 201

@app.route("/api/stock/<int:sid>", methods=["PUT"])
def atualizar_stock(sid):
    dados = request.get_json()
    for s in STOCK:
        if s["id"] == sid:
            s.update(dados)
            return jsonify(s)
    return jsonify({"erro": "Não encontrado"}), 404

@app.route("/api/stock/<int:sid>", methods=["DELETE"])
def eliminar_stock(sid):
    global STOCK
    STOCK = [s for s in STOCK if s["id"] != sid]
    return jsonify({"ok": True})

# ── CRUD CLIENTES ─────────────────────────────────────────────
@app.route("/api/clientes", methods=["POST"])
def criar_cliente():
    dados = request.get_json()
    novo = {
        "id": len(CLIENTES) + 1,
        "empresa": dados.get("empresa", ""),
        "contacto": dados.get("contacto", ""),
        "email": dados.get("email", ""),
        "telefone": dados.get("telefone", ""),
        "setor": dados.get("setor", ""),
        "valor_total": dados.get("valor_total", "0€"),
    }
    CLIENTES.append(novo)
    return jsonify(novo), 201

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_ENV") != "production"
    app.run(debug=debug, host="0.0.0.0", port=port)
