# emotionpicture
🎬 emotionpicture     Motion pictures, picked by emotion.   AI-powered movie & series recommendations based on how   you actually feel — not what's trending.
Projet Structure: 

#vibematch_apk/
├── build_full_database.py   ← Run on computer (downloads everything)
├── main.py                  ← Updated app (uses SQLite)
├── database.py              ← SAME file from first response (copy it)
├── buildozer.spec           ← Updated build config
└── movies.db   
# EmotionPicture — Complete Step-by-Step Build Guide

## From Zero to Installed APK on Your Phone

```
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║   🎬 emotionpicture                                               ║
║   Motion pictures, picked by emotion.                             ║
║                                                                   ║
║   What you'll build:                                              ║
║   • Android APK with 350,000+ movies from every country           ║
║   • AI mood-matching engine (works 100% offline)                  ║
║   • 25 emotional vibe categories                                  ║
║   • Dark-themed mobile UI                                         ║
║                                                                   ║
║   What you need:                                                  ║
║   • A computer (Windows/Mac/Linux)                                ║
║   • Internet (only during build — app runs offline forever)       ║
║   • An Android phone                                              ║
║   • ~6 hours patience (mostly waiting for downloads)              ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
```

---

## PHASE 0: Prerequisites (15 minutes)

### Step 0.1 — Install Python

```bash
# Check if Python is installed
python3 --version
# Need 3.8 or higher

# If not installed:
# Windows: Download from https://www.python.org/downloads/
#          ✅ CHECK "Add Python to PATH" during install
#
# Mac:     brew install python3
#
# Linux:   sudo apt install python3 python3-pip python3-venv
```

### Step 0.2 — Install Git

```bash
# Check if Git is installed
git --version

# If not installed:
# Windows: Download from https://git-scm.com/downloads
# Mac:     brew install git
# Linux:   sudo apt install git
```

### Step 0.3 — Get a Free TMDb API Key

```
This gives you access to download movie data from TMDb
(The Movie Database) — the largest free movie database.

1. Go to: https://www.themoviedb.org/signup
2. Create a free account (email + password)
3. Verify your email
4. Go to: https://www.themoviedb.org/settings/api
5. Click "Request an API Key"
6. Choose "Developer"
7. Fill the form:
   - Type of Use: Personal
   - Application Name: EmotionPicture
   - Application URL: https://github.com/yourusername/emotionpicture
   - Application Summary: "Personal movie recommendation app"
8. Accept terms
9. Copy your "API Key (v3 auth)" — it looks like:
   a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6

⚠️  SAVE THIS KEY — you'll need it in Step 2.2
```

---

## PHASE 1: Set Up the Project (10 minutes)

### Step 1.1 — Create Project Folder

```bash
# Create the project directory
mkdir emotionpicture
cd emotionpicture

# Initialize git repository
git init
```

### Step 1.2 — Create Project Structure

```bash
# Your folder should look like this after all files are added:
#
# emotionpicture/
# ├── main.py                  ← App code (Kivy UI + AI engine)
# ├── database.py              ← 25 vibes + 220 hardcoded movies
# ├── build_full_database.py   ← Downloads 350K+ movies from TMDb
# ├── buildozer.spec           ← Android build configuration
# ├── requirements.txt         ← Python dependencies
# ├── README.md                ← Project documentation
# └── .gitignore               ← Files to exclude from git
```

### Step 1.3 — Create `.gitignore`

```bash
# Create .gitignore to keep your repo clean
cat > .gitignore << 'EOF'
# Build artifacts
build_data/
bin/
.buildozer/
__pycache__/
*.pyc
.vibecache/

# Large database (users build their own)
movies.db

# Virtual environment
venv/
.venv/

# API keys (never commit these!)
.env
secrets.txt

# OS files
.DS_Store
Thumbs.db

# IDE
.vscode/
.idea/
*.swp
EOF
```

### Step 1.4 — Create `requirements.txt`

```bash
cat > requirements.txt << 'EOF'
# For building the movie database (Phase 2)
requests>=2.28.0

# For building the APK (Phase 3)
buildozer>=1.5.0
cython>=0.29.0

# For testing on desktop (optional)
kivy>=2.2.0
EOF
```

