# 🤖 Simple AI Hiring Predictor (Decision Tree)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![Scikit-Learn](https://img.shields.io/badge/Library-Scikit--Learn-orange) ![Status](https://img.shields.io/badge/Status-Educational%20Project-green)

Aplikasi sederhana berbasis **Artificial Intelligence (AI)** untuk memprediksi potensi penerimaan karyawan baru menggunakan algoritma **Decision Tree**.

Proyek ini dibuat sebagai bagian dari tugas mata kuliah Kecerdasan Buatan (Artificial Intelligence) untuk mendemonstrasikan konsep *Simple Learning* dan *Prediction*.

---

## 📋 Daftar Isi
- [Latar Belakang](#-latar-belakang-masalah)
- [Struktur Data](#-struktur-data)
- [Cara Instalasi & Menjalankan](#-cara-instalasi--menjalankan)
- [Struktur Folder](#-struktur-folder)
- [Teknologi](#-teknologi-yang-digunakan)
- [Screenshot Hasil](#-screenshot-hasil)

---

## 💼 Latar Belakang Masalah
Proses seleksi administrasi karyawan secara manual seringkali memakan waktu lama dan rentan terhadap subjektivitas. Aplikasi ini bertujuan untuk:
1.  Membantu tim HRD melakukan penyaringan awal (*screening*).
2.  Memprediksi apakah seorang kandidat layak diterima atau tidak berdasarkan pola data historis.
3.  Mengimplementasikan logika *Machine Learning* sederhana pada kasus bisnis nyata.

---

## 📊 Struktur Data
Model dilatih menggunakan *dummy dataset* yang mensimulasikan data pelamar kerja dengan fitur sebagai berikut:

| Fitur (Input) | Deskripsi | Tipe Data |
| :--- | :--- | :--- |
| **Pengalaman Kerja** | Lama bekerja dalam tahun | Integer |
| **Nilai Tes** | Skor tes teknis/tulis (0-100) | Integer |
| **Wawancara** | Hasil interview (1: Baik, 0: Buruk) | Boolean/Biner |

**Target (Output):**
* `1` = **Diterima** ✅
* `0` = **Ditolak** ❌

---

## 🚀 Cara Instalasi & Menjalankan

Ikuti langkah-langkah berikut untuk menjalankan program di komputer lokal Anda:

### 1. Clone Repository
Download source code ini atau clone menggunakan Git:
```bash
git clone [https://github.com/USERNAME_KAMU/hiring-prediction-ai.git](https://github.com/USERNAME_KAMU/hiring-prediction-ai.git)
cd hiring-prediction-ai