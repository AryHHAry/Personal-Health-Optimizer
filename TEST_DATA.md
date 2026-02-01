# Sample Data & Test Cases

## Test Scenarios untuk Personal Health Optimizer

### 1. Normal Health Profile

**Input Data:**
```
Nama: Budi Santoso
Umur: 30 tahun
Gender: Pria
Tinggi: 170 cm
Berat: 70 kg
Activity Level: Moderate
Heart Rate: 75 bpm
SpO2: 98%
Sleep: 7.5 hours
Steps: 8000
```

**Expected Results:**
```
BMI: 24.22 (Normal)
BMR: ~1,680 kcal/day
TDEE: ~2,604 kcal/day
Health Score: 85-90/100
Recommendations: Pertahankan gaya hidup sehat
```

---

### 2. Overweight Profile

**Input Data:**
```
Nama: Siti Nurhaliza
Umur: 35 tahun
Gender: Wanita
Tinggi: 160 cm
Berat: 75 kg
Activity Level: Sedentary
Heart Rate: 80 bpm
SpO2: 97%
Sleep: 6 hours
Steps: 3000
```

**Expected Results:**
```
BMI: 29.30 (Overweight)
BMR: ~1,445 kcal/day
TDEE: ~1,734 kcal/day
Health Score: 60-70/100
Recommendations:
- Tambah aktivitas 2000 langkah untuk kurangi BMI
- Kurangi kalori 500 kcal/hari
- Tingkatkan durasi tidur ke 7-9 jam
```

---

### 3. Underweight Profile

**Input Data:**
```
Nama: Andi Wijaya
Umur: 22 tahun
Gender: Pria
Tinggi: 175 cm
Berat: 55 kg
Activity Level: Light
Heart Rate: 65 bpm
SpO2: 99%
Sleep: 8 hours
Steps: 6000
```

**Expected Results:**
```
BMI: 17.96 (Underweight)
BMR: ~1,495 kcal/day
TDEE: ~2,056 kcal/day
Health Score: 65-75/100
Recommendations:
- Tingkatkan asupan kalori 300-500 kcal/hari
- Latihan kekuatan untuk menambah massa otot
```

---

### 4. Athlete Profile

**Input Data:**
```
Nama: Rani Atletik
Umur: 25 tahun
Gender: Wanita
Tinggi: 168 cm
Berat: 60 kg
Activity Level: Very Active
Heart Rate: 55 bpm
SpO2: 99%
Sleep: 8.5 hours
Steps: 15000
```

**Expected Results:**
```
BMI: 21.26 (Normal)
BMR: ~1,390 kcal/day
TDEE: ~2,641 kcal/day
Health Score: 90-95/100
Recommendations: Skor kesehatan excellent! Pertahankan!
```

---

### 5. Health Warning Profile

**Input Data:**
```
Nama: Pak Bambang
Umur: 50 tahun
Gender: Pria
Tinggi: 165 cm
Berat: 85 kg
Activity Level: Sedentary
Heart Rate: 95 bpm
SpO2: 94%
Sleep: 5.5 hours
Steps: 2000
```

**Expected Results:**
```
BMI: 31.22 (Obesitas)
BMR: ~1,695 kcal/day
TDEE: ~2,034 kcal/day
Health Score: 40-55/100
Recommendations:
- Skor kesehatan rendah - konsultasi medis segera
- Heart rate tinggi - evaluasi kardiovaskular
- Tambah aktivitas minimal 3000 langkah
- Tingkatkan tidur signifikan
- Defisit kalori untuk penurunan berat
```

---

## Sample Daily Logs

### Day 1
```json
{
  "date": "2026-02-01",
  "calories_intake": 2000,
  "meals": "Sarapan: Nasi goreng\nMakan siang: Ayam bakar + nasi\nMakan malam: Salad + ikan",
  "water_intake": 2500,
  "exercise_type": "Jogging",
  "exercise_duration": 30,
  "calories_burned": 250,
  "mood": "😊 Baik",
  "symptoms": "Tidak ada",
  "body_temp": 36.5
}
```

