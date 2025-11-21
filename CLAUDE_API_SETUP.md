# 🤖 Claude API Integration Guide

## Overview

The Unified Payer Assist Solution now includes **Claude API integration** for:
1. **AI-Enhanced Appeal Letters** - Dynamic, personalized appeal generation
2. **Intelligent Chat Assistant** - Context-aware Q&A across all modules

## ✨ New Features

### 1. AI-Enhanced Appeal Letter Generation
- **Prior Authorization Appeals** - Professionally crafted letters with clinical justification
- **Claim Denial Appeals** - Comprehensive appeals addressing specific denial reasons
- **Context-Aware** - Uses actual member, claim, and policy data
- **Template Fallback** - Works without API key (uses built-in templates)

### 2. Chat Assistant
- **Available on all pages** - Eligibility, Prior Auth, and Claim Denial
- **Context-Aware** - Knows about the current member/claim/PA being viewed
- **Quick Questions** - Pre-built common questions
- **Persistent History** - Maintains conversation across queries

---

## 🔑 Getting Your Claude API Key

### Step 1: Create Anthropic Account
1. Go to: **https://console.anthropic.com/**
2. Sign up or sign in
3. Verify your email

### Step 2: Generate API Key
1. Navigate to **API Keys** section
2. Click **"Create Key"**
3. Give it a name (e.g., "Payer Assist Solution")
4. Copy the API key (starts with `sk-ant-api03-...`)
5. **Save it securely** - you won't be able to see it again!

### Step 3: Add Credits (if needed)
- New accounts may get free credits
- Add payment method if needed for production use
- Check pricing: https://www.anthropic.com/pricing

---

## ⚙️ Configuration

### Option 1: Local Development

Create `.streamlit/secrets.toml`:

```toml
ANTHROPIC_API_KEY = "sk-ant-api03-your-actual-key-here"
```

**Important:** This file is already in `.gitignore` and won't be committed to git.

### Option 2: Streamlit Cloud Deployment

1. Go to your app on **https://share.streamlit.io**
2. Click on your app → **Settings**
3. Click **"Secrets"** in the left sidebar
4. Add the following:

```toml
ANTHROPIC_API_KEY = "sk-ant-api03-your-actual-key-here"
```

5. Click **"Save"**
6. App will automatically restart with the new secrets

### Option 3: Other Platforms (Render, Heroku, etc.)

Add environment variable:
```
ANTHROPIC_API_KEY=sk-ant-api03-your-actual-key-here
```

Then update `utils/claude_api.py` to read from environment:
```python
import os
self.api_key = os.getenv("ANTHROPIC_API_KEY") or st.secrets.get("ANTHROPIC_API_KEY", None)
```

---

## 🚀 Testing the Integration

### Test 1: Check API Status

Run the app and look for:
- ✨ **"AI-Enhanced Letter Generation Enabled"** (API configured)
- 💡 **"Using template mode. Configure Claude API..."** (No API key)

### Test 2: Generate Appeal Letter

1. Go to **Prior Authorization**
2. Enter: `PA-2024-67890` (denied PA)
3. Click **"Generate Appeal Letter"**
4. Check for:
   - Spinner: "Generating appeal letter..."
   - Result: Professional, detailed appeal letter

### Test 3: Use Chat Assistant

1. Any module (Eligibility, PA, Claim Denial)
2. Expand **"💬 AI Assistant - Ask Questions"**
3. Try asking:
   - "What does denial code CO-50 mean?"
   - "How do I appeal this decision?"
   - "What is a prior authorization?"
4. Check for intelligent, context-aware responses

---

## 📊 Usage & Costs

### API Usage

**Appeal Letters:**
- ~1,000-2,000 tokens per generation
- Cost: ~$0.01-0.02 per letter

**Chat Messages:**
- ~500-1,000 tokens per exchange
- Cost: ~$0.005-0.01 per message

### Estimated Monthly Costs

**Light Usage (Demo/POC):**
- 50 appeal letters + 100 chat messages
- **~$2-3/month**

**Medium Usage (Small Practice):**
- 200 appeal letters + 500 chat messages
- **~$8-10/month**

**Heavy Usage (Large Organization):**
- 1000+ appeal letters + 2000+ chat messages
- **~$40-50/month**

### Model Used
- **claude-3-5-sonnet-20241022** - Latest Sonnet model
- Optimal balance of quality and cost
- Can be changed in `utils/claude_api.py`

---

## 💡 Features Breakdown

### AI-Enhanced Appeal Letters

**Prior Authorization Appeals:**
```python
# Automatically includes:
- PA number and member details
- Service and diagnosis information
- Denial reason analysis
- Clinical policy compliance
- Medical necessity arguments
- Professional formatting
```

**Claim Denial Appeals:**
```python
# Automatically includes:
- Claim details and service information
- Denial code interpretation
- Root cause analysis
- Resolution steps
- Policy references
- Professional formatting
```

