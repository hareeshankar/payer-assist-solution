# 🚀 Quick Start Guide

## Run the Demo in 3 Steps

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the Application
```bash
streamlit run app.py
```

### 3. Access the Application
Open your browser to: `http://localhost:8501`

---

## 5-Minute Demo Flow

### Step 1: Check Eligibility (1 min)
1. Click **🔍 Eligibility Check** in sidebar
2. Enter: `M123456`
3. Click **Check Eligibility**
4. Review coverage and benefits

### Step 2: Approved Prior Auth (1 min)
1. Click **📋 Prior Authorization** in sidebar
2. Enter: `PA-2024-12345`
3. Click **Check Status**
4. Show approved authorization details

### Step 3: Denied Prior Auth + Appeal (2 min)
1. Still in **Prior Authorization**
2. Enter: `PA-2024-67890`
3. Click **Check Status**
4. Click **📝 Generate Appeal Letter**
5. Download the letter

### Step 4: Claim Denial Analysis (1 min)
1. Click **⚠️ Claim Denial Resolution** in sidebar
2. Enter: `CLM-2024-88901`
3. Click **Analyze Claim**
4. Review denial analysis and resolution steps

---

## Test Data Cheat Sheet

### Members
- `M123456` - John Doe (PPO Gold) ✅
- `M789012` - Jane Smith (HMO Silver) ✅
- `M345678` - Robert Johnson (EPO Platinum) ✅

### Prior Auths
- `PA-2024-12345` - Approved ✅
- `PA-2024-67890` - Denied ❌
- `PA-2024-11111` - Pending ⏳

### Claims
- `CLM-2024-88901` - Denied (Non-covered) ❌
- `CLM-2024-77802` - Partially Denied (Duplicate) ⚠️
- `CLM-2024-66703` - Denied (Missing PA) ❌
- `CLM-2024-55604` - Paid ✅

---

## Key Features to Highlight

✅ **Real-time processing** - < 30 second response time
✅ **AI-powered agents** - Autonomous workflow execution
✅ **Document automation** - Professional letters in seconds
✅ **Intelligent analysis** - Denial codes, resolution steps
✅ **Multi-module integration** - Unified platform

---

## Need More Details?

See [DEMO_GUIDE.md](DEMO_GUIDE.md) for comprehensive demo scenarios and scripts.
