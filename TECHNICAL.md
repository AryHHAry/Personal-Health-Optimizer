# Technical Documentation - Personal Health Optimizer

## Arsitektur Sistem

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   User Interface Layer                   │
│              (Streamlit Web Application)                 │
├─────────────────────────────────────────────────────────┤
│                  Business Logic Layer                    │
│  - Health Calculators (BMI, BMR, Body Fat, etc.)        │
│  - Data Tracking & Logging                              │
│  - Visualization Engine (Matplotlib)                     │
│  - Optimization Engine (PuLP)                           │
│  - Security Module (2FA, Encryption)                    │
├─────────────────────────────────────────────────────────┤
│                    Data Layer                           │
│  - Session State Management (Streamlit)                 │
│  - Local Data Storage (JSON, Pickle)                    │
│  - Export Handlers (PDF, CSV, Excel)                    │
└─────────────────────────────────────────────────────────┘
```

## Core Modules

### 1. Health Calculators (`calculate_*` functions)

#### BMI Calculator
```python
def calculate_bmi(weight, height):
    """
    Menghitung Body Mass Index dengan uncertainty estimation
    
    Parameters:
    -----------
    weight : float
        Berat badan dalam kilogram
    height : float
        Tinggi badan dalam centimeter
    
    Returns:
    --------
    dict : {
        'value': float,          # Nilai BMI
        'category': str,         # Kategori (Kurus/Normal/Overweight/Obesitas)
        'color': str,           # Warna indikator
        'uncertainty': float,   # ±5% uncertainty
        'range': tuple         # (min, max) range
    }
    
    Formula:
    --------
    BMI = weight (kg) / (height (m))²
    
    Categories (WHO Standard):
    - < 18.5: Underweight
    - 18.5 - 24.9: Normal
    - 25 - 29.9: Overweight
    - ≥ 30: Obese
    """
```

#### BMR Calculator
```python
def calculate_bmr(weight, height, age, gender, activity_level):
    """
    Menghitung Basal Metabolic Rate menggunakan Harris-Benedict Formula
    
    Parameters:
    -----------
    weight : float
        Berat badan dalam kilogram
    height : float
        Tinggi badan dalam centimeter
    age : int
        Umur dalam tahun
    gender : str
        'Pria' atau 'Wanita'
    activity_level : str
        'Sedentary', 'Light', 'Moderate', 'Active', 'Very Active'
    
    Returns:
    --------
    dict : {
        'bmr': float,          # Basal Metabolic Rate (kcal/day)
        'tdee': float,         # Total Daily Energy Expenditure (kcal/day)
        'uncertainty': float,  # ±5% uncertainty
        'range': tuple        # (min, max) range
    }
    
    Formula (Harris-Benedict):
    --------------------------
    Men: BMR = 88.362 + (13.397 × weight) + (4.799 × height) - (5.677 × age)
    Women: BMR = 447.593 + (9.247 × weight) + (3.098 × height) - (4.330 × age)
    
    TDEE = BMR × Activity Multiplier:
    - Sedentary: 1.2
    - Light: 1.375
    - Moderate: 1.55
    - Active: 1.725
    - Very Active: 1.9
    """
```

#### Health Score Calculator
```python
def calculate_health_score(bmi_data, heart_rate, spo2, sleep_hours, steps):
    """
    Menghitung skor kesehatan keseluruhan (0-100)
    
    Parameters:
    -----------
    bmi_data : dict
        Output dari calculate_bmi()
    heart_rate : int
        Detak jantung (bpm)
    spo2 : int
        Saturasi oksigen (%)
    sleep_hours : float
        Durasi tidur (jam)
    steps : int
        Jumlah langkah
    
    Returns:
    --------
    float : Skor kesehatan (0-100)
    
    Algorithm:
    ----------
    1. Start dengan score = 100
    2. Kurangi berdasarkan deviasi dari normal:
       - BMI deviation × 20
       - Heart rate deviation × 15
       - SpO2 deviation × 10
       - Sleep deviation × 10
    3. Tambah bonus untuk aktivitas:
       - Steps ≥ 10000: +5
       - Steps ≥ 5000: +2
    4. Clamp ke range 0-100
    
    Normal Ranges:
    --------------
    - BMI: 18.5 - 24.9
    - Heart Rate: 60 - 100 bpm
    - SpO2: 95 - 100%
    - Sleep: 7 - 9 hours
    """
```

### 2. Visualization Module

#### Trend Chart
```python
def create_trend_chart(data_history, metric_name):
    """
    Membuat line chart untuk visualisasi tren data
    
    Parameters:
    -----------
    data_history : list[dict]
        List of historical data entries
    metric_name : str
        Nama metrik yang akan divisualisasikan
    
    Returns:
    --------
    matplotlib.figure.Figure : Objek figure matplotlib
    
    Features:
    ---------
    - Line plot dengan markers
    - Filled area untuk emphasis
    - Grid untuk readability
    - Responsive sizing
    """