### Chat Assistant Features

**Context Awareness:**
- Knows current member being viewed
- Understands current PA status
- Aware of claim denial details
- Adapts responses based on module

**Quick Questions:**
- "What is a prior authorization?"
- "How do I appeal a denial?"
- "What does CO-50 denial code mean?"
- "How long does an appeal take?"

**Persistent History:**
- Maintains conversation context
- References previous questions
- Builds on prior answers

---

## 🔧 Customization

### Change AI Model

Edit `utils/claude_api.py`:

```python
# Use different Claude model
model="claude-3-opus-20240229"  # Most capable
model="claude-3-5-sonnet-20241022"  # Balanced (default)
model="claude-3-haiku-20240307"  # Fastest, cheapest
```

### Adjust Response Length

```python
# In claude_api.py
max_tokens=2000,  # Increase for longer letters
max_tokens=500,   # Decrease for shorter responses
```

### Customize System Prompts

Edit the prompts in `utils/claude_api.py`:

```python
def generate_appeal_letter(self, ...):
    prompt = f"""Your custom instructions here..."""
```

---

## 🛡️ Security Best Practices

### API Key Security

✅ **DO:**
- Store in `.streamlit/secrets.toml` (local)
- Use Streamlit Cloud secrets (deployment)
- Use environment variables (other platforms)
- Never commit to git (already in `.gitignore`)

❌ **DON'T:**
- Hardcode in source files
- Share in public repositories
- Include in screenshots/demos
- Send via email/chat

### Production Considerations

1. **Rate Limiting**
   - Implement request throttling
   - Add caching for common queries
   - Monitor API usage

2. **Error Handling**
   - Graceful fallback to templates
   - User-friendly error messages
   - Log errors for monitoring

3. **Cost Control**
   - Set up billing alerts
   - Monitor token usage
   - Implement usage quotas per user

---

## 🐛 Troubleshooting

### Issue: "Claude API error: Invalid API key"

**Fix:**
```bash
# Check your API key format
# Should start with: sk-ant-api03-

# Verify in secrets.toml:
ANTHROPIC_API_KEY = "sk-ant-api03-..."  # No extra spaces!

# Restart Streamlit:
streamlit run app.py
```

### Issue: "Using template mode" message appears

**Cause:** API key not configured

**Fix:**
1. Create `.streamlit/secrets.toml`
2. Add your API key
3. Restart app

### Issue: "Rate limit exceeded"

**Fix:**
```python
# Add retry logic in claude_api.py
import time
from anthropic import RateLimitError

try:
    message = self.client.messages.create(...)
except RateLimitError:
    time.sleep(60)  # Wait 1 minute
    message = self.client.messages.create(...)  # Retry
```

### Issue: Chat responses are slow

**Optimization:**
```python
# Use faster model for chat
model="claude-3-haiku-20240307"

# Reduce max_tokens
max_tokens=500  # Instead of 1000
```

---

## 📚 Additional Resources

**Anthropic Documentation:**
- API Docs: https://docs.anthropic.com/
- Python SDK: https://github.com/anthropics/anthropic-sdk-python
- Pricing: https://www.anthropic.com/pricing

**Streamlit Secrets:**
- Docs: https://docs.streamlit.io/streamlit-community-cloud/deploy-your-app/secrets-management

---

## ✅ Quick Setup Checklist

- [ ] Get Anthropic API key from console.anthropic.com
- [ ] Create `.streamlit/secrets.toml` file
- [ ] Add `ANTHROPIC_API_KEY = "your-key"`
- [ ] Restart Streamlit app
- [ ] Look for ✨ "AI-Enhanced" message
- [ ] Test appeal letter generation
- [ ] Test chat assistant
- [ ] Configure secrets for deployed app (if deploying)

---

## 🎯 Demo Tips

### With API Key:
1. Show the ✨ "AI-Enhanced" badge
2. Generate a real appeal letter - highlight quality
3. Use chat assistant for Q&A
4. Emphasize personalization and intelligence

### Without API Key:
1. Show it works in template mode
2. Explain that API unlocks AI features
3. Mention easy upgrade path
4. Templates are still professional quality

---

## 💰 Cost Example

**Demo Scenario:**
```
3 appeal letters generated
10 chat messages

Tokens used:
- Appeals: 3 × 1,500 = 4,500 tokens
- Chat: 10 × 500 = 5,000 tokens
- Total: 9,500 tokens

Cost: ~$0.05 (5 cents)
```

**Full Demo Session:**
```
- Show all 3 modules
- Generate 3-4 appeal letters
- Answer 15-20 chat questions

Total cost: ~$0.10-0.15 (10-15 cents)
```

---

**Ready to enable AI features? Get your API key and add it to secrets!** 🚀
