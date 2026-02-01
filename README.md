# 🏥 Personal Health Optimizer

**Sistem Manajemen Kesehatan Personal Indonesia**

Web application untuk personal health management yang lengkap, akurat, dan aman. Dirancang khusus untuk membantu masyarakat Indonesia mengelola kesehatan secara proaktif dengan pendekatan preventive medicine.

## 🎯 Visi

Personal Health Optimizer bertujuan membangun SaaS personal health management untuk Indonesia, membantu pengguna optimasi kesehatan proaktif dengan:
- ✅ Preventive medicine approach
- ✅ Keamanan dan privasi data tinggi
- ✅ Berbasis data ilmiah (WHO, NIH, Kemenkes)
- ✅ Patient-driven support
- ✅ Akses mudah dan user-friendly

## ✨ Fitur Utama

### 📊 Dashboard Kesehatan
- Perhitungan BMI (Body Mass Index) dengan uncertainty estimation
- Perhitungan BMR/TDEE (Basal Metabolic Rate) dengan Harris-Benedict Formula
- Skor kesehatan keseluruhan (0-100)
- Rekomendasi aksi yang actionable
- Perbandingan dengan benchmark Indonesia

### 🧮 Kalkulator Kesehatan Lengkap
- **BMI Calculator** - Dengan kategori WHO
- **BMR/TDEE Calculator** - Disesuaikan tingkat aktivitas
- **Body Fat % Calculator** - Menggunakan Navy Method
- **Target Heart Rate Zone** - Untuk optimasi olahraga
- **Hydration Calculator** - Kebutuhan air harian

### 📈 Visualisasi & Analitik
- Tren kesehatan time-series (BMI, heart rate, sleep, steps)
- Pie chart distribusi makronutrien
- Bar chart komposisi tubuh
- What-If scenario simulation dengan proyeksi multi-bulan
- Threshold alerts untuk warning otomatis

### 📝 Pelacakan Harian
- Input pola makan (kalori, menu, air)
- Tracking aktivitas fisik
- Monitoring gejala dan mood
- Log suhu tubuh

### ⌚ Integrasi Wearable (Dummy Mode)
- Simulasi sinkronisasi Fitbit
- Simulasi sinkronisasi Apple Watch
- Simulasi sinkronisasi Mi Band
- Data real-time: heart rate, steps, sleep, SpO2

### 📅 Manajemen Janji Temu
- Jadwal dokter dengan reminder
- Pengingat minum obat otomatis
- Notifikasi berbasis waktu

### 🏥 Personal Health Record (PHR)
- Riwayat medis lengkap
- Catatan imunisasi
- Upload hasil lab (PDF/CSV/Image)
- Manajemen resep obat

### 🔒 Keamanan Data
- Two-Factor Authentication (2FA) dummy
- Enkripsi catatan sensitif (base64)
- GDPR-like & HIPAA-like compliance
- Full data control (download/delete)

### 📤 Berbagi Data Aman
- Export laporan ke PDF (dengan password protection)
- Export ke Excel dan CSV
- Kirim ke email (dummy)
- Generate secure link sementara

### 🔮 Optimasi & Decision Making
- PuLP optimization untuk rekomendasi aktivitas
- Simulasi What-If dengan slider interaktif
- Comparator vs benchmark nasional
- Multi-month projection

## 📋 Persyaratan Sistem

### Python Version
- Python 3.8 atau lebih baru

### Dependencies
```bash
streamlit>=1.28.0
pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
pulp>=2.7.0
openpyxl>=3.1.0
pillow>=10.0.0
```

## 🚀 Cara Menjalankan

### 1. Install Dependencies

```bash
pip install streamlit pandas numpy matplotlib pulp openpyxl pillow
```

Atau gunakan:

```bash
pip install -r requirements.txt
```

### 2. Jalankan Aplikasi

```bash
streamlit run app.py
```

### 3. Akses di Browser

Aplikasi akan terbuka otomatis di browser pada:
```
http://localhost:8501
```

## 📱 Penggunaan

### Input Data Dasar
1. Masukkan informasi pengguna (nama, umur, jenis kelamin, tinggi, berat)
2. Pilih tingkat aktivitas fisik
3. Input data wearable (heart rate, SpO2, tidur, langkah)

### Perhitungan Kesehatan
1. Klik tombol "🔬 Hitung Kesehatan"
2. Lihat hasil BMI, BMR, dan skor kesehatan
3. Baca rekomendasi aksi yang disarankan

### Pelacakan Harian
1. Buka tab "Pelacakan Harian"
2. Input data makanan dan aktivitas
3. Catat gejala dan mood
4. Simpan log harian

### Visualisasi Tren
1. Navigasi ke tab "Visualisasi & Analitik"
2. Lihat grafik tren kesehatan
3. Gunakan What-If scenario untuk simulasi

### Export Data
1. Buka tab "Berbagi Data"
2. Pilih format export (PDF, Excel, CSV)
3. Download laporan kesehatan

## 🔬 Formula & Standar