### Step 1.5 — Create All Source Files

```
Now create these 4 files by copying the code from the
previous responses:

FILE 1: database.py
  → Copy from the FIRST response (the original app code)
  → Contains: VIBES dictionary, MOVIES list, QUIZ_QUESTIONS

FILE 2: main.py
  → Copy the UPDATED main.py from the previous response
  → Contains: Kivy UI + SQLite/Hardcoded dual data source

FILE 3: build_full_database.py
  → Copy from the previous response
  → Contains: TMDb downloader + classifier + SQLite builder

FILE 4: buildozer.spec
  → Copy from the previous response
  → Contains: Android build configuration
```

### Step 1.6 — Verify Your Files

```bash
# Check all files are present
ls -la

# You should see:
# -rw-r--r--  main.py                (~25 KB)
# -rw-r--r--  database.py            (~45 KB)
# -rw-r--r--  build_full_database.py (~15 KB)
# -rw-r--r--  buildozer.spec         (~1 KB)
# -rw-r--r--  requirements.txt       (~200 B)
# -rw-r--r--  .gitignore             (~300 B)

# Quick syntax check — make sure no errors
python3 -c "import database; print(f'✅ {len(database.VIBES)} vibes, {len(database.MOVIES)} movies loaded')"

# Expected output:
# ✅ 25 vibes, 220 movies loaded
```

---

## PHASE 2: Build the Full Movie Database (4-6 hours)

```
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║   ⚠️  THIS PHASE IS OPTIONAL                                  ║
║                                                               ║
║   If you SKIP this phase:                                     ║
║   • App works with 220 built-in movies                       ║
║   • APK size: ~15 MB                                          ║
║   • Jump directly to PHASE 3                                  ║
║                                                               ║
║   If you DO this phase:                                       ║
║   • App has 350,000+ movies from every country                ║
║   • APK size: ~450 MB                                         ║
║   • Takes 4-6 hours (but you can stop and resume anytime)     ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
```

### Step 2.1 — Install Download Dependencies

```bash
pip3 install requests
```

### Step 2.2 — Add Your API Key

```bash
# Open build_full_database.py in any text editor
# Find this line near the top (around line 28):

TMDB_API_KEY = ""

# Replace with your key:

TMDB_API_KEY = "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6"

# ⚠️  Use YOUR actual key from Step 0.3
# ⚠️  Keep the quotes around it
```

### Step 2.3 — Choose Database Size

```bash
# Open build_full_database.py
# Find MIN_VOTES around line 33
# Change it based on how many movies you want:

# OPTION A: Everything (recommended)
MIN_VOTES = 5        # ~350,000 movies | ~450 MB | ~5 hours

# OPTION B: Popular movies
MIN_VOTES = 50       # ~80,000 movies  | ~100 MB | ~2 hours

# OPTION C: Well-known movies only
MIN_VOTES = 100      # ~45,000 movies  | ~60 MB  | ~1 hour

# OPTION D: Famous movies only
MIN_VOTES = 500      # ~12,000 movies  | ~20 MB  | ~30 mins
```

### Step 2.4 — Run the Database Builder

```bash
python3 build_full_database.py
```

### Step 2.5 — What to Expect While It Runs

