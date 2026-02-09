#!/bin/bash

# GitHub Setup Script for Background Removal API
# Run this script after downloading the folder to your computer

echo "🚀 Setting up GitHub repository..."
echo ""

# Check if git is installed
if ! command -v git &> /dev/null
then
    echo "❌ Git is not installed. Please install git first:"
    echo "   - Windows: https://git-scm.com/download/win"
    echo "   - Mac: brew install git"
    echo "   - Linux: sudo apt-get install git"
    exit 1
fi

echo "✅ Git is installed"
echo ""

# Get GitHub username
read -p "Enter your GitHub username: " GITHUB_USERNAME

if [ -z "$GITHUB_USERNAME" ]; then
    echo "❌ GitHub username is required"
    exit 1
fi

# Get repository name
read -p "Enter repository name (default: background-removal-api): " REPO_NAME
REPO_NAME=${REPO_NAME:-background-removal-api}

echo ""
echo "📝 Summary:"
echo "   GitHub Username: $GITHUB_USERNAME"
echo "   Repository Name: $REPO_NAME"
echo "   Repository URL: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
echo ""

read -p "Continue? (y/n): " CONFIRM

if [ "$CONFIRM" != "y" ]; then
    echo "❌ Setup cancelled"
    exit 0
fi

echo ""
echo "⚙️  Initializing git repository..."

# Initialize git if not already done
if [ ! -d .git ]; then
    git init
    echo "✅ Git initialized"
else
    echo "ℹ️  Git already initialized"
fi

# Create .gitignore if it doesn't exist
if [ ! -f .gitignore ]; then
    cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
env/
ENV/

# Database
*.db
*.sqlite
*.sqlite3

# Environment variables
.env
.env.local

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Logs
*.log

# Test files
test_*.jpg
test_*.png
output_*.png
EOF
    echo "✅ .gitignore created"
fi

# Add all files
echo ""
echo "📦 Adding files to git..."
git add .
echo "✅ Files added"

# Commit
echo ""
echo "💾 Creating initial commit..."
git commit -m "Initial commit: Background removal API with FastAPI and Rembg

Features:
- Remove backgrounds from images using AI
- 4 pricing tiers (Free to Enterprise)
- Rate limiting and usage tracking
- Complete API documentation
- Ready for deployment"

echo "✅ Initial commit created"

# Set main branch
git branch -M main
echo "✅ Branch set to 'main'"

# Add remote
echo ""
echo "🔗 Adding GitHub remote..."
REPO_URL="https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"
git remote add origin $REPO_URL
echo "✅ Remote added: $REPO_URL"

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "⚠️  NEXT STEPS:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "1️⃣  Create the repository on GitHub:"
echo "   👉 Go to: https://github.com/new"
echo "   📝 Repository name: $REPO_NAME"
echo "   🔓 Make it Public (for easy deployment)"
echo "   ❌ DON'T add README, .gitignore, or license"
echo "   ✅ Click 'Create repository'"
echo ""
echo "2️⃣  Push your code to GitHub:"
echo "   Run this command:"
echo "   👉 git push -u origin main"
echo ""
echo "3️⃣  If prompted for credentials:"
echo "   - Username: $GITHUB_USERNAME"
echo "   - Password: Use a Personal Access Token"
echo "   - Get token at: https://github.com/settings/tokens"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
read -p "Press Enter once you've created the repo on GitHub..."

echo ""
echo "🚀 Pushing to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "✅ SUCCESS!"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    echo "🎉 Your code is now on GitHub!"
    echo "📍 Repository: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
    echo ""
    echo "🚀 NEXT: Deploy to Railway"
    echo "   1. Go to https://railway.app"
    echo "   2. Sign in with GitHub"
    echo "   3. Click 'New Project'"
    echo "   4. Select your repository"
    echo "   5. Your API will be live in 2 minutes!"
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
else
    echo ""
    echo "❌ Push failed. Common issues:"
    echo ""
    echo "1️⃣  Repository doesn't exist on GitHub"
    echo "   👉 Create it at: https://github.com/new"
    echo ""
    echo "2️⃣  Authentication failed"
    echo "   👉 Use Personal Access Token instead of password"
    echo "   👉 Get token: https://github.com/settings/tokens"
    echo ""
    echo "3️⃣  Remote already exists"
    echo "   👉 Remove it: git remote remove origin"
    echo "   👉 Then run this script again"
    echo ""
    echo "Try again: git push -u origin main"
fi
