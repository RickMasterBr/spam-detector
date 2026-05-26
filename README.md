# Detector de Spam IA

Classificador de emails spam/legítimo usando Naive Bayes + TF-IDF.

## Como rodar

### 1. Instale as dependências
```bash
pip install -r requirements.txt
```

### 2. Coloque os arquivos do modelo na pasta `model/`
Copie do seu Google Drive:
- `model/modelo_spam.pkl`
- `model/vectorizer.pkl`

### 3. Rode o servidor
```bash
python app.py
```

### 4. Acesse no navegador
```
http://localhost:5000
```

## Estrutura
```
spam-detector/
├── app.py               ← servidor Flask
├── requirements.txt     ← dependências
├── README.md
├── model/
│   ├── modelo_spam.pkl  ← modelo treinado (você coloca aqui)
│   └── vectorizer.pkl   ← vetorizador (você coloca aqui)
└── templates/
    └── index.html       ← interface
```