```
═══════════════════════════════════════════════════════════════
  🎬 VibeMatch Full Database Builder
═══════════════════════════════════════════════════════════════

─────────────────────────────────────────────────────────────
📥 STEP 1/4: Downloading ALL movies from TMDb...
   Years: 1900-2025
   Min votes: 5
   (This takes 1-3 hours. Safe to stop & restart.)
─────────────────────────────────────────────────────────────

  1902: downloaded — total so far: 3 movies
  1903: downloaded — total so far: 5 movies
  ...
  1970: downloaded — total so far: 8,234 movies
  ...
  2000: downloaded — total so far: 89,421 movies
  ...
  2024: downloaded — total so far: 312,847 movies

  ✅ Movies: 312,847

─────────────────────────────────────────────────────────────
📥 STEP 2/4: Downloading ALL TV series from TMDb...
─────────────────────────────────────────────────────────────

  ...downloading...
  ✅ Series: 78,234

─────────────────────────────────────────────────────────────
🧠 STEP 3/4: Classifying every entry into vibes...
   Using TF-IDF text analysis against 25 vibe profiles
─────────────────────────────────────────────────────────────

  Classified: 50,000/391,081 (12.8%) — ~45 min remaining
  Classified: 100,000/391,081 (25.6%) — ~38 min remaining
  ...
  ✅ Classified: 391,081 entries

─────────────────────────────────────────────────────────────
🗃️  STEP 4/4: Building SQLite database...
─────────────────────────────────────────────────────────────

  Inserted: 100,000
  Inserted: 200,000
  Inserted: 300,000
  Building full-text search index...
  Building database indices...
  Optimizing database...

═════════════════════════════════════════════════════════════
  ✅ DATABASE BUILD COMPLETE!
═════════════════════════════════════════════════════════════
  Movies:      312,847
  TV Series:   78,234
  Languages:   187
  Year range:  1902 — 2025
  Database:    movies.db (423.7 MB)
  Build time:  4h 23m
═════════════════════════════════════════════════════════════
```

### Step 2.6 — Stopping and Resuming

```bash
# The download is FULLY RESUMABLE
# You can press Ctrl+C at any time to stop

# When you run the script again, it picks up where it left off:
python3 build_full_database.py

# Output:
# Resuming: 156,234 already downloaded
# 2015: downloaded — total so far: 156,300 movies
# ...continues from where it stopped...
```

### Step 2.7 — Verify the Database

```bash
# Check the database was created
ls -lh movies.db

# Expected output (size depends on MIN_VOTES setting):
# -rw-r--r--  1 user  staff  424M  movies.db

# Quick verification
python3 -c "
import sqlite3
db = sqlite3.connect('movies.db')
c = db.cursor()
c.execute('SELECT COUNT(*) FROM media WHERE type=\"movie\"')
movies = c.fetchone()[0]
c.execute('SELECT COUNT(*) FROM media WHERE type=\"series\"')
series = c.fetchone()[0]
c.execute('SELECT COUNT(DISTINCT original_language) FROM media')
langs = c.fetchone()[0]
print(f'✅ Database verified:')
print(f'   {movies:,} movies')
print(f'   {series:,} TV series')
print(f'   {langs} languages')
db.close()
"

# Expected output:
# ✅ Database verified:
#    312,847 movies
#    78,234 TV series
#    187 languages
```

---

## PHASE 3: Test on Your Computer (5 minutes)

```
Before building the APK, test everything works on your computer.
This catches errors BEFORE the 30-minute APK build.
```

### Step 3.1 — Install Kivy for Desktop Testing

```bash
pip3 install kivy
```

### Step 3.2 — Run the App on Your Computer

```bash
python3 main.py

# A window opens showing the app exactly as it will
# appear on your phone.
#
# TEST THESE FEATURES:
# ✅ "Describe Your Mood" — type something, hit Find Movies
# ✅ "Browse 25 Vibes" — tap any vibe, see movies
# ✅ "Take Mood Quiz" — answer all 6 questions
# ✅ "Find Similar Movie" — type "inception"
# ✅ "Surprise Me!" — get random vibe + movies
# ✅ "Search Database" — search "comedy" or "korean"
# ✅ Back button works on every screen
#
# The bottom of home screen shows:
#   "312,847 movies & 78,234 series | SQLite | 100% offline"
#   (or "186 movies & 28 series | Built-in" if no movies.db)
```

### Step 3.3 — What It Looks Like on Desktop

