#!/bin/bash

echo "🚀 Deploying Payer Assist Solution to Streamlit Community Cloud"
echo "================================================================"
echo ""

# Check if git is initialized
if [ ! -d .git ]; then
    echo "📦 Initializing git repository..."
    git init
    git add .
    git commit -m "Initial commit: Unified Payer Assist Solution"
    echo "✅ Git repository initialized"
    echo ""
else
    echo "✅ Git repository already initialized"
    echo ""
fi

# Get GitHub username
echo "Please enter your GitHub username:"
read -r github_username

if [ -z "$github_username" ]; then
    echo "❌ GitHub username cannot be empty"
    exit 1
fi

echo ""
echo "📝 Steps to complete deployment:"
echo ""
echo "1️⃣  Create GitHub Repository:"
echo "   - Go to: https://github.com/new"
echo "   - Repository name: payer-assist-solution"
echo "   - Make it Public"
echo "   - DO NOT initialize with README"
echo "   - Click 'Create repository'"
echo ""

read -p "Press Enter when you've created the repository..."

echo ""
echo "2️⃣  Pushing code to GitHub..."
echo ""

# Add remote
git remote remove origin 2>/dev/null  # Remove if exists
git remote add origin "https://github.com/$github_username/payer-assist-solution.git"

# Push code
git branch -M main
git push -u origin main

if [ $? -eq 0 ]; then
    echo "✅ Code successfully pushed to GitHub!"
    echo ""
    echo "3️⃣  Deploy to Streamlit Community Cloud:"
    echo ""
    echo "   a) Go to: https://share.streamlit.io"
    echo "   b) Sign in with your GitHub account"
    echo "   c) Click 'New app'"
    echo "   d) Select:"
    echo "      - Repository: $github_username/payer-assist-solution"
    echo "      - Branch: main"
    echo "      - Main file path: app.py"
    echo "   e) Click 'Deploy!'"
    echo ""
    echo "⏱️  Deployment will take ~2-3 minutes"
    echo ""
    echo "🎉 Your app will be available at:"
    echo "   https://$github_username-payer-assist-solution-app-xxxxx.streamlit.app"
    echo ""
    echo "✅ Deployment script complete!"
else
    echo "❌ Failed to push to GitHub"
    echo "Please check:"
    echo "  - GitHub repository was created"
    echo "  - Repository name is 'payer-assist-solution'"
    echo "  - You have git credentials configured"
    exit 1
fi