```

#### Pie Chart
```python
def create_pie_chart(carbs, protein, fat):
    """
    Membuat pie chart untuk distribusi makronutrien
    
    Parameters:
    -----------
    carbs : float
        Persentase karbohidrat
    protein : float
        Persentase protein
    fat : float
        Persentase lemak
    
    Returns:
    --------
    matplotlib.figure.Figure : Objek figure matplotlib
    
    Styling:
    --------
    - Gradient colors
    - Exploded slice untuk emphasis
    - Shadow effect
    - Percentage labels
    """
```

### 3. Optimization Module

#### Health Plan Optimizer
```python
def optimize_health_plan(current_calories, current_sleep, target_bmi_reduction):
    """
    Optimasi rencana kesehatan menggunakan Linear Programming (PuLP)
    
    Parameters:
    -----------
    current_calories : float
        Asupan kalori saat ini (kcal/day)
    current_sleep : float
        Durasi tidur saat ini (hours)
    target_bmi_reduction : float
        Target pengurangan BMI
    
    Returns:
    --------
    dict : {
        'calorie_reduction': float,   # Recommended calorie reduction
        'sleep_increase': float,      # Recommended sleep increase
        'steps_increase': float,      # Recommended steps increase
        'status': str                 # Optimization status
    }
    
    Objective Function:
    -------------------
    Maximize: health_score_improvement
    = calorie_reduction × 0.05 + sleep_increase × 10 + steps_increase × 0.002
    
    Constraints:
    ------------
    1. current_calories - calorie_reduction ≥ 1200  (minimum safe)
    2. current_sleep + sleep_increase ≤ 10  (maximum reasonable)
    3. calorie_reduction ≥ target_bmi_reduction × 100  (BMI target)
    """
```

### 4. Security Module

#### Two-Factor Authentication
```python
def verify_2fa(password, code):
    """
    Verifikasi 2FA (Dummy Implementation)
    
    Parameters:
    -----------
    password : str
        User password
    code : str
        6-digit authentication code
    
    Returns:
    --------
    bool : True jika verifikasi sukses
    
    Implementation:
    ---------------
    - Password di-hash dengan SHA256
    - Dummy code: "123456"
    - Future: Integrate with TOTP/SMS OTP
    """
```

#### Data Encryption
```python
# Dummy encryption using base64
encrypted = base64.b64encode(note_text.encode()).decode()

# Decryption
decrypted = base64.b64decode(encrypted).decode()

# Future: Implement AES-256 encryption
```

### 5. Export Module

#### PDF Export
```python
def export_to_pdf(user_data, health_results):
    """
    Export laporan kesehatan ke format text (placeholder untuk PDF)
    
    Parameters:
    -----------
    user_data : dict
        Data pengguna
    health_results : dict
        Hasil perhitungan kesehatan
    
    Returns:
    --------
    bytes : PDF content (currently text)
    
    Future Implementation:
    ----------------------
    - Use reportlab atau fpdf
    - Include charts dan visualizations
    - Professional formatting
    - Password protection
    """
```

## Data Flow

### 1. User Input Flow
```
User Input (Form) 
    ↓
Session State Update
    ↓
Validation
    ↓
Calculation/Processing
    ↓
Results Storage
    ↓
UI Update (Metrics, Charts)
```

### 2. Data Storage Flow
```
Session State (Temporary)
    ↓
User Action (Export)
    ↓
Format Conversion (JSON/CSV/Excel/PDF)
    ↓
Download to User Device
```

### 3. Visualization Flow
```
Historical Data (Session State)
    ↓
Data Processing (Pandas)
    ↓
Chart Generation (Matplotlib)
    ↓
Render in Streamlit (st.pyplot)
```

## Session State Management

### Key Variables
```python
st.session_state = {
    'language': 'id' | 'en',
    'user_data': {
        'name': str,
        'age': int,
        'gender': str,
        'height': float,
        'weight': float,
        'activity_level': str
    },
    'health_history': [
        {
            'date': str,
            'bmi': float,
            'bmr': float,
            'health_score': float,
            'heart_rate': int,
            'spo2': int,
            'sleep_hours': float,
            'steps': int
        }
    ],
    'daily_logs': [...],
    'appointments': [...],
    'medications': [...],
    'medical_history': [...],
    'immunizations': [...],
    'lab_results': [...],
    'prescriptions': [...],
    'encrypted_notes': [...],
    'authenticated': bool,
    'password': str | None
}
```

## API Design (Future Implementation)

### Proposed REST API Endpoints

#### Authentication
```
POST /api/auth/register
POST /api/auth/login
POST /api/auth/2fa/enable
POST /api/auth/2fa/verify
POST /api/auth/logout
```

#### User Data
```
GET    /api/user/profile
PUT    /api/user/profile
DELETE /api/user/profile
```

#### Health Data
```
POST   /api/health/calculate/bmi
POST   /api/health/calculate/bmr
GET    /api/health/history
POST   /api/health/log
```

#### Wearable Integration
```
POST   /api/wearable/sync
GET    /api/wearable/devices
POST   /api/wearable/connect
```

#### Export
```
GET    /api/export/pdf
GET    /api/export/csv
GET    /api/export/excel
```

### Example API Request
```bash
curl -X POST https://api.healthoptimizer.app/api/health/calculate/bmi \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token>" \
  -d '{
    "weight": 70,
    "height": 170
  }'