```
┌──────────────────────────────────┐
│                                  │
│          VibeMatch               │
│                                  │
│    Tell me how you feel.         │
│    I'll tell you what to watch.  │
│                                  │
│   ┌──────────────────────────┐   │
│   │   Describe Your Mood     │   │
│   └──────────────────────────┘   │
│   ┌──────────────────────────┐   │
│   │   Browse 25 Vibes        │   │
│   └──────────────────────────┘   │
│   ┌──────────────────────────┐   │
│   │   Take Mood Quiz         │   │
│   └──────────────────────────┘   │
│   ┌──────────────────────────┐   │
│   │   Find Similar Movie     │   │
│   └──────────────────────────┘   │
│   ┌──────────────────────────┐   │
│   │   Surprise Me!           │   │
│   └──────────────────────────┘   │
│   ┌──────────────────────────┐   │
│   │   Search Database        │   │
│   └──────────────────────────┘   │
│                                  │
│  312,847 movies | SQLite | 100%  │
│  offline                         │
└──────────────────────────────────┘
```

### Step 3.4 — Fix Common Issues

```bash
# ERROR: "ModuleNotFoundError: No module named 'database'"
# FIX: Make sure database.py is in the same folder as main.py
ls database.py main.py

# ERROR: "database.py has syntax error"
# FIX: Make sure you copied the COMPLETE file from the first response
# The file should be ~45 KB and end with:
#   def get_movies_by_title(title):
#       ...

# ERROR: Window doesn't open
# FIX: Install Kivy properly
pip3 install "kivy[base]"

# ERROR: movies.db not detected
# FIX: Make sure movies.db is in the same folder
ls -la movies.db
# If missing, rerun: python3 build_full_database.py
```

---

## PHASE 4: Build the Android APK

```
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║   You have THREE options for building the APK:                ║
║                                                               ║
║   OPTION A: Linux / WSL (best, most reliable)                 ║
║   OPTION B: Google Colab (no setup needed)                    ║
║   OPTION C: GitHub Actions (fully automated)                  ║
║                                                               ║
║   Pick ONE option below.                                      ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
```

### OPTION A: Build on Linux / WSL

```
Use this if you have Linux or Windows with WSL installed.
WSL = Windows Subsystem for Linux (free, built into Windows 10/11)
```

#### Step A.1 — Install WSL (Windows only)

```powershell
# Run in Windows PowerShell as Administrator:
wsl --install

# Restart your computer
# Ubuntu will install automatically
# Set a username and password when prompted

# Open Ubuntu from Start Menu
```

#### Step A.2 — Install System Dependencies

```bash
# Run inside Linux / WSL terminal:

sudo apt update && sudo apt upgrade -y

sudo apt install -y \
    python3-pip \
    python3-venv \
    build-essential \
    git \
    zip \
    unzip \
    openjdk-17-jdk \
    autoconf \
    libtool \
    pkg-config \
    zlib1g-dev \
    libncurses5-dev \
    libncursesw5-dev \
    cmake \
    libffi-dev \
    libssl-dev \
    automake
```

#### Step A.3 — Install Buildozer

```bash
pip3 install --upgrade buildozer cython virtualenv
```

#### Step A.4 — Copy Your Project Files

```bash
# If using WSL, your Windows files are at /mnt/c/Users/YourName/
# Copy your project folder:

cp -r /mnt/c/Users/YourName/emotionpicture ~/emotionpicture
cd ~/emotionpicture

# Verify files are present
ls -la
# Should see: main.py  database.py  buildozer.spec  movies.db
```

#### Step A.5 — Build the APK

```bash
cd ~/emotionpicture

# First build takes 20-40 minutes
# (Downloads Android SDK, NDK, and all build tools automatically)
# Subsequent builds take 2-5 minutes

buildozer android debug

# ═══════════════════════════════════════════════
# EXPECTED OUTPUT (abbreviated):
# ═══════════════════════════════════════════════
# Downloading Android SDK...
# Downloading Android NDK...
# Compiling Python for Android...
# ...lots of build output...
# # APK build successful!
# # APK located at:
# bin/vibematch-1.0.0-arm64-v8a-debug.apk
```

#### Step A.6 — Find Your APK

```bash
ls -lh bin/*.apk

# Output:
# -rw-r--r-- 1 user user 452M vibematch-1.0.0-arm64-v8a-debug.apk
#                         ^^^
#                    With full database (~450 MB)
#              or    Without database (~15 MB)
```

#### Step A.7 — Transfer to Phone

