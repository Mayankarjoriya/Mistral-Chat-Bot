from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Mistral AI Chat</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 20px; }
            textarea { width: 100%; height: 100px; }
            button { padding: 10px 20px; margin-top: 10px; }
            #response { margin-top: 20px; border: 1px solid #ccc; padding: 10px; }
        </style>
    </head>
    <body>
        <h1>Mistral AI Chat</h1>
        <textarea id="prompt" placeholder="Enter your prompt here"></textarea>
        <br>
        <button onclick="sendPrompt()">Send</button>
        <div id="response"></div>

        <script>
            async function sendPrompt() {
                const prompt = document.getElementById('prompt').value;
                const responseDiv = document.getElementById('response');
                responseDiv.innerHTML = 'Loading...';

                try {
                    const response = await fetch('/api/chat', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ prompt })
                    });
                    const data = await response.json();
                    responseDiv.innerHTML = data.response || 'Error: ' + data.error;
                } catch (error) {
                    responseDiv.innerHTML = 'Error: ' + error.message;
                }
            }
        </script>
    </body>
    </html>
    '''

API_KEY = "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"  # Replace with your actual OpenRouter API key

@app.route('/api/chat', methods=['POST'])
def chat():
    prompt = request.json.get('prompt')
    try:
        response = requests.post(
            'https://openrouter.ai/api/v1/chat/completions',
            headers={
                'Content-Type': 'application/json',
                'Accept': 'application/json',
                'Authorization': f'Bearer {API_KEY}'  # Replace with your API key
            },
            json={
                'model': "mistralai/mistral-7b-instruct",
                'messages': [{'role': 'user', 'content': prompt}]
            }
        )
        data = response.json()
        if response.ok:
            return jsonify({'response': data['choices'][0]['message']['content']})
        else:
            return jsonify({'error': data['error']['message']}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)