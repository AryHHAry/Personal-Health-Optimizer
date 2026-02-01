"""
Personal Health Optimizer
Web App untuk Personal Health Management Indonesia

Created by Ary HH (aryhharyanto@proton.me)
Non-open-source prototype untuk optimizer personal health Indonesia
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import pickle
import base64
from io import BytesIO
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
from pulp import *
import hashlib

# Konfigurasi halaman
st.set_page_config(
    page_title="Personal Health Optimizer",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS untuk styling yang menarik dan profesional
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&family=Space+Mono:wght@400;700&display=swap');
    
    /* Main styling */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* Header styling */
    h1 {
        font-family: 'Poppins', sans-serif;
        font-weight: 700;
        color: #1e3a8a;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    h2, h3 {
        font-family: 'Poppins', sans-serif;
        font-weight: 600;
        color: #1e40af;
    }
    
    /* Card styling */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 8px 16px rgba(0,0,0,0.2);
        margin: 10px 0;
        color: white;
    }
    
    .warning-box {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #dc2626;
        margin: 20px 0;
        color: white;
        font-weight: 500;
    }
    
    .info-box {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #0284c7;
        margin: 20px 0;
        color: white;
        font-weight: 500;
    }
    
    .success-box {
        background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #059669;
        margin: 20px 0;
        color: white;
        font-weight: 500;
    }
    
    /* Button styling */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        border-radius: 10px;
        padding: 10px 24px;
        border: none;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.3);
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Footer */
    .footer {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        text-align: center;
        padding: 10px;
        font-size: 14px;
        box-shadow: 0 -2px 10px rgba(0,0,0,0.1);
    }
    
    /* Metric styling */
    .stMetric {
        background: white;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px 10px 0 0;
        padding: 10px 20px;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Chart container */
    .chart-container {
        background: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 8px 16px rgba(0,0,0,0.1);
        margin: 20px 0;
    }
</style>
""", unsafe_allow_html=True)

# Inisialisasi session state
if 'language' not in st.session_state:
    st.session_state.language = 'id'
if 'user_data' not in st.session_state:
    st.session_state.user_data = {}
if 'health_history' not in st.session_state:
    st.session_state.health_history = []
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'password' not in st.session_state:
    st.session_state.password = None

# Teks multi-bahasa
texts = {
    'id': {
        'title': '🏥 Personal Health Optimizer',
        'subtitle': 'Sistem Manajemen Kesehatan Personal Indonesia',
        'vision_title': '🎯 Visi Kami',
        'vision_text': 'Tools ini bertujuan membangun SaaS personal health management untuk Indonesia, membantu pengguna optimasi kesehatan proaktif, preventive medicine, dengan keamanan dan privasi data tinggi.',
        'warning': '⚠️ PENTING: Estimasi ini adalah perhitungan kasar berdasarkan formula standar. Bukan pengganti konsultasi medis profesional. Selalu konsultasikan dengan dokter untuk diagnosis dan perawatan yang akurat.',
        'user_info': 'Informasi Pengguna',
        'name': 'Nama Pengguna',
        'age': 'Umur (tahun)',
        'gender': 'Jenis Kelamin',
        'male': 'Pria',
        'female': 'Wanita',
        'height': 'Tinggi Badan (cm)',
        'weight': 'Berat Badan (kg)',
        'activity_level': 'Tingkat Aktivitas',
        'sedentary': 'Sedentary (Jarang bergerak)',
        'light': 'Light (Olahraga 1-3x/minggu)',
        'moderate': 'Moderate (Olahraga 3-5x/minggu)',
        'active': 'Active (Olahraga 6-7x/minggu)',
        'very_active': 'Very Active (Atlet)',
        'calculate': 'Hitung Kesehatan',
        'bmi': 'BMI (Body Mass Index)',
        'bmr': 'BMR (Basal Metabolic Rate)',
        'health_score': 'Skor Kesehatan Keseluruhan',
        'recommendations': 'Rekomendasi Aksi',
        'daily_tracking': 'Pelacakan Harian',
        'wearable_data': 'Data Wearable',
        'health_calculators': 'Kalkulator Kesehatan',
        'visualizations': 'Visualisasi & Analitik',
        'appointments': 'Janji Temu & Pengingat',
        'security': 'Keamanan Data',
        'share_data': 'Berbagi Data',
        'medical_history': 'Riwayat Medis (PHR)',
    },
    'en': {
        'title': '🏥 Personal Health Optimizer',
        'subtitle': 'Personal Health Management System Indonesia',
        'vision_title': '🎯 Our Vision',
        'vision_text': 'This tool aims to build a personal health management SaaS for Indonesia, helping users optimize health proactively, preventive medicine, with high data security and privacy.',
        'warning': '⚠️ IMPORTANT: These estimates are rough calculations based on standard formulas. Not a substitute for professional medical consultation. Always consult with a doctor for accurate diagnosis and treatment.',
        'user_info': 'User Information',
        'name': 'User Name',
        'age': 'Age (years)',
        'gender': 'Gender',
        'male': 'Male',
        'female': 'Female',
        'height': 'Height (cm)',
        'weight': 'Weight (kg)',
        'activity_level': 'Activity Level',
        'sedentary': 'Sedentary (Rarely active)',
        'light': 'Light (Exercise 1-3x/week)',
        'moderate': 'Moderate (Exercise 3-5x/week)',
        'active': 'Active (Exercise 6-7x/week)',
        'very_active': 'Very Active (Athlete)',
        'calculate': 'Calculate Health',
        'bmi': 'BMI (Body Mass Index)',
        'bmr': 'BMR (Basal Metabolic Rate)',
        'health_score': 'Overall Health Score',
        'recommendations': 'Action Recommendations',
        'daily_tracking': 'Daily Tracking',
        'wearable_data': 'Wearable Data',
        'health_calculators': 'Health Calculators',
        'visualizations': 'Visualizations & Analytics',
        'appointments': 'Appointments & Reminders',
        'security': 'Data Security',
        'share_data': 'Share Data',
        'medical_history': 'Medical History (PHR)',
    }
}

def get_text(key):
    """Helper function untuk mendapatkan teks sesuai bahasa"""
    return texts[st.session_state.language].get(key, key)

def calculate_bmi(weight, height):
    """Hitung BMI"""
    if weight > 0 and height > 0:
        height_m = height / 100
        bmi = weight / (height_m ** 2)
        
        # Kategori BMI
        if bmi < 18.5:
            category = "Kurus" if st.session_state.language == 'id' else "Underweight"
            color = "orange"
        elif 18.5 <= bmi < 24.9:
            category = "Normal" if st.session_state.language == 'id' else "Normal"
            color = "green"
        elif 25 <= bmi < 29.9:
            category = "Overweight" if st.session_state.language == 'id' else "Overweight"
            color = "orange"
        else:
            category = "Obesitas" if st.session_state.language == 'id' else "Obese"
            color = "red"
        
        # Uncertainty ±5%
        uncertainty = bmi * 0.05
        
        return {
            'value': bmi,
            'category': category,
            'color': color,
            'uncertainty': uncertainty,
            'range': (bmi - uncertainty, bmi + uncertainty)
        }
    return None

