# 📤 How to Upload to GitHub - Step by Step

## ⚡ **Quick Method (No Command Line)**

### **Step 1: Download the folder**
1. Download the `background-removal-api` folder to your computer
2. Extract if it's in a ZIP file

### **Step 2: Create GitHub Repository**
1. Go to [github.com/new](https://github.com/new)
2. Fill in:
   - **Repository name:** `background-removal-api`
   - **Description:** "AI-powered background removal API - built with FastAPI"
   - **Visibility:** Public (recommended for easy deployment)
   - ❌ **DON'T check** "Add a README file"
   - ❌ **DON'T check** "Add .gitignore"
   - ❌ **DON'T check** "Choose a license"
3. Click **"Create repository"**

### **Step 3: Upload Files**
1. On the new repository page, you'll see "Quick setup"
2. Click on **"uploading an existing file"** link
3. Drag and drop ALL files from your downloaded folder
4. Or click "choose your files" and select all
5. Scroll down and click **"Commit changes"**

✅ **Done! Your code is on GitHub!**

---

## 💻 **Developer Method (Using Git)**

### **Prerequisites:**
- Git installed ([download here](https://git-scm.com/downloads))
- GitHub account

### **Step 1: Navigate to folder**
```bash
cd path/to/background-removal-api
```

### **Step 2: Initialize Git**
```bash
git init
git add .
git commit -m "Initial commit: Background removal API"
```

### **Step 3: Create GitHub repo**
1. Go to [github.com/new](https://github.com/new)
2. Name: `background-removal-api`
3. Make it Public
4. Click "Create repository"

### **Step 4: Connect and Push**
```bash
# Replace YOUR_USERNAME with your GitHub username
git remote add origin https://github.com/YOUR_USERNAME/background-removal-api.git
git branch -M main
git push -u origin main
```

### **If asked for credentials:**
- **Username:** Your GitHub username
- **Password:** Use a **Personal Access Token** (not your GitHub password)
  - Get one at: [github.com/settings/tokens](https://github.com/settings/tokens)
  - Click "Generate new token (classic)"
  - Select scopes: `repo`
  - Copy the token and use as password

---

## 🪟 **Windows Users**

You can run the included script:

1. Open the folder in File Explorer
2. Double-click **`setup-github.bat`**
3. Follow the prompts
4. It will guide you through everything!

---

## 🍎 **Mac/Linux Users**

You can run the included script:

```bash
cd background-removal-api
chmod +x setup-github.sh
./setup-github.sh
```

It will guide you through the setup!

---

## ❌ **Troubleshooting**

### **"Repository not found"**
→ Make sure you created the repo on GitHub first at github.com/new

### **"Authentication failed"**
→ Use a Personal Access Token instead of password:
1. Go to [github.com/settings/tokens](https://github.com/settings/tokens)
2. Click "Generate new token (classic)"
3. Check "repo" scope
4. Copy token and use as password

### **"Remote origin already exists"**
```bash
git remote remove origin
# Then try adding it again
git remote add origin https://github.com/YOUR_USERNAME/background-removal-api.git
```

### **"Git is not recognized"**
→ Install Git from [git-scm.com](https://git-scm.com/downloads)

---

## 🚀 **After Uploading to GitHub**

### **Next Step: Deploy to Railway**

1. Go to [railway.app](https://railway.app)
2. Click "Login" → "Login with GitHub"
3. Click "New Project"
4. Click "Deploy from GitHub repo"
5. Select `background-removal-api`
6. Railway will auto-detect Python and deploy
7. Wait 2-3 minutes
8. Your API is LIVE! 🎉

You'll get a URL like: `https://background-removal-api-production.up.railway.app`

---

## 📞 **Need Help?**

If you're stuck:

1. **GitHub Guides:** [docs.github.com/en/get-started](https://docs.github.com/en/get-started)
2. **Git Basics:** [git-scm.com/doc](https://git-scm.com/doc)
3. **YouTube Tutorial:** Search "how to upload to GitHub"

---

## ✅ **Verification**

After upload, your GitHub repo should have:
- ✅ main.py
- ✅ requirements.txt
- ✅ README.md
- ✅ DEPLOYMENT.md
- ✅ MARKETING.md
- ✅ Dockerfile
- ✅ And all other files

Visit: `https://github.com/YOUR_USERNAME/background-removal-api`

---

Good luck! Once it's on GitHub, deploying to Railway takes just 2 minutes! 🚀
