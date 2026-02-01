# Panduan Pengguna - Personal Health Optimizer

## 📖 Daftar Isi

1. [Pengenalan](#pengenalan)
2. [Memulai](#memulai)
3. [Fitur Utama](#fitur-utama)
4. [Tips Penggunaan](#tips-penggunaan)
5. [FAQ](#faq)
6. [Keamanan Data](#keamanan-data)

---

## Pengenalan

**Personal Health Optimizer** adalah aplikasi web untuk manajemen kesehatan personal yang dirancang khusus untuk masyarakat Indonesia. Aplikasi ini membantu Anda:

✅ Memantau indikator kesehatan (BMI, BMR, dll.)  
✅ Melacak aktivitas dan pola hidup harian  
✅ Mendapatkan rekomendasi kesehatan yang actionable  
✅ Menyimpan riwayat medis dengan aman  
✅ Mengintegrasikan data dari perangkat wearable  
✅ Membuat keputusan kesehatan yang lebih baik  

### ⚠️ Penting untuk Diingat

> Aplikasi ini adalah **alat bantu kesehatan**, BUKAN pengganti konsultasi medis profesional. Selalu konsultasikan dengan dokter untuk diagnosis dan perawatan yang akurat.

---

## Memulai

### 1. Akses Aplikasi

Setelah aplikasi berjalan, buka browser dan akses:
```
http://localhost:8501
```

### 2. Pilih Bahasa

Di bagian atas halaman, pilih bahasa yang diinginkan:
- 🇮🇩 Indonesia
- 🇬🇧 English

### 3. Baca Informasi Penting

Halaman utama menampilkan:
- **Visi aplikasi** - Tujuan dan manfaat
- **Warning box** - Disclaimer medis yang penting

---

## Fitur Utama

### 🏠 Dashboard Kesehatan

Dashboard adalah pusat kontrol utama aplikasi Anda.

#### Input Data Pengguna

1. Klik expander "👤 Informasi Pengguna"
2. Isi data dasar:
   - **Nama**: Nama lengkap Anda
   - **Umur**: Dalam tahun
   - **Jenis Kelamin**: Pria atau Wanita
   - **Tinggi Badan**: Dalam cm (contoh: 170)
   - **Berat Badan**: Dalam kg (contoh: 70)
   - **Tingkat Aktivitas**: Pilih yang sesuai:
     - Sedentary: Jarang bergerak, pekerjaan kantoran
     - Light: Olahraga ringan 1-3x/minggu
     - Moderate: Olahraga 3-5x/minggu
     - Active: Olahraga 6-7x/minggu
     - Very Active: Atlet atau pekerjaan fisik berat

#### Input Data Wearable

Masukkan data real-time dari perangkat wearable atau manual:

- **❤️ Heart Rate**: Detak jantung (bpm)
  - Normal: 60-100 bpm saat istirahat
- **🫁 SpO2**: Saturasi oksigen (%)
  - Normal: 95-100%
- **😴 Tidur**: Durasi tidur (jam)
  - Ideal: 7-9 jam
- **👟 Langkah**: Jumlah langkah
  - Target: 10,000 langkah/hari

#### Hitung Kesehatan

1. Setelah mengisi semua data
2. Klik tombol **"🔬 Hitung Kesehatan"**
3. Lihat hasil di bawah:

**Hasil yang ditampilkan:**

**1. BMI (Body Mass Index)**
- Nilai BMI Anda
- Kategori: Kurus/Normal/Overweight/Obesitas
- Range dengan uncertainty (±5%)
- Perbandingan dengan rata-rata Indonesia

**2. BMR (Basal Metabolic Rate)**
- Kalori yang dibakar saat istirahat
- TDEE (Total Daily Energy Expenditure)
- Range dengan uncertainty

**3. Skor Kesehatan (0-100)**
- Skor keseluruhan berdasarkan semua parameter
- Indikator: Good (>70) atau Need Improvement (<70)

**4. Rekomendasi Aksi**
- Saran spesifik dan actionable
- Contoh:
  - "Tambah 2000 langkah untuk kurangi BMI 10%"
  - "Kurangi kalori 500 kcal/hari"
  - "Tingkatkan durasi tidur ke 7-9 jam"

---

### 🧮 Kalkulator Kesehatan

Tab ini berisi 5 kalkulator spesifik:

#### 1. BMI Calculator
- Input: Berat dan Tinggi
- Output: Nilai BMI dan kategori
- Digunakan untuk: Cek status berat badan

#### 2. BMR/TDEE Calculator
- Input: Berat, Tinggi, Umur, Gender, Aktivitas
- Output: BMR dan TDEE
- Digunakan untuk: Hitung kebutuhan kalori harian

#### 3. Body Fat % Calculator
- Metode: Navy Method
- Input: Gender, Tinggi, Lingkar Pinggang, Lingkar Leher, (Lingkar Pinggul untuk wanita)
- Output: Persentase lemak tubuh dan kategori
- Digunakan untuk: Komposisi tubuh lebih detail

#### 4. Target Heart Rate Zone
- Input: Umur, Resting Heart Rate
- Output: Zone untuk berbagai intensitas olahraga
  - Light (50-60%)
  - Moderate (60-70%)
  - Vigorous (70-85%)
- Digunakan untuk: Optimasi latihan kardio

#### 5. Hydration Calculator
- Input: Berat badan, Aktivitas fisik (jam/hari)
- Output: Kebutuhan air harian
- Formula: 35ml per kg + 350ml per jam aktivitas
- Digunakan untuk: Pastikan hidrasi cukup

**Cara Menggunakan:**
1. Pilih kalkulator yang diinginkan
2. Isi parameter yang diminta
3. Klik tombol "Hitung"
4. Lihat hasil dan penjelasan

---

### 📈 Visualisasi & Analitik

Tab ini menampilkan data Anda dalam bentuk grafik dan chart.

#### Tren Kesehatan

Menampilkan grafik time-series untuk:
- BMI over time
- Health Score over time
- Heart Rate trends
- Steps trends

**Cara membaca:**
- Garis naik: Peningkatan
- Garis turun: Penurunan
- Area terisi: Untuk emphasis visual

#### Distribusi Makronutrien

**Pie Chart** untuk visualisasi komposisi kalori:
- Karbohidrat (ideal: 45-65%)
- Protein (ideal: 10-35%)
- Lemak (ideal: 20-35%)

**Cara menggunakan:**
1. Sesuaikan slider untuk setiap makronutrien
2. Pastikan total = 100%
3. Lihat visualisasi pie chart

#### Komposisi Tubuh

**Bar Chart** untuk visualisasi:
- Persentase lemak tubuh
- Persentase otot

**Cara menggunakan:**
1. Input persentase lemak (dari kalkulator body fat)
2. Input persentase otot (estimasi atau dari body composition scale)
3. Lihat perbandingan visual

#### 🔮 Simulasi What-If

Fitur powerful untuk melihat proyeksi kesehatan!

**Cara menggunakan:**
1. Geser slider **Target Berat** - berat yang ingin dicapai
2. Geser slider **Aktivitas Fisik** - jam/hari
3. Geser slider **Proyeksi** - berapa bulan kedepan
4. Klik tombol **"Simulasi"**

**Hasil simulasi menampilkan:**
- Perubahan berat (kg)
- Perubahan BMI
- BMI target dan kategori
- Kalori deficit/surplus yang dibutuhkan per hari

**Contoh:**
```
Target: Turun 5kg dalam 3 bulan
Hasil: Butuh defisit ~580 kcal/hari

Cara mencapai:
- Kurangi makan 300 kcal
- Tambah olahraga bakar 280 kcal
```

---

### 📝 Pelacakan Harian

Catat aktivitas dan kondisi kesehatan setiap hari.

#### 🍽️ Pola Makan

**Input:**
- Kalori intake (kcal)
- Menu makanan (deskripsi)
- Asupan air (ml)

**Tips:**
- Gunakan app calorie counter untuk akurasi
- Catat semua: sarapan, makan siang, malam, snack
- Air target: minimal 2000ml/hari

#### 🏃 Aktivitas Fisik

**Input:**
- Jenis olahraga (Jogging, Gym, Yoga, dll.)
- Durasi (menit)
- Kalori terbakar (estimasi)

**Tips:**
- Gunakan fitness tracker untuk akurasi
- Hitung juga aktivitas non-gym (jalan kaki, naik tangga)

#### 😊 Gejala & Suasana Hati

**Input:**
- Mood slider (Sedih → Sangat Baik)
- Gejala/keluhan (text)
- Suhu tubuh (°C)

**Gunakan untuk:**
- Track pola mood vs aktivitas
- Deteksi gejala recurring
- Monitor demam atau kondisi abnormal

#### 💾 Simpan Data

Klik tombol **"💾 Simpan Data Harian"**

Data akan tersimpan dan dapat dilihat di **"📋 Log Terakhir"** di bawah form.

---

### ⌚ Integrasi Wearable

Saat ini dalam **Dummy Mode** - simulasi data dari perangkat.

#### Cara Sinkronisasi (Simulasi)

1. Pilih perangkat: Fitbit / Apple Watch / Mi Band
2. Klik tombol **"🔄 Sync"**
3. Data akan muncul di metrics

#### Data yang Disinkronkan

- Steps
- Active Minutes
- Heart Rate
- Calories Burned
- Sleep Duration
- SpO2

#### Tabel Data Wearable

Menampilkan ringkasan semua metrik dengan:
- Nilai saat ini
- Status (✅ Normal / ⚠️ Warning)
- Sumber device

**Note:** Dalam versi production nanti, ini akan terintegrasi dengan API real dari Fitbit, Apple Health, dll.

---

### 📅 Manajemen Janji Temu

Kelola jadwal medis Anda dengan efisien.

#### ➕ Tambah Janji Temu Dokter

**Form input:**
- Tanggal janji
- Waktu janji
- Nama dokter
- Spesialisasi
- Lokasi/Rumah Sakit
- Catatan

**Cara menggunakan:**
1. Isi semua field
2. Klik **"💾 Simpan Janji Temu"**
3. Janji akan masuk ke daftar

#### 📋 Daftar Janji

**Fitur:**
- View semua janji terjadwal
- Expand untuk lihat detail
- Warning jika janji hari ini
- Hapus janji yang tidak jadi

#### 💊 Pengingat Obat

**Form input:**
- Nama obat
- Dosis
- Frekuensi (berapa kali sehari)
- Waktu minum
- Durasi (hari)
- Instruksi khusus

**Notifikasi:**
- Aplikasi akan menampilkan alert jika sudah waktunya minum obat
- Berdasarkan waktu yang diset

**Tips:**
- Set alarm di HP juga sebagai backup
- Catat semua obat yang dikonsumsi
- Update jika ada perubahan dosis

---

### 🏥 Riwayat Medis (PHR)

Personal Health Record - Pusat data kesehatan pribadi Anda.

#### 📝 Riwayat Medis

**Catat:**
- Kondisi medis (Diabetes, Hipertensi, dll.)
- Tanggal diagnosis
- Dokter yang menangani
- Perawatan/terapi yang dijalani

**Gunakan untuk:**
- Referensi saat ke dokter baru
- Track perkembangan kondisi
- Dokumentasi lengkap

#### 💉 Catatan Imunisasi

**Catat:**
- Nama vaksin
- Tanggal vaksinasi
- Lokasi vaksinasi
- Jadwal dosis selanjutnya

**Penting untuk:**
- Track vaksinasi lengkap
- Reminder booster
- Dokumen untuk travel

#### 🩺 Hasil Lab

**Upload:**
- PDF hasil lab
- CSV data laboratorium
- JPG/PNG foto hasil

**Informasi:**
- Jenis tes
- Tanggal tes

**Manfaat:**
- Simpan semua hasil lab di satu tempat
- Mudah diakses kapan saja
- Bisa dibagikan ke dokter

#### 💊 Resep Obat

**Catat:**
- Nama obat
- Dokter yang meresepkan
- Tanggal resep
- Instruksi penggunaan

**Gunakan untuk:**
- Track semua resep
- Avoid duplikasi obat
- Referensi dosis

---

### 🔒 Keamanan Data

Tab penting untuk proteksi data pribadi Anda.

#### 🔐 Two-Factor Authentication (2FA)

**Cara aktifkan:**
1. Masukkan password
2. Masukkan kode 6 digit (dummy: 123456)
3. Klik **"🔐 Aktifkan 2FA"**

**Status:**
- 🔓 Tidak aktif (merah)
- ✅ Aktif (hijau)

**Manfaat:**
- Layer keamanan tambahan
- Proteksi data sensitif

#### 🔑 Enkripsi Catatan

**Cara menggunakan:**
1. Tulis catatan sensitif
2. Klik **"🔒 Enkripsi Catatan"**
3. Catatan akan di-encode (base64)
4. Tersimpan dalam format encrypted

**Dekripsi:**
1. Pilih catatan dari dropdown
2. Klik **"🔓 Dekripsi"**
3. Baca catatan asli

#### 📜 Compliance & Privacy

**Proteksi yang diterapkan:**
- **GDPR-like**: Hak akses, edit, hapus data
- **HIPAA-like**: Proteksi info kesehatan

**Hak Anda:**
- ✅ Akses data kapan saja
- ✅ Hapus data permanen
- ✅ Export data
- ✅ Kontrol berbagi

#### 🗑️ Manajemen Data

**Download Semua Data:**
- Format: JSON
- Berisi semua data Anda
- Untuk backup atau pindah device

**Hapus Semua Data:**
- Permanent deletion
- Tidak bisa di-undo
- Memerlukan konfirmasi

---

### 📤 Berbagi Data

Bagikan data kesehatan dengan aman.

#### 📄 Generate Laporan PDF

**Opsi:**
- ✅ Riwayat Medis (PHR)
- ✅ Data Vital
- ✅ Tren Grafik

**Password Protection:**
- Opsional
- Untuk keamanan ekstra

**Cara:**
1. Centang data yang ingin disertakan
2. (Opsional) Set password
3. Klik **"📄 Generate Laporan PDF"**
4. Download file

#### 📧 Kirim ke Email

**Gunakan untuk:**
- Kirim ke dokter sebelum konsultasi
- Share ke keluarga

**Info yang dibutuhkan:**
- Email penerima
- Nama penerima
- Pesan (opsional)

#### 🔗 Buat Link Aman

**Fitur:**
- Link berbagi sementara
- Set durasi berlaku (1-30 hari)
- Password protection opsional

**Cara:**
1. Set durasi link
2. (Opsional) Aktifkan password
3. Klik **"🔗 Generate Link"**
4. Copy link dan password
5. Bagikan ke penerima

#### 💾 Export Data

**Format tersedia:**

**Excel:**
- Multi-sheet
- Sheet Health History
- Sheet Daily Logs
- Mudah dibuka di Excel/Google Sheets

**CSV:**
- Format universal
- Untuk analisis lebih lanjut
- Import ke tools lain

---

## Tips Penggunaan

### 💡 Best Practices

#### 1. Konsistensi adalah Kunci
- Catat data setiap hari di waktu yang sama
- Update weight minimal 1x seminggu
- Check vital signs setiap pagi

#### 2. Akurasi Data
- Gunakan timbangan digital yang akurat
- Ukur tinggi badan tanpa sepatu
- Cek heart rate saat istirahat (pagi hari)

#### 3. Interpretasi Hasil
- Lihat tren, bukan nilai harian
- BMI adalah guideline, bukan absolut
- Konsultasi dokter untuk hasil abnormal

#### 4. Privacy & Security
- Jangan share password 2FA
- Encrypt catatan sensitif
- Regular backup data

#### 5. Optimasi Kesehatan
- Gunakan rekomendasi yang diberikan
- Coba What-If simulation untuk goal setting
- Track progress dengan visualisasi

### 🎯 Goal Setting

**Contoh Goal Realistis:**

**Penurunan Berat:**
- Target: 0.5-1 kg per minggu
- Metode: Defisit 500-750 kcal/hari
- Timeline: 3-6 bulan untuk 10kg

**Peningkatan Aktivitas:**
- Mulai: 5000 langkah/hari
- Target: 10000 langkah/hari
- Increment: +1000 setiap 2 minggu

**Perbaikan Tidur:**
- Mulai: 6 jam/malam
- Target: 7-8 jam/malam
- Metode: Sleep hygiene improvement

### 📊 Tracking Tips

**Yang Harus Ditrack:**
- ✅ Berat badan (weekly)
- ✅ Vital signs (daily)
- ✅ Kalori intake (daily)
- ✅ Aktivitas fisik (daily)
- ✅ Mood & gejala (daily)

**Yang Opsional:**
- Lingkar pinggang (monthly)
- Body fat % (monthly)
- Foto progress (monthly)

---

## FAQ

### Q1: Apakah data saya aman?
**A:** Ya, data Anda tersimpan lokal di browser session. Tidak ada data yang dikirim ke server eksternal tanpa izin Anda.

### Q2: Berapa lama data tersimpan?
**A:** Data tersimpan selama session browser aktif. Untuk penyimpanan permanen, gunakan fitur Export Data.

### Q3: Apakah bisa digunakan offline?
**A:** Setelah aplikasi loading pertama kali, sebagian besar fitur dapat digunakan offline. Namun sync wearable dan export PDF memerlukan koneksi.

### Q4: BMI saya tinggi, apakah saya obesitas?
**A:** BMI adalah indikator, tapi tidak sempurna. Orang dengan muscle mass tinggi bisa punya BMI tinggi tapi bukan obesitas. Konsultasi dokter untuk evaluasi lengkap.

### Q5: Rekomendasi aksi tidak muncul?
**A:** Pastikan semua data sudah diisi dengan lengkap (berat, tinggi, vital signs). Klik "Hitung Kesehatan" terlebih dahulu.

### Q6: Bagaimana cara reset semua data?
**A:** Pergi ke tab "Keamanan Data" → Scroll ke bawah → Klik "Hapus Semua Data" → Centang konfirmasi → Klik "Konfirmasi Hapus".

### Q7: Apakah perhitungan akurat?
**A:** Perhitungan menggunakan formula standar medis (WHO, NIH). Namun ada uncertainty ±5%. Untuk diagnosis akurat, konsultasi dokter.

### Q8: Bisa diakses dari HP?
**A:** Ya! Aplikasi responsive dan mobile-friendly. Akses dari browser HP dengan IP:port yang sama.

### Q9: Wearable saya tidak listed?
**A:** Saat ini masih dummy mode. Versi production akan support Fitbit, Apple Watch, Mi Band, dan lainnya via API.

### Q10: Error saat export PDF?
**A:** Saat ini export masih dalam bentuk text file. Versi production akan menggunakan library reportlab untuk PDF proper.

---

## Keamanan Data

### 🛡️ Apa yang Dilindungi

1. **Data Pribadi:**
   - Nama, umur, gender
   - Berat, tinggi, vital signs
   - Riwayat medis

2. **Data Kesehatan:**
   - BMI, BMR, health score
   - Tren kesehatan
   - Hasil lab

3. **Catatan Sensitif:**
   - Notes terenkripsi
   - Resep obat
   - Diagnosa

### 🔐 Cara Proteksi

1. **2FA (Two-Factor Auth):**
   - Layer keamanan tambahan
   - Prevent unauthorized access

2. **Enkripsi:**
   - Catatan sensitif di-encode
   - Base64 encoding (dummy)
   - Production: AES-256

3. **Local Storage:**
   - Data tidak keluar dari device
   - Kontrol penuh di tangan Anda

4. **Export Control:**
   - Password protection untuk PDF
   - Secure link dengan expiry
   - Anda yang tentukan siapa yang bisa akses

### ✅ Best Security Practices

1. **Jangan:**
   - ❌ Share password/kode 2FA
   - ❌ Screenshot data sensitif
   - ❌ Biarkan aplikasi terbuka di public device

2. **Lakukan:**
   - ✅ Aktifkan 2FA
   - ✅ Encrypt catatan penting
   - ✅ Regular backup
   - ✅ Logout setelah selesai
   - ✅ Gunakan password kuat untuk export

### 📝 Compliance

Aplikasi ini dirancang dengan prinsip:
- **GDPR-like**: Right to access, edit, delete
- **HIPAA-like**: Health information protection
- **Transparency**: Anda tahu apa yang tersimpan
- **Control**: Anda yang pegang kendali penuh

---

## 🆘 Butuh Bantuan?

### Kontak Support
**Email:** aryhharyanto@proton.me

**Sertakan:**
- Deskripsi masalah
- Screenshot (jika perlu)
- Browser & OS yang digunakan

### Resources
- **README.md**: Overview aplikasi
- **TECHNICAL.md**: Dokumentasi teknis
- **SETUP.md**: Panduan instalasi
- **USER_GUIDE.md**: Panduan ini

---

**Selamat Mengoptimalkan Kesehatan! 💪🏥**

*Dibuat dengan ❤️ untuk kesehatan masyarakat Indonesia*  
*© 2026 Ary HH - Personal Health Optimizer*
