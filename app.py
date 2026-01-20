import warnings
warnings.filterwarnings('ignore')

import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# --- BAGIAN 1: DATASET (DUMMY DATA) ---
# Kita buat dataset manual untuk simulasi data HRD masa lalu
data = {
    'pengalaman_tahun': [1, 3, 5, 2, 0, 4, 7, 2, 6, 1],
    'nilai_tes':        [50, 70, 80, 60, 40, 85, 90, 55, 75, 95],
    'wawancara_baik':   [0, 1, 1, 0, 0, 1, 1, 0, 1, 0], # 1=Bagus, 0=Buruk
    'diterima':         [0, 1, 1, 0, 0, 1, 1, 0, 1, 0]  # TARGET: 1=Ya, 0=Tidak
}

# Membuat DataFrame
df = pd.DataFrame(data)

# --- BAGIAN 2: PEMISAHAN DATA ---
X = df[['pengalaman_tahun', 'nilai_tes', 'wawancara_baik']] # Fitur
y = df['diterima'] # Target

# Split data: 80% untuk latihan, 20% untuk tes
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# --- BAGIAN 3: MEMBUAT MODEL AI ---
# Menggunakan Decision Tree
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

# Cek Akurasi (Optional)
y_pred = model.predict(X_test)
akurasi = accuracy_score(y_test, y_pred)
print(f"Model berhasil dilatih! Akurasi pada data tes: {akurasi * 100}%")

# --- BAGIAN 4: APLIKASI INTERAKTIF ---
print("\n=== AI HIRING PREDICTOR SYSTEM ===")
print("Silakan masukkan data kandidat pelamar:")

try:
    input_pengalaman = int(input("1. Pengalaman Kerja (Tahun): "))
    input_nilai = int(input("2. Nilai Tes Tulis (0-100): "))
    input_wawancara = int(input("3. Hasil Wawancara (1: Bagus, 0: Buruk): "))

    # Prediksi
    hasil = model.predict([[input_pengalaman, input_nilai, input_wawancara]])

    print("\n--------------------------------")
    if hasil[0] == 1:
        print(">>> HASIL PREDIKSI: KANDIDAT DITERIMA! ✅")
    else:
        print(">>> HASIL PREDIKSI: KANDIDAT DITOLAK. ❌")
    print("--------------------------------\n")

except ValueError:
    print("Error: Harap masukkan angka saja.")