### Day 2
```json
{
  "date": "2026-02-02",
  "calories_intake": 1800,
  "meals": "Sarapan: Oatmeal + buah\nMakan siang: Gado-gado\nMakan malam: Sup sayur",
  "water_intake": 3000,
  "exercise_type": "Yoga",
  "exercise_duration": 45,
  "calories_burned": 150,
  "mood": "😄 Sangat Baik",
  "symptoms": "Tidak ada",
  "body_temp": 36.4
}
```

### Day 3 - Feeling Sick
```json
{
  "date": "2026-02-03",
  "calories_intake": 1500,
  "meals": "Sarapan: Bubur\nMakan siang: Soto ayam\nMakan malam: Nasi + sayur",
  "water_intake": 2000,
  "exercise_type": "Istirahat",
  "exercise_duration": 0,
  "calories_burned": 0,
  "mood": "😐 Netral",
  "symptoms": "Sakit kepala ringan, sedikit lelah",
  "body_temp": 37.2
}
```

---

## Sample Medical History

### Riwayat Medis
```json
[
  {
    "condition": "Hipertensi",
    "date": "2023-05-15",
    "doctor": "Dr. Ahmad Hidayat, Sp.JP",
    "treatment": "Amlodipine 5mg 1x1, Diet rendah garam, Olahraga teratur"
  },
  {
    "condition": "Diabetes Mellitus Type 2",
    "date": "2024-01-20",
    "doctor": "Dr. Siti Rahayu, Sp.PD",
    "treatment": "Metformin 500mg 2x1, Diet diabetes, Monitor gula darah"
  }
]
```

### Imunisasi
```json
[
  {
    "vaccine": "COVID-19 Booster (Moderna)",
    "date": "2025-06-10",
    "location": "RS Siloam Bandung",
    "next_dose": "2026-06-10"
  },
  {
    "vaccine": "Influenza 2025",
    "date": "2025-09-01",
    "location": "Puskesmas Cicendo",
    "next_dose": "2026-09-01"
  }
]
```

### Resep Obat
```json
[
  {
    "medication": "Amlodipine 5mg",
    "doctor": "Dr. Ahmad Hidayat",
    "date": "2026-01-15",
    "instructions": "1 tablet 1x sehari, pagi hari setelah makan"
  },
  {
    "medication": "Metformin 500mg",
    "doctor": "Dr. Siti Rahayu",
    "date": "2026-01-15",
    "instructions": "1 tablet 2x sehari, setelah makan pagi dan malam"
  }
]
```

---

## Sample Appointments

### Janji Temu Dokter
```json
[
  {
    "date": "2026-02-15",
    "time": "10:00",
    "doctor": "Dr. Ahmad Hidayat, Sp.JP",
    "specialty": "Jantung",
    "location": "RS Siloam Bandung, Lt. 3 Poliklinik Jantung",
    "notes": "Kontrol rutin hipertensi, bawa hasil lab terakhir"
  },
  {
    "date": "2026-03-01",
    "time": "14:30",
    "doctor": "Dr. Siti Rahayu, Sp.PD",
    "specialty": "Penyakit Dalam",
    "location": "RS Hasan Sadikin, Gedung Rawat Jalan",
    "notes": "Kontrol diabetes, check HbA1c"
  }
]
```

### Pengingat Obat
```json
[
  {
    "name": "Amlodipine 5mg",
    "dosage": "1 tablet",
    "frequency": "1x sehari",
    "time": "08:00",
    "duration": 30,
    "notes": "Setelah sarapan, dengan air putih",
    "start_date": "2026-02-01"
  },
  {
    "name": "Metformin 500mg",
    "dosage": "1 tablet",
    "frequency": "2x sehari",
    "time": "08:00",
    "duration": 30,
    "notes": "Setelah makan pagi dan malam",
    "start_date": "2026-02-01"
  }
]
```