```bash
# OPTION 1: USB cable (if adb is available)
adb install bin/vibematch-1.0.0-arm64-v8a-debug.apk

# OPTION 2: Copy APK file to phone
# If using WSL, copy to Windows first:
cp bin/*.apk /mnt/c/Users/YourName/Desktop/

# Then transfer via:
# • USB cable (drag to phone storage)
# • Email to yourself
# • Google Drive / OneDrive
# • Bluetooth
# • Any file sharing method
```

---

### OPTION B: Build on Google Colab (No Linux Needed)

```
Use this if you don't have Linux and don't want to install WSL.
Google Colab gives you a free Linux machine in your browser.
```

#### Step B.1 — Open Google Colab

```
1. Go to: https://colab.research.google.com
2. Sign in with your Google account
3. Click: File → New Notebook
4. Name it: "EmotionPicture APK Builder"
```

#### Step B.2 — Upload Your Files

```python
# ═══════════════════════════════════════════════
# CELL 1: Upload project files
# ═══════════════════════════════════════════════

from google.colab import files
import os

os.makedirs('/content/emotionpicture', exist_ok=True)
os.chdir('/content/emotionpicture')

print("Upload these files one by one:")
print("  1. main.py")
print("  2. database.py")
print("  3. buildozer.spec")
print("  4. movies.db (OPTIONAL — skip for 15 MB APK)")
print()
print("Click 'Choose Files' below ↓")

uploaded = files.upload()
for name in uploaded:
    print(f"  ✅ {name} uploaded ({len(uploaded[name]):,} bytes)")
```

#### Step B.3 — Install Build Tools

```python
# ═══════════════════════════════════════════════
# CELL 2: Install everything needed (5 minutes)
# ═══════════════════════════════════════════════

%%bash
pip install buildozer cython 2>&1 | tail -3

sudo apt-get update -qq 2>&1 | tail -1
sudo apt-get install -y -qq \
    python3-pip build-essential git zip unzip \
    openjdk-17-jdk autoconf libtool pkg-config \
    zlib1g-dev libncurses5-dev libncursesw5-dev \
    cmake libffi-dev libssl-dev automake 2>&1 | tail -3

echo ""
echo "✅ All dependencies installed!"
```

#### Step B.4 — Build the APK

```python
# ═══════════════════════════════════════════════
# CELL 3: Build APK (20-40 minutes first time)
# ═══════════════════════════════════════════════

%%bash
cd /content/emotionpicture

# Verify files
echo "Files in project:"
ls -lh *.py *.spec *.db 2>/dev/null
echo ""

# Build
echo "Starting APK build... (this takes 20-40 minutes)"
echo "Go grab a coffee ☕"
echo ""

buildozer android debug 2>&1 | tail -20

echo ""
echo "════════════════════════════════════════"
if ls bin/*.apk 1>/dev/null 2>&1; then
    echo "✅ BUILD SUCCESSFUL!"
    ls -lh bin/*.apk
else
    echo "❌ Build failed. Check output above."
fi
echo "════════════════════════════════════════"
```

#### Step B.5 — Download the APK to Your Computer

```python
# ═══════════════════════════════════════════════
# CELL 4: Download the APK
# ═══════════════════════════════════════════════

import glob
from google.colab import files

apk_files = glob.glob('/content/emotionpicture/bin/*.apk')
if apk_files:
    apk = apk_files[0]
    size_mb = os.path.getsize(apk) / (1024 * 1024)
    print(f"📦 Downloading: {os.path.basename(apk)} ({size_mb:.1f} MB)")
    print(f"   Transfer this file to your phone and install it.")
    files.download(apk)
else:
    print("❌ No APK found. Re-run Cell 3.")
```

---

### OPTION C: GitHub Actions (Fully Automated)

```
Use this if you want the APK built automatically every time
you push code to GitHub. Zero local setup needed.
```

#### Step C.1 — Push Code to GitHub

```bash
# In your project folder:
cd emotionpicture

# Create GitHub repository first at:
# https://github.com/new
# Name: emotionpicture
# Don't initialize with README (we'll push our own)

git add .
git commit -m "Initial commit: EmotionPicture v1.0"
git branch -M main
git remote add origin https://github.com/YOURUSERNAME/emotionpicture.git
git push -u origin main
```

