import qrcode
from flask import Flask, request, jsonify, render_template
import io
import base64

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_qr():
    data = request.get_json()
    url = data.get('url', '').strip()

    if not url:
        return jsonify({'error': 'URL is required'}), 400

    qr = qrcode.QRCode()
    qr.add_data(url)
    img = qr.make_image(fill_color="black", back_color="white")

    buffered = io.BytesIO()
    img.save(buffered, format="PNG")

    img_str = base64.b64encode(buffered.getvalue()).decode('utf-8')
    return jsonify({'qr_code': img_str})

if __name__ == '__main__':
    app.run(debug=True)


import os 
port = int(os.environ.get('PORT', 5000))
app.run(host='0.0.0.0', port=port)