```

### Example API Response
```json
{
  "status": "success",
  "data": {
    "bmi": {
      "value": 24.22,
      "category": "Normal",
      "uncertainty": 1.21,
      "range": [23.01, 25.43]
    }
  },
  "timestamp": "2026-02-01T10:30:00Z"
}
```

## Performance Optimization

### Current Optimizations
1. **Session State**: Fast in-memory storage
2. **Lazy Loading**: Charts only rendered when tab active
3. **Caching**: Streamlit @st.cache_data for expensive operations

### Future Optimizations
1. **Database Indexing**: For fast queries
2. **CDN**: For static assets
3. **Load Balancing**: For multiple users
4. **Compression**: For data transfer
5. **WebSocket**: For real-time updates

## Security Considerations

### Current Implementation
- ✅ Session-based data isolation
- ✅ Client-side processing
- ✅ No persistent storage without consent
- ✅ Base64 encoding for sensitive notes
- ✅ Dummy 2FA implementation

### Production Requirements
- 🔒 HTTPS/TLS encryption
- 🔒 Database encryption at rest
- 🔒 AES-256 for sensitive data
- 🔒 TOTP/SMS OTP for 2FA
- 🔒 Rate limiting
- 🔒 Input sanitization
- 🔒 CSRF protection
- 🔒 XSS prevention
- 🔒 SQL injection prevention
- 🔒 Regular security audits

## Testing Strategy

### Unit Tests (Future)
```python
def test_calculate_bmi():
    result = calculate_bmi(70, 170)
    assert result['value'] == pytest.approx(24.22, 0.01)
    assert result['category'] == 'Normal'

def test_calculate_bmr_male():
    result = calculate_bmr(70, 170, 25, 'Pria', 'Moderate')
    assert result['bmr'] > 1500
    assert result['tdee'] == result['bmr'] * 1.55

def test_health_score():
    bmi_data = {'value': 22}
    score = calculate_health_score(bmi_data, 70, 98, 7.5, 8000)
    assert 0 <= score <= 100
    assert score > 80  # Should be good health
```

### Integration Tests (Future)
- End-to-end workflow testing
- API endpoint testing
- Database integration testing

### User Acceptance Testing (Future)
- Usability testing
- Accessibility testing
- Performance testing under load

## Deployment Guide

### Local Development
```bash
# Clone repository
git clone <repo-url>

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py
```

### Production Deployment Options

#### Option 1: Streamlit Cloud
```bash
# Push to GitHub
git push origin main

# Deploy via Streamlit Cloud dashboard
# https://streamlit.io/cloud
```

#### Option 2: Docker
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

#### Option 3: Heroku
```bash
# Create Procfile
echo "web: streamlit run app.py --server.port=$PORT" > Procfile

# Deploy
heroku create personal-health-optimizer
git push heroku main
```

#### Option 4: AWS EC2
```bash
# Launch EC2 instance
# Install Python and dependencies
sudo apt update
sudo apt install python3-pip
pip3 install -r requirements.txt

# Run with PM2 for process management
pm2 start "streamlit run app.py" --name health-optimizer
```

## Monitoring & Analytics

### Future Implementation
```python
# Usage logging
def log_usage(user_id, action, metadata):
    """
    Log anonymized usage for insights
    
    Examples:
    - Feature usage frequency
    - Average BMI calculation per day
    - Popular export formats
    - User journey analysis
    """

# Health metrics aggregation
def aggregate_health_trends():
    """
    Aggregate anonymized health trends
    
    Insights:
    - Average BMI Indonesia by region
    - Common health goals
    - Seasonal health patterns
    - Preventive medicine effectiveness
    """
```

## Maintenance & Updates

### Version Control
```
v1.0.0 - Initial prototype (Current)
v1.1.0 - Real wearable integration
v1.2.0 - Backend database
v2.0.0 - Mobile app release
```

### Update Schedule
- **Bug fixes**: As needed
- **Security patches**: Immediate
- **Feature updates**: Monthly
- **Major releases**: Quarterly

## Support & Documentation

### User Documentation
- README.md (General overview)
- TECHNICAL.md (This file - Developer guide)
- FAQ.md (Future - Common questions)
- API_DOCS.md (Future - API reference)

### Developer Resources
- Code comments
- Docstrings
- Type hints
- Architecture diagrams

---

**Maintained by:** Ary HH (aryhharyanto@proton.me)  
**Last Updated:** February 2026  
**Version:** 1.0.0
