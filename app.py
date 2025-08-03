from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from claude_proxy import ClaudeProxy
import uuid
import os

app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET_KEY', 'dev-secret-key-change-in-production')
CORS(app)

conversations = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/create_chat', methods=['POST'])
def create_chat():
    try:
        proxy = ClaudeProxy()
        chat_data = proxy.create_chat()
        
        session_id = str(uuid.uuid4())
        conversation_id = chat_data.get('uuid', chat_data.get('id'))
        
        conversations[session_id] = {
            'conversation_id': conversation_id,
            'messages': []
        }
        
        session['session_id'] = session_id
        
        return jsonify({
            'status': 'success',
            'session_id': session_id,
            'conversation_id': conversation_id
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/send_message', methods=['POST'])
def send_message():
    try:
        data = request.json
        message = data.get('message')
        session_id = data.get('session_id', session.get('session_id'))
        
        if not session_id or session_id not in conversations:
            return jsonify({'status': 'error', 'message': 'Invalid session'}), 400
        
        conversation_data = conversations[session_id]
        conversation_id = conversation_data['conversation_id']
        
        proxy = ClaudeProxy()
        response = proxy.send_message(conversation_id, message)
        
        conversation_data['messages'].append({
            'role': 'user',
            'content': message
        })
        conversation_data['messages'].append({
            'role': 'assistant',
            'content': response['response']
        })
        
        return jsonify({
            'status': 'success',
            'response': response['response'],
            'conversation_id': conversation_id
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/get_history', methods=['GET'])
def get_history():
    try:
        session_id = request.args.get('session_id', session.get('session_id'))
        
        if not session_id or session_id not in conversations:
            return jsonify({'status': 'error', 'message': 'Invalid session'}), 400
        
        return jsonify({
            'status': 'success',
            'messages': conversations[session_id]['messages']
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/clear_chat', methods=['POST'])
def clear_chat():
    try:
        session_id = request.json.get('session_id', session.get('session_id'))
        
        if session_id and session_id in conversations:
            conversation_id = conversations[session_id]['conversation_id']
            proxy = ClaudeProxy()
            proxy.delete_chat(conversation_id)
            del conversations[session_id]
        
        return jsonify({'status': 'success'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)