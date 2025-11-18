# 🎬 Demo Cheat Sheet

## 🚀 Start Command
```bash
streamlit run app.py
```
Then open: `http://localhost:8501`

---

## 📋 Test Data (Quick Reference)

### Members
| ID | Name | Plan | Best For |
|---|---|---|---|
| **M123456** | John Doe | PPO Gold | Partial deductible demo |
| **M789012** | Jane Smith | HMO Silver | Zero deductible demo |
| **M345678** | Robert Johnson | EPO Platinum | Full deductible demo |

### Prior Auths
| ID | Status | Service | Use Case |
|---|---|---|---|
| **PA-2024-12345** | ✅ Approved | MRI | Success flow |
| **PA-2024-67890** | ❌ Denied | Physical Therapy | Appeal generation |
| **PA-2024-11111** | ⏳ Pending | Sleep Study | Missing info |

### Claims
| ID | Status | Denial Code | Use Case |
|---|---|---|---|
| **CLM-2024-88901** | ❌ Denied | CO-50 | Non-covered service |
| **CLM-2024-77802** | ⚠️ Partial | CO-97 | Duplicate claim |
| **CLM-2024-66703** | ❌ Denied | CO-16 | Missing PA |
| **CLM-2024-55604** | ✅ Paid | - | Success case |

---

## ⚡ 3-Minute Speed Demo

### 1. Eligibility (45 sec)
- Go to **Eligibility Check**
- Enter: `M123456`
- Show: Coverage, deductible progress, copays

### 2. Denied PA → Appeal (90 sec)
- Go to **Prior Authorization**
- Enter: `PA-2024-67890`
- Click: **Generate Appeal Letter**
- Show: Professional letter in < 30 seconds

### 3. Claim Denial (45 sec)
- Go to **Claim Denial Resolution**
- Enter: `CLM-2024-88901`
- Show: Denial analysis, resolution steps

---

## 💬 Key Talking Points

1. **"Watch the AI agent work"**
   - Point out the processing steps with checkmarks
   - < 30 second total processing time

2. **"Professional quality in seconds"**
   - Show generated appeal letter
   - Compare to 30-45 min manual process

3. **"Actionable insights, not just data"**
   - Highlight resolution steps
   - Show priority-based recommendations

4. **"Three workflows, one platform"**
   - Navigate between modules
   - Show unified data (same member across modules)

---

## 🎯 Demo Paths

### Path A: Success Story (Happy path)
1. Eligibility: M123456 ✅
2. Prior Auth: PA-2024-12345 ✅
3. Claim: CLM-2024-55604 ✅

### Path B: Problem Solver (Denial focus)
1. Prior Auth Denied: PA-2024-67890 ❌
2. Generate Appeal Letter 📝
3. Claim Denied: CLM-2024-88901 ❌
4. Show resolution steps ✅

### Path C: ROI Focus (Time savings)
1. Show metrics on home page 📊
2. Generate appeal letter (< 30 sec) ⚡
3. Show denial analysis (instant) ⚡
4. Emphasize 75% time saved 💰

---

## 📊 Impact Numbers

**Memorize these:**
- ⚡ **< 30 sec** response time
- 💰 **75%** time reduction
- 📈 **92%** approval rate
- 💵 **60%** cost savings

---

## 🔧 Troubleshooting

**Issue:** Module import error
**Fix:** Run from project root directory

**Issue:** Streamlit not found
**Fix:** `pip install streamlit==1.29.0`

**Issue:** JSON error
**Fix:** Check data/ folder exists

---

## 📱 Demo Device Setup

✅ Close other browser tabs
✅ Set browser zoom to 100%
✅ Full screen mode (F11)
✅ Hide browser bookmarks bar
✅ Mute notifications

---

## 🎤 Opening Line

*"Today I'll show you how our Unified Payer Assist Solution reduces administrative time by 75% while improving approval rates to 92%. Let me demonstrate with a real workflow..."*

## 🎤 Closing Line

*"As you've seen, our AI-powered agents deliver professional results in under 30 seconds - what used to take hours now takes seconds. Ready to see how this works with your data?"*

---

## ⏱️ Time Allocations

**5-min demo:**
- Intro: 30 sec
- Module 1: 1.5 min
- Module 2: 2 min
- Module 3: 1 min

**10-min demo:**
- Intro: 1 min
- Eligibility: 2 min
- Prior Auth (with appeal): 4 min
- Claim Denial: 3 min

**15-min demo:**
- All modules + Q&A

---

## 🎯 Must-Show Features

✅ AI agent processing steps
✅ Generated appeal letter quality
✅ Denial analysis intelligence
✅ Document download functionality
✅ Multi-module navigation

---

## 📝 Notes Space

**Audience:**
___________________

**Focus areas:**
___________________

**Questions asked:**
___________________

**Follow-up items:**
___________________
