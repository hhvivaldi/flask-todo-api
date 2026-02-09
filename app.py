from flask import Flask, jsonify, request

app = Flask(__name__)

# Banco de dados "fake" (em memória)
todos = []
next_id = 1

@app.route('/health', methods=['GET'])
def health_check():
    """Endpoint de health check"""
    return jsonify({'status': 'healthy'}), 200

@app.route('/todos', methods=['GET'])
def get_todos():
    """Retorna todas as tarefas"""
    return jsonify(todos), 200

@app.route('/todos', methods=['POST'])
def create_todo():
    """Cria uma nova tarefa"""
    global next_id
    
    data = request.get_json()
    
    # Validação simples
    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400
    
    new_todo = {
        'id': next_id,
        'title': data['title'],
        'completed': False
    }
    
    todos.append(new_todo)
    next_id += 1
    
    return jsonify(new_todo), 201

@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Atualiza uma tarefa (marcar como completa)"""
    todo = next((t for t in todos if t['id'] == todo_id), None)
    
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    
    data = request.get_json()
    
    if 'completed' in data:
        todo['completed'] = data['completed']
    
    return jsonify(todo), 200

@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """Deleta uma tarefa"""
    global todos
    
    todo = next((t for t in todos if t['id'] == todo_id), None)
    
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    
    todos = [t for t in todos if t['id'] != todo_id]
    
    return '', 204

if __name__ == '__main__':
    app.run(debug=True, port=5000)
