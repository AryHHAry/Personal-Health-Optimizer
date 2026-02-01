# Setup Guide - Personal Health Optimizer

## 📦 Instalasi Lengkap

### Persyaratan Minimum

**Hardware:**
- Processor: 1 GHz atau lebih
- RAM: 2 GB minimum (4 GB recommended)
- Storage: 500 MB ruang kosong
- Internet: Untuk download dependencies

**Software:**
- Python 3.8, 3.9, 3.10, atau 3.11
- pip (Python package manager)
- Browser modern (Chrome, Firefox, Safari, Edge)

---

## 🚀 Langkah-langkah Instalasi

### 1. Install Python

#### Windows
1. Download Python dari https://www.python.org/downloads/
2. Jalankan installer
3. **PENTING**: Centang "Add Python to PATH"
4. Klik "Install Now"
5. Verifikasi instalasi:
   ```cmd
   python --version
   ```

#### macOS
```bash
# Menggunakan Homebrew
brew install python@3.11

# Atau download dari python.org
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3 python3-pip
```

### 2. Download Personal Health Optimizer

```bash
# Jika menggunakan Git
git clone <repository-url>
cd personal-health-optimizer

# Atau download ZIP dan extract
```

### 3. Install Dependencies

#### Metode 1: Menggunakan requirements.txt (Recommended)
```bash
pip install -r requirements.txt
```

#### Metode 2: Manual installation
```bash
pip install streamlit pandas numpy matplotlib pulp openpyxl pillow
```

#### Troubleshooting Installation

**Jika terjadi error "pip not found":**
```bash
python -m ensurepip --upgrade
```

**Jika terjadi permission error (Linux/macOS):**
```bash
pip install --user -r requirements.txt
```

**Jika terjadi error dengan PuLP:**
```bash
# Install CBC solver
# Ubuntu/Debian:
sudo apt-get install coinor-cbc

# macOS:
brew install cbc

# Windows: PuLP akan menggunakan built-in solver
```

### 4. Verifikasi Instalasi

Buat file test sederhana:

```python
# test_installation.py
import streamlit
import pandas
import numpy
import matplotlib
import pulp
import openpyxl
import PIL

print("✅ Semua package berhasil di-import!")
print(f"Streamlit version: {streamlit.__version__}")
print(f"Pandas version: {pandas.__version__}")
print(f"NumPy version: {numpy.__version__}")
```

Jalankan:
```bash
python test_installation.py
```

---

## 🏃 Menjalankan Aplikasi

### Cara Standar
```bash
streamlit run app.py
```

### Dengan Port Kustom
```bash
streamlit run app.py --server.port 8080
```

### Dengan Konfigurasi Khusus
```bash
streamlit run app.py --server.port 8501 --server.address localhost --browser.gatherUsageStats false
```

### Background Process (Linux/macOS)
```bash
nohup streamlit run app.py &
```

### Background Process (Windows)
```cmd
start /b streamlit run app.py
```

---

## 🔧 Konfigurasi

### File Konfigurasi Streamlit (Opsional)

Buat folder `.streamlit` dan file `config.toml`:

```bash
mkdir .streamlit
nano .streamlit/config.toml
```

Isi dengan:

```toml
[server]
port = 8501
address = "localhost"
headless = false

[browser]
gatherUsageStats = false
serverAddress = "localhost"

[theme]
primaryColor = "#667eea"
backgroundColor = "#f5f7fa"
secondaryBackgroundColor = "#c3cfe2"
textColor = "#1e3a8a"
font = "sans serif"
```

---

## 🌐 Akses Aplikasi

Setelah menjalankan `streamlit run app.py`, aplikasi akan otomatis membuka di browser.

Jika tidak otomatis, buka:
```
http://localhost:8501
```

Untuk akses dari perangkat lain di jaringan yang sama:
```
http://<ip-address-komputer>:8501
```

Cek IP address:
```bash
# Windows
ipconfig

# Linux/macOS
ifconfig
# atau
ip addr show
```

---

## 📱 Akses dari Mobile

1. Pastikan komputer dan mobile di jaringan WiFi yang sama
2. Jalankan aplikasi di komputer
3. Cari IP address komputer (contoh: 192.168.1.100)
4. Di browser mobile, buka: `http://192.168.1.100:8501`

