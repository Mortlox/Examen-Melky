from flask import Flask, render_template, request, jsonify, send_from_directory
import json
import os

app = Flask(__name__, static_folder='static', template_folder='templates')

# Página principal que sirve el HTML
@app.route('/')
def index():
    return render_template('Productos.html')

# API simple para recibir productos desde el frontend (opcional)
# Guarda productos en un archivo local products.json (append simple).
DATA_FILE = 'products.json'

@app.route('/api/products', methods=['POST'])
def create_product():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No JSON received'}), 400

    # lectura previa
    products = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            try:
                products = json.load(f)
            except json.JSONDecodeError:
                products = []

    products.append(data)
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(products, f, ensure_ascii=False, indent=2)

    return jsonify({'message': 'Producto guardado localmente', 'product': data}), 201

if __name__ == '__main__':
    app.run(debug=True, port=5000)
