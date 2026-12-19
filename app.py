from flask import Flask, render_template, request
import joblib
import re

app = Flask(__name__)

#load file model dan tfidf vectorizer dari Google Colab 
model = joblib.load('data_spam_model.joblib')
vectorizer = joblib.load('data_tfidf_vectorizer.joblib')

#Fungsi pembersihan teks 
def clean_text(text):
    text = str(text).lower()
    text = text.replace(':)', ' emot_senyum ')
    text = re.sub(r'[^a-z0-9_\s]', '', text)
    return text.strip()

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    confidence = None
    input_text = ""

    if request.method == 'POST':
        input_text = request.form.get('message', '')
        if input_text.strip():
            cleaned = clean_text(input_text)
            ubah_teks = vectorizer.transform([cleaned])
            prediksi_num = model.predict(ubah_teks)[0]
            probabilitas = model.predict_proba(ubah_teks)[0]

            if prediksi_num == 1:
                prediction = "SPAM"
                confidence = round(probabilitas[1] * 100, 2)
            else:
                prediction = "HAM"
                confidence = round(probabilitas[0] * 100, 2)

    return render_template('index.html', prediction=prediction, confidence=confidence, input_text=input_text)

if __name__ == '__main__':
    app.run(debug=True)