#### Step C.2 — Create Workflow File

```bash
mkdir -p .github/workflows
```

Create `.github/workflows/build-apk.yml`:

```yaml
name: Build Android APK

on:
  push:
    branches: [ main ]
  workflow_dispatch:  # Allows manual trigger

jobs:
  build:
    runs-on: ubuntu-latest
    timeout-minutes: 60

    steps:
    - name: Checkout code
      uses: actions/checkout@v4

    - name: Set up Python
      uses: actions/setup-python@v5
      with:
        python-version: '3.11'

    - name: Install system dependencies
      run: |
        sudo apt-get update
        sudo apt-get install -y \
          build-essential git zip unzip \
          openjdk-17-jdk autoconf libtool \
          pkg-config zlib1g-dev cmake \
          libffi-dev libssl-dev automake \
          libncurses5-dev libncursesw5-dev

    - name: Install buildozer
      run: pip install buildozer cython

    - name: Build APK
      run: buildozer android debug

    - name: Upload APK
      uses: actions/upload-artifact@v4
      with:
        name: emotionpicture-apk
        path: bin/*.apk
        retention-days: 30
```

#### Step C.3 — Push and Wait

```bash
git add .github/
git commit -m "Add GitHub Actions APK build"
git push

# Now go to:
# https://github.com/YOURUSERNAME/emotionpicture/actions
#
# You'll see the build running.
# Wait 30-40 minutes.
# When it's done (green checkmark):
#   Click the build → Scroll down → "Artifacts"
#   → Download "emotionpicture-apk"
#   → Unzip → you have the .apk file
```

---

## PHASE 5: Install on Your Phone (2 minutes)

### Step 5.1 — Transfer APK to Phone

```
Pick any method:

• USB cable — connect phone, copy .apk to Downloads folder
• Email — send .apk as attachment, open on phone
• Google Drive — upload .apk, download on phone
• Bluetooth — send from computer to phone
• ADB — adb install emotionpicture.apk (if set up)
```

### Step 5.2 — Enable Unknown Sources

```
Before Android lets you install the APK:

Android 8+:
  When you tap the APK, Android will ask:
  "Allow installing from this source?"
  → Tap "Settings" → Toggle ON → Go back → Install

Older Android:
  Settings → Security → Enable "Unknown Sources"
```

### Step 5.3 — Install the APK

```
1. Open your file manager on the phone
2. Navigate to where you put the .apk file
3. Tap the .apk file
4. Tap "Install"
5. Wait for installation (may take 10-30 seconds for large APK)
6. Tap "Open"

🎉 EmotionPicture is now installed!
```

### Step 5.4 — First Launch

```
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║  When you open the app for the first time:                ║
║                                                           ║
║  1. It loads instantly (no setup needed)                  ║
║  2. Home screen shows the movie count at the bottom:      ║
║                                                           ║
║     With movies.db:                                       ║
║     "312,847 movies & 78,234 series | SQLite | offline"   ║
║                                                           ║
║     Without movies.db:                                    ║
║     "186 movies & 28 series | Built-in | offline"         ║
║                                                           ║
║  3. Turn off WiFi and cellular data                       ║
║     → App works identically                              ║
║     → It's 100% offline forever                           ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
```

---

## PHASE 6: Push to GitHub (5 minutes)

### Step 6.1 — Create README.md