---

## 🐛 Troubleshooting Umum

### Error: "ModuleNotFoundError"
```bash
# Install package yang hilang
pip install <package-name>

# Atau reinstall semua
pip install -r requirements.txt --force-reinstall
```

### Error: Port sudah digunakan
```bash
# Gunakan port lain
streamlit run app.py --server.port 8502

# Atau kill process di port 8501 (Linux/macOS)
lsof -ti:8501 | xargs kill -9

# Windows
netstat -ano | findstr :8501
taskkill /PID <PID> /F
```

### Error: "Cannot connect to browser"
```bash
# Run headless mode
streamlit run app.py --server.headless true
```

### Aplikasi lambat/freeze
```bash
# Clear cache Streamlit
streamlit cache clear

# Restart aplikasi
# Tekan Ctrl+C di terminal
# Jalankan ulang: streamlit run app.py
```

### Error: "Permission denied"
```bash
# Linux/macOS - gunakan virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

---

## 🔄 Update Aplikasi

### Update Dependencies
```bash
pip install --upgrade streamlit pandas numpy matplotlib pulp openpyxl pillow
```

### Update Aplikasi (jika ada versi baru)
```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

---

## 💾 Backup & Restore

### Backup Data (jika menyimpan lokal)
```bash
# Backup session data
cp -r .streamlit/ backup/
```

### Export Data dari Aplikasi
1. Buka aplikasi
2. Pergi ke tab "Keamanan Data"
3. Klik "Download Semua Data"
4. Simpan file JSON

### Restore Data
- Import file JSON kembali ke aplikasi
- Atau restore folder backup

---

## 🚀 Advanced Setup

### Virtual Environment (Recommended untuk Development)

#### Windows
```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

#### Linux/macOS
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Docker Setup (untuk Deployment)

Create `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Build dan run:
```bash
docker build -t health-optimizer .
docker run -p 8501:8501 health-optimizer
```

### Docker Compose

Create `docker-compose.yml`:
```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8501:8501"
    volumes:
      - ./data:/app/data
    environment:
      - STREAMLIT_SERVER_PORT=8501
    restart: unless-stopped
```

Run:
```bash
docker-compose up -d
```

---

## 🔐 Security Setup (Production)

### Enable HTTPS (menggunakan Nginx)

1. Install Nginx
2. Install Certbot untuk SSL
3. Konfigurasi reverse proxy

```nginx
server {
    listen 80;
    server_name yourdomain.com;
    
    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Firewall Setup (Linux)
```bash
sudo ufw allow 8501/tcp
sudo ufw enable
```

---

## 📊 Monitoring

### Check Running Process
```bash
# Linux/macOS
ps aux | grep streamlit

# Windows
tasklist | findstr streamlit
```

### View Logs
```bash
# Redirect output ke file
streamlit run app.py > app.log 2>&1

# Atau menggunakan systemd (Linux)
sudo journalctl -u streamlit-app -f
```

---

## 🆘 Mendapatkan Bantuan

### Dokumentasi
- README.md - Overview dan fitur
- TECHNICAL.md - Dokumentasi teknis
- SETUP.md - Guide ini

### Support
- Email: aryhharyanto@proton.me
- Sertakan informasi:
  - Versi Python
  - OS yang digunakan
  - Error message lengkap
  - Screenshot (jika perlu)

### Common Commands
```bash
# Check Python version
python --version

# Check pip version
pip --version

# List installed packages
pip list

# Check Streamlit version
streamlit --version

# Streamlit help
streamlit --help

# Clear Streamlit cache
streamlit cache clear
```

---

## ✅ Checklist Setup

- [ ] Python 3.8+ terinstall
- [ ] pip terinstall dan update
- [ ] requirements.txt terinstall
- [ ] app.py ada di folder kerja
- [ ] streamlit run app.py berhasil
- [ ] Browser membuka aplikasi
- [ ] Semua fitur berfungsi normal
- [ ] Data dapat di-export
- [ ] (Opsional) Virtual environment dibuat
- [ ] (Opsional) Docker setup untuk production

---

**Happy Health Optimizing! 🏥💪**

*Created by Ary HH - For Indonesian Health Management*