---

## Test Cases untuk Kalkulator

### BMI Calculator Tests

**Test Case 1: Normal BMI**
```
Input: Weight=70kg, Height=170cm
Expected: BMI=24.22, Category="Normal"
```

**Test Case 2: Underweight**
```
Input: Weight=50kg, Height=170cm
Expected: BMI=17.30, Category="Kurus"
```

**Test Case 3: Overweight**
```
Input: Weight=80kg, Height=170cm
Expected: BMI=27.68, Category="Overweight"
```

**Test Case 4: Obese**
```
Input: Weight=95kg, Height=170cm
Expected: BMI=32.87, Category="Obesitas"
```

### BMR Calculator Tests

**Test Case 1: Male Moderate Activity**
```
Input: Weight=70kg, Height=170cm, Age=30, Gender=Pria, Activity=Moderate
Expected: BMR~1680, TDEE~2604
```

**Test Case 2: Female Light Activity**
```
Input: Weight=60kg, Height=160cm, Age=25, Gender=Wanita, Activity=Light
Expected: BMR~1390, TDEE~1911
```

**Test Case 3: Athlete**
```
Input: Weight=75kg, Height=180cm, Age=22, Gender=Pria, Activity=Very Active
Expected: BMR~1830, TDEE~3477
```

### Body Fat Calculator Tests

**Test Case 1: Male Average**
```
Input: Height=175cm, Waist=85cm, Neck=38cm, Gender=Pria
Expected: Body Fat~20%
```

**Test Case 2: Female Average**
```
Input: Height=165cm, Waist=75cm, Hip=95cm, Neck=32cm, Gender=Wanita
Expected: Body Fat~25%
```

### Target Heart Rate Tests

**Test Case 1: Young Adult**
```
Input: Age=25, Resting HR=65
Expected: Max HR=195, Light Zone=130-142, Moderate=142-153, Vigorous=153-178
```

**Test Case 2: Middle Age**
```
Input: Age=50, Resting HR=70
Expected: Max HR=170, Light Zone=120-130, Moderate=130-140, Vigorous=140-155
```

---

## What-If Simulation Examples

### Scenario 1: Weight Loss Goal
```
Current Weight: 80kg
Target Weight: 70kg
Timeline: 6 months
Activity: 1.5 hours/day

Expected Output:
- Delta: -10kg
- Required deficit: ~580 kcal/day
- New BMI: 24.22 (from 27.68)
- Recommendation: Achievable dengan diet + exercise
```

### Scenario 2: Weight Gain Goal
```
Current Weight: 55kg
Target Weight: 65kg
Timeline: 4 months
Activity: 2 hours/day (strength training)

Expected Output:
- Delta: +10kg
- Required surplus: ~645 kcal/day
- New BMI: 21.26 (from 17.96)
- Recommendation: Focus protein + resistance training
```

### Scenario 3: Maintenance
```
Current Weight: 70kg
Target Weight: 70kg
Timeline: 3 months
Activity: 1 hour/day

Expected Output:
- Delta: 0kg
- Calorie balance: maintain TDEE
- BMI: stable 24.22
- Recommendation: Continue current lifestyle
```

---

## Edge Cases & Error Handling

### Invalid Inputs

**Test Case 1: Zero/Negative Values**
```
Input: Weight=0, Height=170
Expected: Validation error or safe default
```

**Test Case 2: Unrealistic Values**
```
Input: Weight=500kg, Height=300cm
Expected: Warning about unrealistic values
```

**Test Case 3: Missing Required Fields**
```
Input: Weight=70, Height=(empty)
Expected: Cannot calculate, prompt for missing data
```

### Boundary Values

**Test Case 1: Minimum Age**
```
Input: Age=0
Expected: Handle gracefully or set minimum (e.g., 1)
```

**Test Case 2: Maximum Age**
```
Input: Age=120
Expected: Calculate but with disclaimer
```