```bash
cat > README.md << 'READMEEOF'
# 🎬 EmotionPicture

> Motion pictures, picked by emotion.

AI-powered movie and series recommendation app that matches
your emotional state to the perfect thing to watch. Runs 100%
offline on Android.

## Features

- 💭 **Describe Your Mood** — Type how you feel in plain English,
  AI matches you to movies
- 🎨 **25 Emotional Vibes** — Browse curated feeling categories
  like "3AM Solitude" and "Cathartic Ugly Cry"
- 📋 **Mood Quiz** — 6 questions to decode your current vibe
- 🎬 **Find Similar** — Enter a movie, get similar emotional matches
- 🎲 **Surprise Me** — Random vibe + recommendations
- 🔍 **Search** — Full-text search across all movies
- 📴 **100% Offline** — No internet needed after installation

## The 25 Vibes

| Vibe | Feeling | Examples |
|------|---------|----------|
| 🍺🤪 Raunchy Fun | Carefree crude laughs | American Pie, Superbad |
| 🪞💬 Painfully Real | Authentic human stories | 500 Days of Summer |
| 🏎️🔥 Adrenaline Epic | Heart-pounding action | Mad Max, Hunger Games |
| 🌧️💔 Beautiful Ache | Gorgeous melancholy | Lost in Translation, Her |
| ☕🧸 Warm Hug Cinema | Comfort and warmth | Notting Hill, About Time |
| 🌑🔪 Dark & Unrelenting | Raw intense cinema | Nightcrawler, Drive |
| 🧠🌀 Reality Glitch | Mind-bending puzzles | Inception, The Matrix |
| 🎪✨ Charmingly Weird | Quirky indie vibes | Grand Budapest Hotel |
| 😭🫂 Cathartic Ugly Cry | Emotional release | Good Will Hunting |
| 👁️🕳️ Creeping Dread | Atmospheric horror | Hereditary, Midsommar |
| 🌪️🤯 Unhinged Chaos | Creative anarchy | Everything Everywhere |
| 🌃🚬 3AM Solitude | Urban loneliness | Taxi Driver, Blade Runner |
| 🌅🛹 Golden Hour Nostalgia | Coming-of-age warmth | Stand By Me |
| 🎩💎 Smooth Criminal Cool | Stylish heist/crime | Pulp Fiction |
| 🥀💌 Love That Leaves a Mark | Bittersweet romance | Before Sunrise |
| 🦋🌙 Fever Dream Beautiful | Surreal dreamlike | Pan's Labyrinth |
| ✊🔥 Burn the System | Anti-establishment | V for Vendetta |
| 🏔️🗺️ Horizon Calling | Wanderlust adventure | Into the Wild |
| 🎭🕸️ Mind Games | Psychological thriller | Gone Girl |
| 🥊🏆 Heart of a Fighter | Underdog triumph | Rocky, Whiplash |
| 📱💅 Peak Teen Energy | Iconic teen movies | Mean Girls, Clueless |
| 🏠❤️ Found Family | Misfits becoming family | Guardians of Galaxy |
| 🎵🎸 Life's a Soundtrack | Music-driven stories | Sing Street |
| 🌌🔭 Cosmic Wonder | Philosophical sci-fi | Interstellar, Arrival |
| 💥🍿 Brain-Off Spectacle | Pure popcorn fun | Pacific Rim |

## Tech Stack

- **Language:** Python
- **UI Framework:** Kivy (cross-platform)
- **AI Engine:** Pure Python TF-IDF with cosine similarity
- **Database:** SQLite (350K+ movies) or built-in (220 movies)
- **Movie Data:** TMDb (The Movie Database)
- **Build Tool:** Buildozer (Python → APK)

## Build Your Own

### Quick Build (220 movies, 15 MB APK)

```bash
pip install buildozer cython
buildozer android debug
```

### Full Build (350K+ movies, 450 MB APK)

```bash
# 1. Get free API key from https://www.themoviedb.org/settings/api
# 2. Set key in build_full_database.py
# 3. Run builder (4-6 hours, resumable)
pip install requests
python build_full_database.py

# 4. Build APK
pip install buildozer cython
buildozer android debug
```

## License

MIT License — do whatever you want with it.

## Credits

- Movie data from [TMDb](https://www.themoviedb.org/)
- Built with [Kivy](https://kivy.org/) and [Buildozer](https://buildozer.readthedocs.io/)
READMEEOF
```

### Step 6.2 — Commit and Push Everything

```bash
cd emotionpicture

# Stage all files
git add .

# Commit
git commit -m "EmotionPicture v1.0 — AI movie recommendation app

Features:
- 25 emotional vibe categories
- Pure Python TF-IDF mood matching engine
- 350K+ movies from TMDb (optional full database)
- 6-question mood quiz
- Find similar movies
- Full-text search
- 100% offline Android app
- Dark-themed Kivy UI"

# Push to GitHub
git push origin main
```