### BMI (Body Mass Index)
```
BMI = Berat (kg) / (Tinggi (m))²
```
**Kategori (WHO):**
- < 18.5: Underweight
- 18.5 - 24.9: Normal
- 25 - 29.9: Overweight
- ≥ 30: Obese

### BMR (Basal Metabolic Rate)
**Harris-Benedict Formula:**

**Pria:**
```
BMR = 88.362 + (13.397 × berat) + (4.799 × tinggi cm) - (5.677 × umur)
```

**Wanita:**
```
BMR = 447.593 + (9.247 × berat) + (3.098 × tinggi cm) - (4.330 × umur)
```

**TDEE (Total Daily Energy Expenditure):**
```
TDEE = BMR × Activity Multiplier
```
- Sedentary: 1.2
- Light: 1.375
- Moderate: 1.55
- Active: 1.725
- Very Active: 1.9

### Skor Kesehatan (0-100)
```
Score = 100 - (BMI_deviation × 20 + HR_deviation × 15 + SpO2_deviation × 10 + Sleep_deviation × 10) + Steps_bonus
```

### Uncertainty Estimation
Semua perhitungan memiliki confidence interval ±5% berdasarkan variasi data input.

## 🎨 Fitur UI/UX

- **Responsive Design** - Mobile-friendly
- **Modern Gradient Styling** - Aesthetic dan profesional
- **Multi-language Support** - Indonesia & English
- **Accessibility** - ARIA labels untuk screen readers
- **Dark/Light Elements** - Kontras optimal
- **Interactive Charts** - Matplotlib visualizations

## 🔐 Keamanan & Privasi

### Data Protection
- Data disimpan lokal di session state
- Enkripsi dummy untuk catatan sensitif
- 2FA authentication option
- Password protection untuk laporan

### Compliance
- **GDPR-like**: Hak akses, edit, dan hapus data
- **HIPAA-like**: Proteksi informasi kesehatan
- **Data Portability**: Export semua data kapan saja

### Best Practices
- Tidak menyimpan data permanen tanpa izin
- Tidak berbagi data dengan pihak ketiga
- Full transparency dalam pemrosesan data

## ⚠️ Disclaimer

**PENTING:**
> Estimasi yang diberikan adalah perhitungan kasar berdasarkan formula standar medis. **Bukan pengganti konsultasi medis profesional.** Selalu konsultasikan dengan dokter untuk diagnosis dan perawatan yang akurat.

Tool ini ditujukan untuk:
- ✅ Self-monitoring dan awareness
- ✅ Pelacakan tren kesehatan
- ✅ Edukasi kesehatan dasar
- ✅ Pendukung keputusan lifestyle

Tool ini **BUKAN** untuk:
- ❌ Diagnosis medis
- ❌ Pengganti konsultasi dokter
- ❌ Peresepan obat
- ❌ Emergency medical response

## 🛣️ Roadmap

### Fase 1 (Current) - Prototype
- [x] Basic calculators (BMI, BMR)
- [x] Dummy wearable integration
- [x] Data visualization
- [x] Export functionality

### Fase 2 - Integration
- [ ] Real API untuk wearable (Fitbit, Apple Health)
- [ ] Database backend (PostgreSQL/MongoDB)
- [ ] User authentication system
- [ ] Cloud deployment

### Fase 3 - Advanced Features
- [ ] AI-powered health recommendations
- [ ] Telemedicine integration
- [ ] Community features
- [ ] Gamification & rewards

### Fase 4 - Scale
- [ ] Mobile app (iOS/Android)
- [ ] Healthcare provider dashboard
- [ ] Insurance integration
- [ ] Kemenkes data integration

## 🔧 Struktur File

```
personal-health-optimizer/
├── app.py              # Main Streamlit application
├── README.md           # Documentation (this file)
├── requirements.txt    # Python dependencies
└── .gitignore         # Git ignore file (jika menggunakan version control)
```

## 🤝 Support & Contact

**Developer:** Ary HH  
**Email:** aryhharyanto@proton.me  
**Purpose:** Personal Health Management SaaS untuk Indonesia

### Feedback
Untuk feedback, bug report, atau pertanyaan, silakan hubungi email di atas.

## 📄 Lisensi & Hak Cipta

**© 2026 Ary HH - All Rights Reserved**

**Non-open-source prototype.** Tool ini dikembangkan untuk tujuan komersial dan tidak tersedia untuk kontribusi komunitas. Semua hak cipta dilindungi.

Dilarang:
- ❌ Redistribusi kode tanpa izin
- ❌ Modifikasi untuk tujuan komersial lain
- ❌ Klaim kepemilikan kode

Diizinkan untuk pengguna akhir:
- ✅ Penggunaan personal
- ✅ Testing dan evaluasi
- ✅ Feedback dan suggestion

## 🙏 Acknowledgments

Terima kasih kepada:
- **WHO** - Standar BMI dan health metrics
- **NIH** - Formula medis dan guidelines
- **Kemenkes Indonesia** - Data benchmark kesehatan Indonesia
- **Streamlit** - Framework web app yang powerful
- **Python Community** - Libraries yang mendukung development

---

**Dibuat dengan ❤️ untuk kesehatan masyarakat Indonesia**

*Last Updated: February 2026*