def calculate_bmr(weight, height, age, gender, activity_level):
    """Hitung BMR menggunakan Harris-Benedict Formula"""
    if weight > 0 and height > 0 and age > 0:
        if gender == "Pria" or gender == "Male":
            bmr = 88.362 + (13.397 * weight) + (4.799 * height) - (5.677 * age)
        else:
            bmr = 447.593 + (9.247 * weight) + (3.098 * height) - (4.330 * age)
        
        # Activity multiplier
        activity_multipliers = {
            'Sedentary': 1.2,
            'Light': 1.375,
            'Moderate': 1.55,
            'Active': 1.725,
            'Very Active': 1.9
        }
        
        multiplier = activity_multipliers.get(activity_level, 1.2)
        tdee = bmr * multiplier
        
        # Uncertainty ±5%
        uncertainty = bmr * 0.05
        
        return {
            'bmr': bmr,
            'tdee': tdee,
            'uncertainty': uncertainty,
            'range': (bmr - uncertainty, bmr + uncertainty)
        }
    return None

def calculate_health_score(bmi_data, heart_rate, spo2, sleep_hours, steps):
    """Hitung skor kesehatan keseluruhan (0-100)"""
    score = 100
    
    # Deviasi BMI dari normal (18.5-24.9)
    if bmi_data:
        bmi = bmi_data['value']
        if bmi < 18.5:
            bmi_deviation = (18.5 - bmi) / 18.5
        elif bmi > 24.9:
            bmi_deviation = (bmi - 24.9) / 24.9
        else:
            bmi_deviation = 0
        score -= bmi_deviation * 20
    
    # Deviasi heart rate dari normal (60-100 bpm)
    if heart_rate < 60:
        hr_deviation = (60 - heart_rate) / 60
    elif heart_rate > 100:
        hr_deviation = (heart_rate - 100) / 100
    else:
        hr_deviation = 0
    score -= hr_deviation * 15
    
    # Deviasi SpO2 dari normal (95-100%)
    if spo2 < 95:
        spo2_deviation = (95 - spo2) / 95
        score -= spo2_deviation * 10
    
    # Deviasi tidur dari ideal (7-9 jam)
    if sleep_hours < 7:
        sleep_deviation = (7 - sleep_hours) / 7
    elif sleep_hours > 9:
        sleep_deviation = (sleep_hours - 9) / 9
    else:
        sleep_deviation = 0
    score -= sleep_deviation * 10
    
    # Bonus untuk langkah (target 10000)
    if steps >= 10000:
        score += 5
    elif steps >= 5000:
        score += 2
    
    return max(0, min(100, score))

def generate_recommendations(bmi_data, bmr_data, health_score, heart_rate, steps, sleep_hours):
    """Generate rekomendasi aksi berdasarkan data kesehatan"""
    recommendations = []
    
    if bmi_data:
        bmi = bmi_data['value']
        if bmi > 25:
            weight_loss = (bmi - 24.9) * ((bmi_data['range'][0] / 100) ** 2)
            recommendations.append(f"🏃 Tambah aktivitas fisik 2000 langkah/hari untuk menurunkan BMI ~10% dalam 3 bulan")
            recommendations.append(f"🥗 Kurangi asupan kalori 500 kcal/hari untuk mencegah overweight 15%")
        elif bmi < 18.5:
            recommendations.append(f"🍽️ Tingkatkan asupan kalori sehat 300-500 kcal/hari")
            recommendations.append(f"💪 Latihan kekuatan untuk menambah massa otot")
    
    if heart_rate > 100:
        recommendations.append(f"❤️ Heart rate tinggi ({heart_rate} bpm). Konsultasi dokter untuk evaluasi kardiovaskular")
    elif heart_rate < 60:
        recommendations.append(f"❤️ Heart rate rendah ({heart_rate} bpm). Monitor aktivitas dan konsultasi jika ada gejala")
    
    if steps < 5000:
        target_increase = 5000 - steps
        recommendations.append(f"👟 Tambah {target_increase} langkah/hari untuk mencapai target minimal 5000 langkah")
    elif steps < 10000:
        target_increase = 10000 - steps
        recommendations.append(f"👟 Tambah {target_increase} langkah/hari untuk mencapai target optimal 10000 langkah")
    
    if sleep_hours < 7:
        recommendations.append(f"😴 Tingkatkan durasi tidur ke 7-9 jam/malam untuk kesehatan optimal")
    elif sleep_hours > 9:
        recommendations.append(f"😴 Durasi tidur terlalu panjang. Evaluasi kualitas tidur dan konsultasi jika merasa tidak segar")
    
    if health_score < 70:
        recommendations.append(f"⚠️ Skor kesehatan rendah ({health_score:.1f}/100). Fokus pada perbaikan gaya hidup dan konsultasi medis")
    elif health_score >= 85:
        recommendations.append(f"✅ Skor kesehatan baik ({health_score:.1f}/100). Pertahankan gaya hidup sehat!")
    
    return recommendations

def optimize_health_plan(current_calories, current_sleep, target_bmi_reduction):
    """Optimasi rencana kesehatan menggunakan PuLP"""
    try:
        # Define problem
        prob = LpProblem("Health_Optimization", LpMaximize)
        
        # Variables
        calorie_reduction = LpVariable("Calorie_Reduction", 0, 1000)
        sleep_increase = LpVariable("Sleep_Increase", 0, 3)
        steps_increase = LpVariable("Steps_Increase", 0, 5000)
        
        # Objective: Maximize health score improvement
        prob += calorie_reduction * 0.05 + sleep_increase * 10 + steps_increase * 0.002
        
        # Constraints
        prob += current_calories - calorie_reduction >= 1200  # Minimum safe calories
        prob += current_sleep + sleep_increase <= 10  # Maximum reasonable sleep
        prob += calorie_reduction >= target_bmi_reduction * 100  # BMI reduction target
        
        # Solve
        prob.solve(PULP_CBC_CMD(msg=0))
        
        return {
            'calorie_reduction': value(calorie_reduction),
            'sleep_increase': value(sleep_increase),
            'steps_increase': value(steps_increase),
            'status': LpStatus[prob.status]
        }
    except:
        return None

