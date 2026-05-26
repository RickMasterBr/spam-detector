from flask import Flask, request, jsonify, render_template
import joblib
import re
import os
import nltk

nltk.download('stopwords', quiet=True)
from nltk.corpus import stopwords

app = Flask(__name__)

BASE = os.path.dirname(__file__)
modelo = joblib.load(os.path.join(BASE, 'model', 'modelo_spam.pkl'))
vectorizer = joblib.load(os.path.join(BASE, 'model', 'vectorizer.pkl'))

stop_pt = set(stopwords.words('portuguese'))
stop_en = set(stopwords.words('english'))
stop_words = stop_pt | stop_en

def clean_text(texto):
    texto = texto.lower()
    texto = re.sub(r'[^a-z\s]', '', texto)
    palavras = texto.split()
    palavras = [p for p in palavras if p not in stop_words]
    return ' '.join(palavras)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/classify', methods=['POST'])
def classify():
    data = request.get_json()
    text = data.get('text', '').strip()
    if not text:
        return jsonify({'error': 'Texto vazio'}), 400

    cleaned = clean_text(text)
    vector = vectorizer.transform([cleaned])
    prediction = modelo.predict(vector)[0]
    label = 'SPAM' if prediction == 1 else 'LEGÍTIMO'
    return jsonify({'label': label, 'cleaned': cleaned})

if __name__ == '__main__':
    app.run(debug=True)
