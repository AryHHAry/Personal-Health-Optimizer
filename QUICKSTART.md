# 🚀 Quick Start Guide

## Personal Health Optimizer - Mulai dalam 5 Menit!

### ⚡ Instalasi Cepat

```bash
# 1. Install dependencies
pip install streamlit pandas numpy matplotlib pulp openpyxl pillow

# 2. Jalankan aplikasi
streamlit run app.py

# 3. Buka browser
# http://localhost:8501
```

### 📝 First Time Setup

1. **Pilih Bahasa**: Indonesia atau English
2. **Baca Vision & Warning**: Pahami tujuan dan batasan aplikasi
3. **Isi Data Dasar**:
   - Nama
   - Umur, Gender
   - Tinggi, Berat
   - Tingkat Aktivitas

4. **Input Vital Signs**:
   - Heart Rate (default: 70 bpm)
   - SpO2 (default: 98%)
   - Sleep (default: 7 jam)
   - Steps (default: 5000)

5. **Klik "Hitung Kesehatan"**
6. **Lihat Hasil & Rekomendasi**

### 🎯 Quick Features Tour

#### Tab 1: Dashboard 🏠
- Lihat BMI, BMR, Health Score
- Dapat rekomendasi aksi
- Input data wearable

#### Tab 2: Kalkulator 🧮
- BMI Calculator
- BMR/TDEE Calculator
- Body Fat % Calculator
- Target Heart Rate
- Hydration Calculator

#### Tab 3: Visualisasi 📈
- Tren kesehatan (grafik)
- Distribusi makronutrien
- Komposisi tubuh
- What-If simulation

#### Tab 4: Pelacakan Harian 📝
- Input pola makan
- Catat aktivitas fisik
- Log gejala & mood

#### Tab 5: Wearable ⌚
- Sync data (dummy mode)
- Lihat metrics dari devices

#### Tab 6: Janji Temu 📅
- Schedule dokter
- Pengingat obat
- Notifikasi

#### Tab 7: Riwayat Medis 🏥
- PHR (Personal Health Record)
- Imunisasi
- Hasil lab
- Resep

#### Tab 8: Keamanan 🔒
- 2FA authentication
- Enkripsi catatan
- Manajemen data

#### Tab 9: Berbagi Data 📤
- Export PDF/CSV/Excel
- Email laporan
- Generate secure link

### 🎨 Tips Penggunaan

**Untuk Hasil Terbaik:**
1. ✅ Input data secara konsisten (setiap hari)
2. ✅ Gunakan timbangan akurat untuk berat
3. ✅ Check vital signs di pagi hari
4. ✅ Track tren, bukan nilai harian
5. ✅ Backup data secara regular

**Rekomendasi Tracking:**
- Daily: Vital signs, kalori, aktivitas
- Weekly: Berat badan
- Monthly: BMI, body fat %

### 📊 Sample Use Cases

**Case 1: Penurunan Berat**
```
1. Input current stats
2. Lihat BMI & recommendations
3. Set target di What-If simulation
4. Follow rekomendasi defisit kalori
5. Track progress di visualisasi
6. Adjust plan setiap minggu
```

**Case 2: Fitness Tracking**
```
1. Input baseline data
2. Connect wearable data
3. Log workout di daily tracking
4. Monitor heart rate trends
5. Optimize dengan target HR zones
6. Review progress monthly
```

**Case 3: Health Monitoring**
```
1. Input medical history
2. Set medication reminders
3. Track vital signs daily
4. Upload lab results
5. Generate reports untuk dokter
6. Schedule appointments
```

### 🔧 Troubleshooting

**Aplikasi tidak jalan?**
```bash
# Check Python version
python --version  # Harus 3.8+

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Clear cache
streamlit cache clear
```

**Port sudah digunakan?**
```bash
# Gunakan port lain
streamlit run app.py --server.port 8502
```

**Charts tidak muncul?**
```bash
# Install ulang matplotlib
pip install matplotlib --upgrade
```

### 📱 Mobile Access

1. Pastikan PC & HP di WiFi yang sama
2. Cari IP PC (cmd: ipconfig / terminal: ifconfig)
3. Di HP, buka: http://192.168.x.x:8501
4. Bookmark untuk akses cepat

### 🎓 Learning Path

**Week 1: Basics**
- Setup aplikasi ✅
- Input data personal ✅
- Pahami BMI & BMR ✅
- Lihat rekomendasi ✅

**Week 2: Tracking**
- Daily logging rutin ✅
- Monitor tren ✅
- Adjust goals ✅

**Week 3: Advanced**
- What-If scenarios ✅
- Medical history ✅
- Wearable integration ✅

**Week 4: Optimization**
- Regular backups ✅
- Share reports ✅
- Review & adjust ✅

### 💡 Pro Tips

1. **Consistency > Perfection**
   - Lebih baik log sederhana setiap hari daripada detail tapi jarang

2. **Use Trends**
   - Jangan fokus pada fluktuasi harian
   - Lihat tren mingguan/bulanan

3. **Set Realistic Goals**
   - Penurunan berat: 0.5-1 kg/minggu
   - Peningkatan steps: +1000/2 minggu

4. **Regular Reviews**
   - Weekly: Check progress
   - Monthly: Adjust goals
   - Quarterly: Major review

5. **Backup Regularly**
   - Export data setiap minggu
   - Simpan di cloud/external drive

### 🆘 Quick Help

**Formula Reference:**
```
BMI = Berat(kg) / Tinggi(m)²
BMR (Pria) = 88.362 + (13.397×berat) + (4.799×tinggi_cm) - (5.677×umur)
BMR (Wanita) = 447.593 + (9.247×berat) + (3.098×tinggi_cm) - (4.330×umur)
TDEE = BMR × Activity Multiplier
```

**Normal Ranges:**
- BMI: 18.5 - 24.9
- Heart Rate: 60 - 100 bpm
- SpO2: 95 - 100%
- Sleep: 7 - 9 hours
- Steps: 10,000/day target

**Activity Multipliers:**
- Sedentary: 1.2
- Light: 1.375
- Moderate: 1.55
- Active: 1.725
- Very Active: 1.9

### 📚 Documentation

- **README.md**: Overview lengkap
- **SETUP.md**: Instalasi detail
- **USER_GUIDE.md**: Panduan lengkap
- **TECHNICAL.md**: Developer docs
- **TEST_DATA.md**: Sample data & testing

### 📧 Support

**Email:** aryhharyanto@proton.me

**Include:**
- OS & Python version
- Error message
- Screenshot

### ✅ Quick Checklist

Setup:
- [ ] Python 3.8+ installed
- [ ] Dependencies installed
- [ ] App runs successfully
- [ ] Browser opens app

First Use:
- [ ] Language selected
- [ ] User info filled
- [ ] Health calculated
- [ ] Results viewed
- [ ] Recommendations read

Daily Routine:
- [ ] Open app
- [ ] Update vital signs
- [ ] Log food & exercise
- [ ] Check trends
- [ ] Follow recommendations

Weekly:
- [ ] Check weight
- [ ] Review progress
- [ ] Adjust goals
- [ ] Backup data

---

**Selamat Menggunakan Personal Health Optimizer! 💪🏥**

*For detailed information, see README.md and USER_GUIDE.md*

*© 2026 Ary HH - Personal Health Optimizer for Indonesia*