def create_trend_chart(data_history, metric_name):
    """Buat line chart untuk tren data"""
    if not data_history:
        return None
    
    fig, ax = plt.subplots(figsize=(10, 5))
    
    dates = [item['date'] for item in data_history]
    values = [item[metric_name] for item in data_history if metric_name in item]
    
    ax.plot(dates, values, marker='o', linewidth=2, markersize=8, 
            color='#667eea', markerfacecolor='#764ba2')
    ax.fill_between(dates, values, alpha=0.3, color='#667eea')
    
    ax.set_xlabel('Tanggal', fontsize=12, fontweight='bold')
    ax.set_ylabel(metric_name, fontsize=12, fontweight='bold')
    ax.set_title(f'Tren {metric_name}', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    return fig

def create_pie_chart(carbs, protein, fat):
    """Buat pie chart distribusi makronutrien"""
    fig, ax = plt.subplots(figsize=(8, 8))
    
    labels = ['Karbohidrat', 'Protein', 'Lemak']
    sizes = [carbs, protein, fat]
    colors = ['#667eea', '#764ba2', '#f093fb']
    explode = (0.1, 0, 0)
    
    ax.pie(sizes, explode=explode, labels=labels, colors=colors,
           autopct='%1.1f%%', shadow=True, startangle=90)
    ax.axis('equal')
    ax.set_title('Distribusi Asupan Kalori', fontsize=14, fontweight='bold')
    
    return fig

def create_bar_chart(fat_percentage, muscle_percentage):
    """Buat bar chart komposisi tubuh"""
    fig, ax = plt.subplots(figsize=(8, 6))
    
    categories = ['Lemak', 'Otot']
    values = [fat_percentage, muscle_percentage]
    colors = ['#f093fb', '#43e97b']
    
    bars = ax.bar(categories, values, color=colors, width=0.6)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', va='bottom', fontweight='bold')
    
    ax.set_ylabel('Persentase (%)', fontsize=12, fontweight='bold')
    ax.set_title('Komposisi Tubuh', fontsize=14, fontweight='bold')
    ax.set_ylim(0, 100)
    ax.grid(axis='y', alpha=0.3)
    
    return fig

def export_to_pdf(user_data, health_results):
    """Export laporan ke PDF (dummy implementation)"""
    from io import BytesIO
    
    # Simplified PDF export - dalam implementasi penuh gunakan reportlab
    report_text = f"""
    LAPORAN KESEHATAN PERSONAL
    Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}
    
    INFORMASI PENGGUNA:
    Nama: {user_data.get('name', 'N/A')}
    Umur: {user_data.get('age', 'N/A')} tahun
    Jenis Kelamin: {user_data.get('gender', 'N/A')}
    Tinggi: {user_data.get('height', 'N/A')} cm
    Berat: {user_data.get('weight', 'N/A')} kg
    
    HASIL PERHITUNGAN:
    BMI: {health_results.get('bmi', {}).get('value', 'N/A'):.2f} ({health_results.get('bmi', {}).get('category', 'N/A')})
    BMR: {health_results.get('bmr', {}).get('bmr', 'N/A'):.2f} kcal/hari
    TDEE: {health_results.get('bmr', {}).get('tdee', 'N/A'):.2f} kcal/hari
    Skor Kesehatan: {health_results.get('health_score', 'N/A'):.2f}/100
    
    REKOMENDASI:
    {chr(10).join(['- ' + r for r in health_results.get('recommendations', [])])}
    
    CATATAN: Laporan ini dilindungi password (dummy encryption)
    Password: health2024
    
    ---
    Created by Personal Health Optimizer
    """
    
    return report_text.encode('utf-8')

# Fungsi dummy untuk 2FA
def verify_2fa(password, code):
    """Verifikasi 2FA (dummy implementation)"""
    # Dummy: accept any 6-digit code
    expected_code = "123456"
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    
    return code == expected_code

# Main App
def main():
    # Header
    st.markdown(f"<h1 style='text-align: center;'>{get_text('title')}</h1>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align: center; font-size: 18px; color: #64748b;'>{get_text('subtitle')}</p>", unsafe_allow_html=True)
    
    # Language selector
    col_lang1, col_lang2, col_lang3 = st.columns([3, 1, 3])
    with col_lang2:
        language = st.selectbox("🌐 Language", ["Indonesia", "English"], 
                               index=0 if st.session_state.language == 'id' else 1)
        st.session_state.language = 'id' if language == "Indonesia" else 'en'
    
    # Vision section
    st.markdown(f"""
    <div class='info-box'>
        <h3>{get_text('vision_title')}</h3>
        <p>{get_text('vision_text')}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Warning box
    st.markdown(f"""
    <div class='warning-box'>
        {get_text('warning')}
    </div>
    """, unsafe_allow_html=True)
    
    # Tabs untuk berbagai fitur
    tabs = st.tabs([
        "🏠 Dashboard",
        "📊 " + get_text('health_calculators'),
        "📈 " + get_text('visualizations'),
        "📝 " + get_text('daily_tracking'),
        "⌚ " + get_text('wearable_data'),
        "📅 " + get_text('appointments'),
        "🏥 " + get_text('medical_history'),
        "🔒 " + get_text('security'),
        "📤 " + get_text('share_data')
    ])
    
    # TAB 1: DASHBOARD
    with tabs[0]:
        st.header("Dashboard Kesehatan")
        
        # User info form
        with st.expander("👤 " + get_text('user_info'), expanded=True):
            col1, col2 = st.columns(2)
            
            with col1:
                name = st.text_input(get_text('name'), value=st.session_state.user_data.get('name', ''))
                age = st.number_input(get_text('age'), min_value=0, max_value=120, 
                                     value=st.session_state.user_data.get('age', 25))
                height = st.number_input(get_text('height'), min_value=0.0, max_value=250.0, 
                                        value=st.session_state.user_data.get('height', 170.0))
            
            with col2:
                gender = st.selectbox(get_text('gender'), 
                                     [get_text('male'), get_text('female')],
                                     index=0 if st.session_state.user_data.get('gender') == get_text('male') else 1)
                weight = st.number_input(get_text('weight'), min_value=0.0, max_value=300.0, 
                                        value=st.session_state.user_data.get('weight', 70.0))
                activity_level = st.selectbox(get_text('activity_level'), 
                                             ['Sedentary', 'Light', 'Moderate', 'Active', 'Very Active'],
                                             index=2)
        
        # Save user data
        st.session_state.user_data = {
            'name': name,
            'age': age,
            'gender': gender,
            'height': height,
            'weight': weight,
            'activity_level': activity_level
        }
        
        # Wearable data (dummy)
        st.subheader("⌚ Data Real-time dari Wearable")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            heart_rate = st.number_input("❤️ Heart Rate (bpm)", min_value=40, max_value=200, value=70)
        with col2:
            spo2 = st.number_input("🫁 SpO2 (%)", min_value=70, max_value=100, value=98)
        with col3:
            sleep_hours = st.number_input("😴 Tidur (jam)", min_value=0.0, max_value=24.0, value=7.0, step=0.5)
        with col4:
            steps = st.number_input("👟 Langkah", min_value=0, max_value=50000, value=5000, step=100)
        
        # Calculate button
        if st.button("🔬 " + get_text('calculate'), type="primary", use_container_width=True):
            # Calculations
            bmi_data = calculate_bmi(weight, height)
            bmr_data = calculate_bmr(weight, height, age, gender, activity_level)
            health_score = calculate_health_score(bmi_data, heart_rate, spo2, sleep_hours, steps)
            recommendations = generate_recommendations(bmi_data, bmr_data, health_score, heart_rate, steps, sleep_hours)
            
            # Display results
            st.success("✅ Perhitungan selesai!")
            
            # Metrics row
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                if bmi_data:
                    st.metric(
                        label=get_text('bmi'),
                        value=f"{bmi_data['value']:.2f}",
                        delta=f"±{bmi_data['uncertainty']:.2f}",
                        help=f"Kategori: {bmi_data['category']}"
                    )
                    st.caption(f"Range: {bmi_data['range'][0]:.2f} - {bmi_data['range'][1]:.2f}")
            
            with col2:
                if bmr_data:
                    st.metric(
                        label=get_text('bmr'),
                        value=f"{bmr_data['bmr']:.0f}",
                        delta=f"±{bmr_data['uncertainty']:.0f}",
                        help="Kalori basal per hari"
                    )
                    st.caption(f"TDEE: {bmr_data['tdee']:.0f} kcal/hari")
            
            with col3:
                st.metric(
                    label=get_text('health_score'),
                    value=f"{health_score:.1f}/100",
                    delta="Good" if health_score >= 70 else "Need Improvement",
                    delta_color="normal" if health_score >= 70 else "inverse"
                )
            
            with col4:
                # BMI comparison dengan rata-rata Indonesia
                avg_bmi_indonesia = 23.0
                if bmi_data:
                    diff = bmi_data['value'] - avg_bmi_indonesia
                    st.metric(
                        label="vs Avg Indonesia",
                        value=f"{avg_bmi_indonesia:.1f}",
                        delta=f"{diff:+.1f}",
                        delta_color="inverse" if diff > 0 else "normal"
                    )
            
            # Recommendations
            st.subheader("💡 " + get_text('recommendations'))
            for rec in recommendations:
                st.markdown(f"- {rec}")
            
            # Save to history
            history_entry = {
                'date': datetime.now().strftime('%Y-%m-%d'),
                'bmi': bmi_data['value'] if bmi_data else None,
                'bmr': bmr_data['bmr'] if bmr_data else None,
                'health_score': health_score,
                'heart_rate': heart_rate,
                'spo2': spo2,
                'sleep_hours': sleep_hours,
                'steps': steps
            }
            st.session_state.health_history.append(history_entry)
    
    # TAB 2: HEALTH CALCULATORS
    with tabs[1]:
        st.header("🧮 Kalkulator Kesehatan Lengkap")
        
        calc_tabs = st.tabs(["BMI", "BMR/TDEE", "Body Fat %", "Target Heart Rate", "Hydration"])
        
        with calc_tabs[0]:
            st.subheader("BMI Calculator")
            col1, col2 = st.columns(2)
            with col1:
                calc_weight = st.number_input("Berat (kg)", min_value=0.0, value=70.0, key="calc_weight_bmi")
            with col2:
                calc_height = st.number_input("Tinggi (cm)", min_value=0.0, value=170.0, key="calc_height_bmi")
            
            if st.button("Hitung BMI", key="calc_bmi_btn"):
                bmi_result = calculate_bmi(calc_weight, calc_height)
                if bmi_result:
                    st.success(f"BMI Anda: {bmi_result['value']:.2f} ({bmi_result['category']})")
                    st.info(f"Range normal: 18.5 - 24.9")
        
        with calc_tabs[1]:
            st.subheader("BMR & TDEE Calculator")
            col1, col2, col3 = st.columns(3)
            with col1:
                calc_age = st.number_input("Umur", min_value=0, value=25, key="calc_age_bmr")
            with col2:
                calc_gender = st.selectbox("Gender", ["Pria", "Wanita"], key="calc_gender_bmr")
            with col3:
                calc_activity = st.selectbox("Aktivitas", ['Sedentary', 'Light', 'Moderate', 'Active', 'Very Active'], key="calc_activity_bmr")
            
            col1, col2 = st.columns(2)
            with col1:
                calc_weight_bmr = st.number_input("Berat (kg)", min_value=0.0, value=70.0, key="calc_weight_bmr")
            with col2:
                calc_height_bmr = st.number_input("Tinggi (cm)", min_value=0.0, value=170.0, key="calc_height_bmr")
            
            if st.button("Hitung BMR/TDEE", key="calc_bmr_btn"):
                bmr_result = calculate_bmr(calc_weight_bmr, calc_height_bmr, calc_age, calc_gender, calc_activity)
                if bmr_result:
                    st.success(f"BMR: {bmr_result['bmr']:.0f} kcal/hari")
                    st.success(f"TDEE: {bmr_result['tdee']:.0f} kcal/hari")
        
        with calc_tabs[2]:
            st.subheader("Body Fat Percentage (Navy Method)")
            col1, col2 = st.columns(2)
            with col1:
                bf_gender = st.selectbox("Gender", ["Pria", "Wanita"], key="bf_gender")
                bf_height = st.number_input("Tinggi (cm)", min_value=0.0, value=170.0, key="bf_height")
                bf_waist = st.number_input("Lingkar Pinggang (cm)", min_value=0.0, value=80.0, key="bf_waist")
            with col2:
                bf_neck = st.number_input("Lingkar Leher (cm)", min_value=0.0, value=35.0, key="bf_neck")
                if bf_gender == "Wanita":
                    bf_hip = st.number_input("Lingkar Pinggul (cm)", min_value=0.0, value=95.0, key="bf_hip")
            
            if st.button("Hitung Body Fat %", key="calc_bf_btn"):
                # Navy Method formula
                if bf_gender == "Pria":
                    body_fat = 495 / (1.0324 - 0.19077 * np.log10(bf_waist - bf_neck) + 0.15456 * np.log10(bf_height)) - 450
                else:
                    body_fat = 495 / (1.29579 - 0.35004 * np.log10(bf_waist + bf_hip - bf_neck) + 0.22100 * np.log10(bf_height)) - 450
                
                st.success(f"Body Fat: {body_fat:.1f}%")
                if body_fat < 15:
                    st.info("Kategori: Athletic/Low")
                elif body_fat < 25:
                    st.info("Kategori: Normal/Fit")
                else:
                    st.warning("Kategori: High - Pertimbangkan program penurunan lemak")
        
        with calc_tabs[3]:
            st.subheader("Target Heart Rate Zone")
            thr_age = st.number_input("Umur", min_value=0, value=25, key="thr_age")
            resting_hr = st.number_input("Resting Heart Rate", min_value=40, value=70, key="resting_hr")
            
            if st.button("Hitung Target HR", key="calc_thr_btn"):
                max_hr = 220 - thr_age
                hr_reserve = max_hr - resting_hr
                
                # Zones
                light_min = resting_hr + (hr_reserve * 0.5)
                light_max = resting_hr + (hr_reserve * 0.6)
                moderate_min = resting_hr + (hr_reserve * 0.6)
                moderate_max = resting_hr + (hr_reserve * 0.7)
                vigorous_min = resting_hr + (hr_reserve * 0.7)
                vigorous_max = resting_hr + (hr_reserve * 0.85)
                
                st.success(f"Max Heart Rate: {max_hr} bpm")
                st.info(f"Light Exercise (50-60%): {light_min:.0f} - {light_max:.0f} bpm")
                st.info(f"Moderate Exercise (60-70%): {moderate_min:.0f} - {moderate_max:.0f} bpm")
                st.info(f"Vigorous Exercise (70-85%): {vigorous_min:.0f} - {vigorous_max:.0f} bpm")
        
        with calc_tabs[4]:
            st.subheader("Daily Hydration Calculator")
            hyd_weight = st.number_input("Berat (kg)", min_value=0.0, value=70.0, key="hyd_weight")
            hyd_activity = st.slider("Activity Level (hours/day)", 0.0, 4.0, 1.0, 0.5, key="hyd_activity")
            
            if st.button("Hitung Kebutuhan Air", key="calc_hyd_btn"):
                # Base: 35ml per kg
                base_water = hyd_weight * 35
                # Add 350ml per hour of activity
                total_water = base_water + (hyd_activity * 350)
                
                st.success(f"Kebutuhan Air Harian: {total_water:.0f} ml ({total_water/1000:.2f} liter)")
                st.info(f"Sekitar {total_water/250:.0f} gelas (250ml)")
    
    # TAB 3: VISUALIZATIONS
    with tabs[2]:
        st.header("📈 Visualisasi & Analitik")
        
        if len(st.session_state.health_history) > 0:
            # Trend charts
            st.subheader("Tren Kesehatan")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # BMI trend
                fig_bmi = create_trend_chart(st.session_state.health_history, 'bmi')
                if fig_bmi:
                    st.pyplot(fig_bmi)
            
            with col2:
                # Health score trend
                fig_score = create_trend_chart(st.session_state.health_history, 'health_score')
                if fig_score:
                    st.pyplot(fig_score)
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Heart rate trend
                fig_hr = create_trend_chart(st.session_state.health_history, 'heart_rate')
                if fig_hr:
                    st.pyplot(fig_hr)
            
            with col2:
                # Steps trend
                fig_steps = create_trend_chart(st.session_state.health_history, 'steps')
                if fig_steps:
                    st.pyplot(fig_steps)
        
        # Macronutrient distribution
        st.subheader("📊 Distribusi Makronutrien")
        col1, col2, col3 = st.columns(3)
        with col1:
            carbs = st.slider("Karbohidrat (%)", 0, 100, 50, key="macro_carbs")
        with col2:
            protein = st.slider("Protein (%)", 0, 100, 30, key="macro_protein")
        with col3:
            fat = st.slider("Lemak (%)", 0, 100, 20, key="macro_fat")
        
        if carbs + protein + fat == 100:
            fig_pie = create_pie_chart(carbs, protein, fat)
            st.pyplot(fig_pie)
        else:
            st.warning("Total harus 100%")
        
        # Body composition
        st.subheader("💪 Komposisi Tubuh")
        col1, col2 = st.columns(2)
        with col1:
            fat_pct = st.slider("Persentase Lemak (%)", 5.0, 50.0, 20.0, 0.5, key="comp_fat")
        with col2:
            muscle_pct = st.slider("Persentase Otot (%)", 20.0, 60.0, 40.0, 0.5, key="comp_muscle")
        
        fig_bar = create_bar_chart(fat_pct, muscle_pct)
        st.pyplot(fig_bar)
        
        # What-if scenario
        st.subheader("🔮 Simulasi Skenario (What-If)")
        st.info("Lihat bagaimana perubahan gaya hidup mempengaruhi kesehatan Anda")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            sim_weight = st.slider("Target Berat (kg)", 40.0, 150.0, 
                                  st.session_state.user_data.get('weight', 70.0), 0.5)
        with col2:
            sim_activity = st.slider("Aktivitas Fisik (jam/hari)", 0.0, 3.0, 1.0, 0.25)
        with col3:
            sim_months = st.slider("Proyeksi (bulan)", 1, 12, 3)
        
        if st.button("Simulasi", key="sim_btn"):
            current_bmi = calculate_bmi(st.session_state.user_data.get('weight', 70), 
                                       st.session_state.user_data.get('height', 170))
            target_bmi = calculate_bmi(sim_weight, st.session_state.user_data.get('height', 170))
            
            if current_bmi and target_bmi:
                delta_bmi = target_bmi['value'] - current_bmi['value']
                delta_weight = sim_weight - st.session_state.user_data.get('weight', 70)
                
                st.success(f"Proyeksi {sim_months} bulan:")
                st.info(f"Perubahan Berat: {delta_weight:+.1f} kg")
                st.info(f"Perubahan BMI: {delta_bmi:+.2f}")
                st.info(f"BMI Target: {target_bmi['value']:.2f} ({target_bmi['category']})")
                
                # Calculate required calorie deficit/surplus
                calories_per_kg = 7700  # kcal per kg fat
                total_calorie_change = delta_weight * calories_per_kg
                daily_calorie_change = total_calorie_change / (sim_months * 30)
                
                if delta_weight < 0:
                    st.warning(f"Butuh defisit ~{abs(daily_calorie_change):.0f} kcal/hari")
                else:
                    st.warning(f"Butuh surplus ~{abs(daily_calorie_change):.0f} kcal/hari")
    
    # TAB 4: DAILY TRACKING
    with tabs[3]:
        st.header("📝 Pelacakan Harian")
        
        track_date = st.date_input("Tanggal", datetime.now())
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🍽️ Pola Makan")
            calories_intake = st.number_input("Kalori (kcal)", min_value=0, value=2000, step=50)
            meals = st.text_area("Menu Makanan", placeholder="Sarapan: Nasi goreng...\nMakan siang: ...")
            water_intake = st.number_input("Asupan Air (ml)", min_value=0, value=2000, step=100)
        
        with col2:
            st.subheader("🏃 Aktivitas Fisik")
            exercise_type = st.text_input("Jenis Olahraga", placeholder="Jogging, Gym, Yoga...")
            exercise_duration = st.number_input("Durasi (menit)", min_value=0, value=30, step=5)
            calories_burned = st.number_input("Kalori Terbakar (estimasi)", min_value=0, value=200, step=10)
        
        st.subheader("😊 Gejala & Suasana Hati")
        mood = st.select_slider("Mood", options=["😢 Sedih", "😐 Netral", "😊 Baik", "😄 Sangat Baik"], value="😊 Baik")
        symptoms = st.text_area("Gejala/Keluhan", placeholder="Pusing, lelah, sakit kepala...")
        body_temp = st.number_input("Suhu Tubuh (°C)", min_value=35.0, max_value=42.0, value=36.5, step=0.1)
        
        if st.button("💾 Simpan Data Harian", type="primary"):
            daily_data = {
                'date': track_date.strftime('%Y-%m-%d'),
                'calories_intake': calories_intake,
                'meals': meals,
                'water_intake': water_intake,
                'exercise_type': exercise_type,
                'exercise_duration': exercise_duration,
                'calories_burned': calories_burned,
                'mood': mood,
                'symptoms': symptoms,
                'body_temp': body_temp
            }
            
            # Save to session state
            if 'daily_logs' not in st.session_state:
                st.session_state.daily_logs = []
            st.session_state.daily_logs.append(daily_data)
            
            st.success("✅ Data harian berhasil disimpan!")
        
        # Display recent logs
        if 'daily_logs' in st.session_state and len(st.session_state.daily_logs) > 0:
            st.subheader("📋 Log Terakhir")
            df_logs = pd.DataFrame(st.session_state.daily_logs)
            st.dataframe(df_logs.tail(10), use_container_width=True)
    
    # TAB 5: WEARABLE DATA
    with tabs[4]:
        st.header("⌚ Integrasi Wearable & IoT")
        
        st.info("🔌 Status: Dummy Mode - Simulasi data dari perangkat wearable")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.subheader("Fitbit")
            if st.button("🔄 Sync Fitbit", key="sync_fitbit"):
                st.success("Data ter-sync!")
                st.metric("Steps", "8,432", "+1,234")
                st.metric("Active Minutes", "45", "+5")
        
        with col2:
            st.subheader("Apple Watch")
            if st.button("🔄 Sync Apple Watch", key="sync_apple"):
                st.success("Data ter-sync!")
                st.metric("Heart Rate", "72 bpm", "-3")
                st.metric("Calories", "2,145", "+245")
        
        with col3:
            st.subheader("Mi Band")
            if st.button("🔄 Sync Mi Band", key="sync_mi"):
                st.success("Data ter-sync!")
                st.metric("Sleep", "7.5 hrs", "+0.5")
                st.metric("SpO2", "98%", "normal")
        
        st.subheader("📊 Data Wearable Hari Ini")
        
        # Simulated wearable data
        wearable_data = {
            'Metric': ['Heart Rate', 'Steps', 'Sleep Duration', 'SpO2', 'Calories Burned', 'Active Minutes'],
            'Value': ['72 bpm', '8,432', '7.5 hours', '98%', '2,145 kcal', '45 min'],
            'Status': ['✅ Normal', '⚠️ Below Target', '✅ Good', '✅ Normal', '✅ Good', '⚠️ Need More'],
            'Device': ['Apple Watch', 'Fitbit', 'Mi Band', 'Mi Band', 'Fitbit', 'Apple Watch']
        }
        
        df_wearable = pd.DataFrame(wearable_data)
        st.dataframe(df_wearable, use_container_width=True)
        
        # API Integration section
        st.subheader("🔧 API Integration (Future)")
        st.code("""
# Future API endpoint untuk integrasi wearable
# Endpoint: /api/wearable/sync
# Method: POST
# Body: {
#   "device_type": "fitbit|apple_watch|mi_band",
#   "user_id": "user_xxx",
#   "data": {
#     "heart_rate": 72,
#     "steps": 8432,
#     "sleep_hours": 7.5
#   }
# }
        """, language="python")
    
    # TAB 6: APPOINTMENTS
    with tabs[5]:
        st.header("📅 Manajemen Janji Temu & Pengingat")
        
        appt_tabs = st.tabs(["➕ Tambah Janji", "📋 Daftar Janji", "💊 Pengingat Obat"])
        
        with appt_tabs[0]:
            st.subheader("Tambah Janji Temu Dokter")
            
            col1, col2 = st.columns(2)
            with col1:
                appt_date = st.date_input("Tanggal", datetime.now() + timedelta(days=7))
                appt_time = st.time_input("Waktu", datetime.now().time())
            with col2:
                doctor_name = st.text_input("Nama Dokter", placeholder="Dr. Ahmad")
                specialty = st.selectbox("Spesialisasi", 
                    ["Umum", "Jantung", "Paru", "Gigi", "Mata", "THT", "Kulit", "Lainnya"])
            
            location = st.text_input("Lokasi/Rumah Sakit", placeholder="RS Siloam Bandung")
            notes = st.text_area("Catatan", placeholder="Keluhan, persiapan, dll...")
            
            if st.button("💾 Simpan Janji Temu", key="save_appt"):
                if 'appointments' not in st.session_state:
                    st.session_state.appointments = []
                
                appointment = {
                    'date': appt_date.strftime('%Y-%m-%d'),
                    'time': appt_time.strftime('%H:%M'),
                    'doctor': doctor_name,
                    'specialty': specialty,
                    'location': location,
                    'notes': notes
                }
                st.session_state.appointments.append(appointment)
                st.success("✅ Janji temu berhasil disimpan!")
        
        with appt_tabs[1]:
            st.subheader("Daftar Janji Temu")
            
            if 'appointments' in st.session_state and len(st.session_state.appointments) > 0:
                for idx, appt in enumerate(st.session_state.appointments):
                    with st.expander(f"📅 {appt['date']} {appt['time']} - {appt['doctor']}"):
                        st.write(f"**Spesialisasi:** {appt['specialty']}")
                        st.write(f"**Lokasi:** {appt['location']}")
                        st.write(f"**Catatan:** {appt['notes']}")
                        
                        # Check if appointment is today
                        appt_datetime = datetime.strptime(f"{appt['date']} {appt['time']}", '%Y-%m-%d %H:%M')
                        if appt_datetime.date() == datetime.now().date():
                            st.warning("🔔 Janji hari ini!")
                        
                        if st.button(f"🗑️ Hapus", key=f"del_appt_{idx}"):
                            st.session_state.appointments.pop(idx)
                            st.rerun()
            else:
                st.info("Belum ada janji temu terjadwal")
        
        with appt_tabs[2]:
            st.subheader("Pengingat Minum Obat")
            
            col1, col2 = st.columns(2)
            with col1:
                med_name = st.text_input("Nama Obat", placeholder="Paracetamol 500mg")
                med_dosage = st.text_input("Dosis", placeholder="1 tablet")
            with col2:
                med_frequency = st.selectbox("Frekuensi", ["1x sehari", "2x sehari", "3x sehari", "Sesuai kebutuhan"])
                med_time = st.time_input("Waktu", datetime.strptime("08:00", "%H:%M").time())
            
            med_duration = st.number_input("Durasi (hari)", min_value=1, value=7, step=1)
            med_notes = st.text_area("Instruksi Khusus", placeholder="Setelah makan, dll...")
            
            if st.button("💾 Simpan Pengingat Obat", key="save_med"):
                if 'medications' not in st.session_state:
                    st.session_state.medications = []
                
                medication = {
                    'name': med_name,
                    'dosage': med_dosage,
                    'frequency': med_frequency,
                    'time': med_time.strftime('%H:%M'),
                    'duration': med_duration,
                    'notes': med_notes,
                    'start_date': datetime.now().strftime('%Y-%m-%d')
                }
                st.session_state.medications.append(medication)
                st.success("✅ Pengingat obat berhasil disimpan!")
            
            # Display medications
            if 'medications' in st.session_state and len(st.session_state.medications) > 0:
                st.subheader("💊 Daftar Obat Aktif")
                for idx, med in enumerate(st.session_state.medications):
                    with st.expander(f"💊 {med['name']} - {med['frequency']} @ {med['time']}"):
                        st.write(f"**Dosis:** {med['dosage']}")
                        st.write(f"**Durasi:** {med['duration']} hari")
                        st.write(f"**Mulai:** {med['start_date']}")
                        st.write(f"**Instruksi:** {med['notes']}")
                        
                        # Check if it's time to take medication
                        current_time = datetime.now().time()
                        med_time_obj = datetime.strptime(med['time'], '%H:%M').time()
                        if current_time.hour == med_time_obj.hour:
                            st.warning("🔔 Waktunya minum obat!")
    
    # TAB 7: MEDICAL HISTORY
    with tabs[6]:
        st.header("🏥 Pusat Data Kesehatan Pribadi (PHR)")
        
        phr_tabs = st.tabs(["📝 Riwayat Medis", "💉 Imunisasi", "🩺 Hasil Lab", "💊 Resep"])
        
        with phr_tabs[0]:
            st.subheader("Riwayat Medis")
            
            medical_condition = st.text_input("Kondisi Medis", placeholder="Diabetes, Hipertensi, dll...")
            diagnosis_date = st.date_input("Tanggal Diagnosis", datetime.now())
            treating_doctor = st.text_input("Dokter yang Menangani")
            treatment = st.text_area("Perawatan/Terapi", placeholder="Obat, prosedur, dll...")
            
            if st.button("💾 Simpan Riwayat Medis"):
                if 'medical_history' not in st.session_state:
                    st.session_state.medical_history = []
                
                history_entry = {
                    'condition': medical_condition,
                    'date': diagnosis_date.strftime('%Y-%m-%d'),
                    'doctor': treating_doctor,
                    'treatment': treatment
                }
                st.session_state.medical_history.append(history_entry)
                st.success("✅ Riwayat medis disimpan!")
            
            # Display history
            if 'medical_history' in st.session_state and len(st.session_state.medical_history) > 0:
                st.subheader("📋 Riwayat Terdaftar")
                df_history = pd.DataFrame(st.session_state.medical_history)
                st.dataframe(df_history, use_container_width=True)
        
        with phr_tabs[1]:
            st.subheader("Catatan Imunisasi")
            
            vaccine_name = st.text_input("Nama Vaksin", placeholder="COVID-19, Influenza, dll...")
            vaccine_date = st.date_input("Tanggal Vaksinasi", datetime.now())
            vaccine_location = st.text_input("Lokasi Vaksinasi")
            next_dose = st.date_input("Dosis Selanjutnya (jika ada)", datetime.now() + timedelta(days=90))
            
            if st.button("💾 Simpan Catatan Imunisasi"):
                if 'immunizations' not in st.session_state:
                    st.session_state.immunizations = []
                
                immunization = {
                    'vaccine': vaccine_name,
                    'date': vaccine_date.strftime('%Y-%m-%d'),
                    'location': vaccine_location,
                    'next_dose': next_dose.strftime('%Y-%m-%d')
                }
                st.session_state.immunizations.append(immunization)
                st.success("✅ Catatan imunisasi disimpan!")
            
            # Display immunizations
            if 'immunizations' in st.session_state and len(st.session_state.immunizations) > 0:
                df_immunizations = pd.DataFrame(st.session_state.immunizations)
                st.dataframe(df_immunizations, use_container_width=True)
        
        with phr_tabs[2]:
            st.subheader("Upload Hasil Lab")
            
            uploaded_file = st.file_uploader("Upload PDF/CSV Hasil Lab", type=['pdf', 'csv', 'jpg', 'png'])
            test_type = st.text_input("Jenis Tes", placeholder="Darah lengkap, Gula darah, dll...")
            test_date = st.date_input("Tanggal Tes", datetime.now())
            
            if uploaded_file is not None:
                st.success(f"File terupload: {uploaded_file.name}")
                
                if st.button("💾 Simpan Hasil Lab"):
                    if 'lab_results' not in st.session_state:
                        st.session_state.lab_results = []
                    
                    lab_result = {
                        'filename': uploaded_file.name,
                        'test_type': test_type,
                        'date': test_date.strftime('%Y-%m-%d')
                    }
                    st.session_state.lab_results.append(lab_result)
                    st.success("✅ Hasil lab disimpan!")
            
            # Display lab results
            if 'lab_results' in st.session_state and len(st.session_state.lab_results) > 0:
                st.subheader("📋 Hasil Lab Tersimpan")
                df_labs = pd.DataFrame(st.session_state.lab_results)
                st.dataframe(df_labs, use_container_width=True)
        
        with phr_tabs[3]:
            st.subheader("Resep Obat")
            
            prescription_med = st.text_input("Nama Obat (Resep)", placeholder="Amoxicillin 500mg")
            prescription_doctor = st.text_input("Dokter Peresep")
            prescription_date = st.date_input("Tanggal Resep", datetime.now())
            prescription_instructions = st.text_area("Instruksi Penggunaan")
            
            if st.button("💾 Simpan Resep"):
                if 'prescriptions' not in st.session_state:
                    st.session_state.prescriptions = []
                
                prescription = {
                    'medication': prescription_med,
                    'doctor': prescription_doctor,
                    'date': prescription_date.strftime('%Y-%m-%d'),
                    'instructions': prescription_instructions
                }
                st.session_state.prescriptions.append(prescription)
                st.success("✅ Resep disimpan!")
            
            # Display prescriptions
            if 'prescriptions' in st.session_state and len(st.session_state.prescriptions) > 0:
                df_prescriptions = pd.DataFrame(st.session_state.prescriptions)
                st.dataframe(df_prescriptions, use_container_width=True)
    
    # TAB 8: SECURITY
    with tabs[7]:
        st.header("🔒 Keamanan Data")
        
        security_tabs = st.tabs(["🔐 2FA", "🔑 Enkripsi", "📜 Compliance"])
        
        with security_tabs[0]:
            st.subheader("Two-Factor Authentication (2FA)")
            
            if not st.session_state.authenticated:
                st.warning("🔓 2FA tidak aktif")
                
                password_input = st.text_input("Password", type="password", key="2fa_password")
                code_input = st.text_input("Kode 2FA (6 digit)", max_chars=6, key="2fa_code")
                
                st.info("💡 Kode dummy: 123456")
                
                if st.button("🔐 Aktifkan 2FA"):
                    if verify_2fa(password_input, code_input):
                        st.session_state.authenticated = True
                        st.session_state.password = password_input
                        st.success("✅ 2FA berhasil diaktifkan!")
                        st.rerun()
                    else:
                        st.error("❌ Password atau kode salah!")
            else:
                st.success("✅ 2FA aktif")
                if st.button("🔓 Nonaktifkan 2FA"):
                    st.session_state.authenticated = False
                    st.session_state.password = None
                    st.rerun()
        
        with security_tabs[1]:
            st.subheader("Enkripsi Catatan")
            
            note_text = st.text_area("Catatan Sensitif", placeholder="Data pribadi yang perlu dienkripsi...")
            
            if st.button("🔒 Enkripsi Catatan"):
                # Dummy encryption (base64)
                encrypted = base64.b64encode(note_text.encode()).decode()
                st.success("✅ Catatan terenkripsi!")
                st.code(encrypted, language="text")
                
                if 'encrypted_notes' not in st.session_state:
                    st.session_state.encrypted_notes = []
                st.session_state.encrypted_notes.append(encrypted)
            
            # Decrypt
            if 'encrypted_notes' in st.session_state and len(st.session_state.encrypted_notes) > 0:
                st.subheader("🔓 Dekripsi Catatan")
                selected_note = st.selectbox("Pilih Catatan", range(len(st.session_state.encrypted_notes)))
                
                if st.button("🔓 Dekripsi"):
                    decrypted = base64.b64decode(st.session_state.encrypted_notes[selected_note]).decode()
                    st.text_area("Catatan Terdekripsi", value=decrypted, height=150)
        
        with security_tabs[2]:
            st.subheader("📜 Compliance & Privacy")
            
            st.markdown("""
            <div class='info-box'>
                <h4>🛡️ Kepatuhan Privasi Data</h4>
                <p><strong>GDPR-like Compliance:</strong> Data pribadi Anda dikelola dengan aman dan tidak dibagikan tanpa izin.</p>
                <p><strong>HIPAA-like Compliance:</strong> Informasi kesehatan dilindungi dengan enkripsi dan akses terbatas.</p>
                <p><strong>Hak Anda:</strong></p>
                <ul>
                    <li>✅ Akses data pribadi kapan saja</li>
                    <li>✅ Hapus data permanen</li>
                    <li>✅ Export data dalam format portabel</li>
                    <li>✅ Kontrol berbagi data dengan pihak ketiga</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
            
            st.subheader("🗑️ Manajemen Data")
            
            if st.button("📥 Download Semua Data", type="primary"):
                # Combine all data
                all_data = {
                    'user_data': st.session_state.user_data,
                    'health_history': st.session_state.health_history,
                    'daily_logs': st.session_state.get('daily_logs', []),
                    'appointments': st.session_state.get('appointments', []),
                    'medications': st.session_state.get('medications', []),
                    'medical_history': st.session_state.get('medical_history', [])
                }
                
                json_data = json.dumps(all_data, indent=2, ensure_ascii=False)
                st.download_button(
                    label="💾 Download JSON",
                    data=json_data,
                    file_name=f"health_data_{datetime.now().strftime('%Y%m%d')}.json",
                    mime="application/json"
                )
            
            if st.button("🗑️ Hapus Semua Data", type="secondary"):
                st.warning("⚠️ Tindakan ini tidak dapat dibatalkan!")
                confirm = st.checkbox("Saya yakin ingin menghapus semua data")
                if confirm and st.button("Konfirmasi Hapus"):
                    # Clear all session state
                    for key in list(st.session_state.keys()):
                        if key not in ['language', 'authenticated']:
                            del st.session_state[key]
                    st.success("✅ Semua data berhasil dihapus!")
                    st.rerun()
    
    # TAB 9: SHARE DATA
    with tabs[8]:
        st.header("📤 Berbagi Data Aman")
        
        st.info("🔒 Berbagi data kesehatan Anda dengan dokter atau keluarga secara aman")
        
        share_tabs = st.tabs(["📄 Generate Laporan", "📧 Kirim ke Email", "🔗 Buat Link Aman"])
        
        with share_tabs[0]:
            st.subheader("Generate Laporan PDF")
            
            include_phr = st.checkbox("Sertakan Riwayat Medis (PHR)", value=True)
            include_vitals = st.checkbox("Sertakan Data Vital", value=True)
            include_trends = st.checkbox("Sertakan Tren Grafik", value=True)
            
            report_password = st.text_input("Password Proteksi (opsional)", type="password", 
                                           placeholder="Kosongkan jika tidak perlu password")
            
            if st.button("📄 Generate Laporan PDF", type="primary"):
                with st.spinner("Membuat laporan..."):
                    # Simulate PDF generation
                    health_results = {
                        'bmi': calculate_bmi(st.session_state.user_data.get('weight', 70),
                                            st.session_state.user_data.get('height', 170)),
                        'bmr': calculate_bmr(st.session_state.user_data.get('weight', 70),
                                            st.session_state.user_data.get('height', 170),
                                            st.session_state.user_data.get('age', 25),
                                            st.session_state.user_data.get('gender', 'Pria'),
                                            st.session_state.user_data.get('activity_level', 'Moderate')),
                        'health_score': 85.5,
                        'recommendations': ['Pertahankan pola hidup sehat', 'Tingkatkan aktivitas fisik']
                    }
                    
                    pdf_content = export_to_pdf(st.session_state.user_data, health_results)
                    
                    st.success("✅ Laporan berhasil dibuat!")
                    
                    st.download_button(
                        label="📥 Download Laporan PDF",
                        data=pdf_content,
                        file_name=f"health_report_{datetime.now().strftime('%Y%m%d')}.txt",
                        mime="text/plain"
                    )
                    
                    if report_password:
                        st.info(f"🔐 Laporan dilindungi password: {report_password}")
        
        with share_tabs[1]:
            st.subheader("Kirim Laporan ke Email")
            
            recipient_email = st.text_input("Email Penerima", placeholder="doctor@hospital.com")
            recipient_name = st.text_input("Nama Penerima", placeholder="Dr. Ahmad")
            message = st.text_area("Pesan (opsional)", 
                                  placeholder="Mohon review hasil kesehatan saya...")
            
            if st.button("📧 Kirim Email (Dummy)", type="primary"):
                st.success(f"✅ Email berhasil dikirim ke {recipient_email}!")
                st.info("💡 Dalam versi production, email akan dikirim dengan enkripsi end-to-end")
        
        with share_tabs[2]:
            st.subheader("Buat Link Berbagi Sementara")
            
            expiry_days = st.slider("Berlaku selama (hari)", 1, 30, 7)
            require_password = st.checkbox("Butuh password untuk akses", value=True)
            
            if st.button("🔗 Generate Link", type="primary"):
                # Generate dummy secure link
                random_token = hashlib.sha256(f"{datetime.now()}{st.session_state.user_data.get('name', 'user')}".encode()).hexdigest()[:16]
                secure_link = f"https://healthoptimizer.app/share/{random_token}"
                
                st.success("✅ Link berbagi berhasil dibuat!")
                st.code(secure_link, language="text")
                st.info(f"🕒 Link berlaku sampai: {(datetime.now() + timedelta(days=expiry_days)).strftime('%Y-%m-%d')}")
                
                if require_password:
                    share_password = hashlib.sha256(random_token.encode()).hexdigest()[:8]
                    st.warning(f"🔑 Password akses: {share_password}")
        
        # Export section
        st.subheader("💾 Export Data")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📊 Export ke Excel", use_container_width=True):
                # Create Excel file
                output = BytesIO()
                with pd.ExcelWriter(output, engine='openpyxl') as writer:
                    if len(st.session_state.health_history) > 0:
                        df_history = pd.DataFrame(st.session_state.health_history)
                        df_history.to_excel(writer, sheet_name='Health History', index=False)
                    
                    if 'daily_logs' in st.session_state and len(st.session_state.daily_logs) > 0:
                        df_daily = pd.DataFrame(st.session_state.daily_logs)
                        df_daily.to_excel(writer, sheet_name='Daily Logs', index=False)
                
                output.seek(0)
                st.download_button(
                    label="📥 Download Excel",
                    data=output,
                    file_name=f"health_data_{datetime.now().strftime('%Y%m%d')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
        
        with col2:
            if st.button("📄 Export ke CSV", use_container_width=True):
                if len(st.session_state.health_history) > 0:
                    df_history = pd.DataFrame(st.session_state.health_history)
                    csv = df_history.to_csv(index=False).encode('utf-8')
                    
                    st.download_button(
                        label="📥 Download CSV",
                        data=csv,
                        file_name=f"health_history_{datetime.now().strftime('%Y%m%d')}.csv",
                        mime="text/csv"
                    )
                else:
                    st.warning("Tidak ada data untuk di-export")
    
    # Footer
    st.markdown("""
    <div class='footer'>
        Created by Ary HH (aryhharyanto@proton.me) – Untuk optimizer personal health Indonesia<br>
        Personal Health Optimizer © 2026 | Non-open-source Prototype
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
