from flask import Flask, render_template, request
import pandas as pd
import joblib
import os

app = Flask(__name__)

# Load Model AI yang sudah kamu bikin
base_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(base_dir, 'model_cuaca.pkl')
model = joblib.load(model_path)

@app.route('/', methods=['GET', 'POST'])
def home():
    hasil_prediksi = None
    warna_alert = ""
    
    if request.method == 'POST':
        try:
            # Ambil data yang diketik user di HTML
            suhu = float(request.form['suhu'])
            lembab = float(request.form['kelembapan'])
            angin = float(request.form['angin'])
            awan = float(request.form['awan'])
            tekanan = float(request.form['tekanan'])
            
            # Masukkan ke format tabel (DataFrame)
            input_data = pd.DataFrame([[suhu, lembab, angin, awan, tekanan]], 
                                     columns=['Temperature', 'Humidity', 'Wind_Speed', 'Cloud_Cover', 'Pressure'])
            
            # AI Menebak (0 atau 1)
            prediksi = model.predict(input_data)[0]
            
            # Logika Hybrid (Opsi B) untuk menentukan status
            if prediksi == 1:
                hasil_prediksi = "🌧️ HUJAN - Siapkan Payung!"
                warna_alert = "danger" # Merah
            else:
                if awan > 50:
                    hasil_prediksi = "☁️ BERAWAN - Langit Mendung"
                    warna_alert = "warning" # Kuning
                else:
                    hasil_prediksi = "☀️ CERAH - Cuaca Bagus"
                    warna_alert = "success" # Hijau
                    
        except ValueError:
            hasil_prediksi = "Error: Masukkan angka yang benar!"

    return render_template('index.html', hasil=hasil_prediksi, warna=warna_alert)

if __name__ == '__main__':
    app.run(debug=True)