import os
from flask import Flask, jsonify

app = Flask(__name__)

DOCUMENTOS_SIMULADOS = [
    {
        "id": 1,
        "codigo": "DOC-ADM-001",
        "titulo": "Procedimiento de Gestión Documental",
        "categoria": "Normativa Interna",
        "version": "v2.1",
        "estado": "Vigente"
    },
    {
        "id": 2,
        "codigo": "DOC-ADM-002",
        "titulo": "Matriz de Control de Correspondencia",
        "categoria": "Operaciones",
        "version": "v1.4",
        "estado": "Vigente"
    },
    {
        "id": 3,
        "codigo": "DOC-ADM-003",
        "titulo": "Guía de Archivo y Respaldo Local",
        "categoria": "Calidad y Archivo",
        "version": "v3.0",
        "estado": "Revisión"
    }
]


@app.get("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "api",
        "environment": os.getenv("APP_ENV", "local")
    }), 200


@app.get("/api/documentos")
def listar_documentos():
    return jsonify({
        "total": len(DOCUMENTOS_SIMULADOS),
        "documentos": DOCUMENTOS_SIMULADOS
    }), 200


if __name__ == "__main__":
    port = int(os.getenv("API_INTERNAL_PORT", "5000"))
    app.run(host="0.0.0.0", port=port)