### Step 6.3 — Verify on GitHub

```
Go to: https://github.com/YOURUSERNAME/emotionpicture

You should see:
  ├── .github/workflows/build-apk.yml
  ├── .gitignore
  ├── README.md
  ├── build_full_database.py
  ├── buildozer.spec
  ├── database.py
  ├── main.py
  └── requirements.txt

The README renders with the full table of vibes,
build instructions, and feature list.
```

---

## Quick Reference Card

```
╔═══════════════════════════════════════════════════════════════════╗
║                    QUICK REFERENCE                                ║
╠═══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  Test on computer:                                                ║
║    pip install kivy                                               ║
║    python3 main.py                                                ║
║                                                                   ║
║  Build database:                                                  ║
║    pip install requests                                           ║
║    # Set TMDB_API_KEY in build_full_database.py                   ║
║    python3 build_full_database.py                                 ║
║                                                                   ║
║  Build APK:                                                       ║
║    pip install buildozer cython                                   ║
║    buildozer android debug                                        ║
║                                                                   ║
║  Find APK:                                                        ║
║    ls bin/*.apk                                                   ║
║                                                                   ║
║  Install on phone:                                                ║
║    Transfer .apk → Tap → Install → Open                          ║
║                                                                   ║
║  Resume broken download:                                          ║
║    python3 build_full_database.py  (auto-resumes)                 ║
║                                                                   ║
║  Rebuild after code changes:                                      ║
║    buildozer android debug  (2-5 minutes)                         ║
║                                                                   ║
║  Clean build (if something breaks):                               ║
║    buildozer android clean                                        ║
║    buildozer android debug                                        ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
```

---

## Troubleshooting

```
╔═══════════════════════════════════════════════════════════════════╗
║  COMMON PROBLEMS & FIXES                                         ║
╠═══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  PROBLEM: "buildozer: command not found"                          ║
║  FIX:     pip install buildozer                                   ║
║           Make sure ~/.local/bin is in your PATH:                 ║
║           export PATH=$PATH:~/.local/bin                          ║
║                                                                   ║
║  PROBLEM: Build fails with Java errors                           ║
║  FIX:     sudo apt install openjdk-17-jdk                        ║
║           export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64    ║
║                                                                   ║
║  PROBLEM: "SDK license not accepted"                              ║
║  FIX:     Already handled in buildozer.spec:                     ║
║           android.accept_sdk_license = True                       ║
║                                                                   ║
║  PROBLEM: APK installs but crashes immediately                    ║
║  FIX:     Test on desktop first: python3 main.py                 ║
║           If desktop works, try: buildozer android clean          ║
║           Then rebuild: buildozer android debug                   ║
║                                                                   ║
║  PROBLEM: movies.db not included in APK                           ║
║  FIX:     Make sure buildozer.spec has:                           ║
║           source.include_exts = py,png,jpg,kv,atlas,json,db      ║
║           source.include_patterns = movies.db                     ║
║                                                                   ║
║  PROBLEM: APK too large for email/Bluetooth                       ║
║  FIX:     Use Google Drive, USB cable, or reduce database:       ║
║           Set MIN_VOTES = 100 in build_full_database.py          ║
║           Rebuild database, then rebuild APK                      ║
║                                                                   ║
║  PROBLEM: TMDb download is too slow                               ║
║  FIX:     Set MIN_VOTES = 100 for faster download (~45K movies)  ║
║           Or MIN_VOTES = 500 for fastest (~12K movies)            ║
║           You can always rebuild with more movies later           ║
║                                                                   ║
║  PROBLEM: build_full_database.py gives "401 Unauthorized"        ║
║  FIX:     Your API key is wrong. Double-check it at:             ║
║           https://www.themoviedb.org/settings/api                 ║
║           Make sure quotes are around the key in the file         ║
║                                                                   ║
║  PROBLEM: "No space left on device" during build                  ║
║  FIX:     Buildozer needs ~5 GB free space for SDK/NDK            ║
║           Free up space or use Google Colab instead               ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
```vies.