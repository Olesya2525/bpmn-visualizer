from flask import Flask, send_file, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)

current_bpmn_content = None

@app.route('/')
def index():
    return send_file('../frontend/index.html')

@app.route('/api/bpmn')
def get_bpmn():
    global current_bpmn_content
    
    if current_bpmn_content is None:
        return jsonify({'error': 'Загрузите BPMN-файл'}), 404
    
    return current_bpmn_content, 200, {'Content-Type': 'application/xml'}

@app.route('/api/bpmn/upload', methods=['POST'])
def upload_bpmn():
    global current_bpmn_content
    
    if 'file' not in request.files:
        return jsonify({'error': 'Файл не найден'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'Файл не выбран'}), 400
    
    allowed_extensions = ('.bpmn', '.xml')
    if not file.filename.lower().endswith(allowed_extensions):
        return jsonify({'error': 'Нужен файл с расширением .bpmn или .xml'}), 400
    
    try:
        content = file.read().decode('utf-8')
    except UnicodeDecodeError:
        return jsonify({'error': 'Файл должен быть в кодировке UTF-8'}), 400
    
    if '<definitions' not in content and '<process' not in content:
        return jsonify({'error': 'Файл не похож на BPMN-диаграмму'}), 400
    
    current_bpmn_content = content
    
    return jsonify({
        'message': 'Файл успешно загружен',
        'filename': file.filename,
        'size': len(content)
    }), 200

@app.route('/api/bpmn/clear', methods=['POST'])
def clear_bpmn():
    global current_bpmn_content
    current_bpmn_content = None
    return jsonify({'message': 'Файл удалён, можно загрузить новый'}), 200


app.run(debug=True, host='0.0.0.0', port=5000)