**Test Case 3: BMI Boundaries**
```
Input: BMI=18.49 → Underweight
Input: BMI=18.50 → Normal
Input: BMI=24.99 → Normal
Input: BMI=25.00 → Overweight
```

---

## Performance Test Data

### Large Dataset Test
```python
# Generate 1000 days of health history
health_history = []
for i in range(1000):
    entry = {
        'date': f'2023-{(i%12)+1:02d}-{(i%28)+1:02d}',
        'bmi': 22 + (i % 10) * 0.1,
        'bmr': 1600 + (i % 100),
        'health_score': 70 + (i % 30),
        'heart_rate': 65 + (i % 20),
        'spo2': 96 + (i % 4),
        'sleep_hours': 6 + (i % 4),
        'steps': 5000 + (i % 10000)
    }
    health_history.append(entry)
```

Expected: Charts should render smoothly even with 1000+ data points

---

## Integration Test Scenarios

### End-to-End User Journey

**Scenario: New User Complete Setup**

1. Open app
2. Select language (Indonesia)
3. Read vision & warning
4. Go to Dashboard
5. Fill user info (Budi, 30, Pria, 170cm, 70kg)
6. Fill wearable data (HR:75, SpO2:98, Sleep:7.5, Steps:8000)
7. Click "Hitung Kesehatan"
8. Verify results displayed
9. Check recommendations
10. Go to Daily Tracking
11. Input daily data
12. Save daily log
13. Go to Visualizations
14. View trends
15. Try What-If simulation
16. Go to Security
17. Enable 2FA
18. Go to Share Data
19. Generate PDF report
20. Download CSV export

Expected: All steps complete successfully without errors

---

## Sample Export Files

### CSV Export Example
```csv
date,bmi,bmr,health_score,heart_rate,spo2,sleep_hours,steps
2026-02-01,24.22,1680,85,75,98,7.5,8000
2026-02-02,24.18,1680,87,72,99,8.0,9500
2026-02-03,24.15,1680,82,78,97,7.0,6500
```

### JSON Export Example
```json
{
  "user_data": {
    "name": "Budi Santoso",
    "age": 30,
    "gender": "Pria",
    "height": 170,
    "weight": 70,
    "activity_level": "Moderate"
  },
  "health_history": [
    {
      "date": "2026-02-01",
      "bmi": 24.22,
      "bmr": 1680,
      "health_score": 85,
      "heart_rate": 75,
      "spo2": 98,
      "sleep_hours": 7.5,
      "steps": 8000
    }
  ],
  "daily_logs": [...],
  "appointments": [...],
  "medications": [...]
}
```

---

## Benchmark Comparisons

### Indonesia Health Benchmarks (RISKESDAS Data)

**Average BMI Indonesia:**
- Overall: 22.0 - 23.0
- Urban: 23.5
- Rural: 21.5

**Activity Levels:**
- Sedentary: 33.5%
- Light: 28.2%
- Moderate: 26.1%
- Active: 12.2%

**Common Conditions:**
- Hypertension: ~34% adults
- Diabetes: ~10% adults
- Overweight/Obese: ~35% adults

**Sleep Duration:**
- Average: 7.1 hours
- <6 hours: 22%
- 7-9 hours: 60%
- >9 hours: 18%

Use these benchmarks for comparison features in the app.

---

**Testing Checklist:**

- [ ] All calculators produce correct results
- [ ] Data validation working
- [ ] Charts render properly
- [ ] Export functions work
- [ ] 2FA authentication functional
- [ ] Daily logging saves correctly
- [ ] Appointments system working
- [ ] Medical history stores data
- [ ] What-If simulation accurate
- [ ] Mobile responsiveness verified
- [ ] Language switching works
- [ ] All recommendations generate
- [ ] Error handling graceful
- [ ] Performance acceptable with large datasets

---

*Test data prepared for Personal Health Optimizer*  
*© 2026 Ary HH*
