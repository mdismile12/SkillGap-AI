# 📤 How to Push Your Project to GitHub

## Step-by-Step Guide for Windows PowerShell

### Step 1️⃣: Create Repository on GitHub

1. Go to [github.com](https://github.com)
2. Sign in to your account
3. Click **+** icon (top right) → Click **New repository**
4. Enter details:
   - **Repository name**: `AI-Skill-Assessment-Platform`
   - **Description**: `AI-powered skill assessment platform with ML-based personalized learning`
   - **Visibility**: Choose Public (for judges) or Private (for personal)
   - **Do NOT** check "Initialize this repository with: README, .gitignore, License"
5. Click **Create repository**
6. You'll see a page with instructions - keep it open for Step 5

---

### Step 2️⃣: Configure Git (First Time Only)

Open **PowerShell** and run:

```powershell
# Set your GitHub username globally
git config --global user.name "Your Name"

# Set your GitHub email globally  
git config --global user.email "your.email@gmail.com"

# Verify configuration
git config --global user.name
git config --global user.email
```

**Example:**
```powershell
git config --global user.name "John Doe"
git config --global user.email "john.doe@gmail.com"
```

---

### Step 3️⃣: Navigate to Project Directory

```powershell
cd C:\AI_INNOVATION_HACK
```

---

### Step 4️⃣: Initialize Git Repository

```powershell
# Initialize git in this folder
git init

# Verify .gitignore exists (it should ignore unnecessary files)
Get-Item .gitignore

# Check what files will be tracked
git status
```

**Expected Output - Files TO COMMIT:**
```
app.py
database.py
ml_engine.py
skill_analyzer.py
dataset_generator.py
requirements.txt
README.md
.gitignore
static/style.css
templates/index.html
data/questions.json
```

**Expected Output - Files NOT COMMITTED (ignored):**
```
__pycache__/
venv_local/
*.db (skill_analyzer.db)
models/*.pkl
SKILL_ASSESSMENT_REPORT.md
```

---

### Step 5️⃣: Add All Files to Git

```powershell
# Stage all files (respecting .gitignore)
git add .

# Check status again - all files should be "staged"
git status
```

---

### Step 6️⃣: Create Initial Commit

```powershell
# Create your first commit with a message
git commit -m "Initial commit: AI Skill Assessment Platform with ML-based evaluation system"
```

**Good commit messages:**
- "Initial commit: Add Flask app with ML model and assessment system"
- "Add skill assessment platform with 5 domains and 102 questions"
- "Implement Random Forest ML model for skill evaluation"

---

### Step 7️⃣: Add Remote GitHub Repository

Go back to your GitHub repository page (the one you created in Step 1).

Copy the HTTPS URL (looks like: `https://github.com/YOUR_USERNAME/AI-Skill-Assessment-Platform.git`)

In PowerShell, run:

```powershell
# Add the remote repository
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Example:
# git remote add origin https://github.com/john-doe/AI-Skill-Assessment-Platform.git

# Verify the remote was added
git remote -v
```

Expected output:
```
origin  https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git (fetch)
origin  https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git (push)
```

---

### Step 8️⃣: Rename Main Branch (If Needed)

```powershell
# Check current branch name
git branch

# If it says "master", rename to "main"
git branch -M main

# Verify
git branch
```

---

### Step 9️⃣: Push to GitHub

```powershell
# Push your code to GitHub
git push -u origin main
```

---

### Step 🔟: Enter Credentials

When prompted, enter:

**Username**: Your GitHub username
```
YOUR_GITHUB_USERNAME
```

**Password**: Your GitHub Personal Access Token (NOT your password)

#### 🔑 How to Create a Personal Access Token:

1. Go to [GitHub Settings → Developer Settings → Personal Access Tokens](https://github.com/settings/tokens)
2. Click **Generate new token** (or "Generate new token (classic)")
3. Enter name: `Git CLI Token`
4. Check scope: ✅ **repo** (Full control of private repositories)
5. Scroll down and click **Generate token**
6. **COPY the token** (it won't show again!)
7. Paste it in PowerShell when asked for password
8. Press Enter

---

## ✅ Verify Your Push Was Successful

After pushing, you should see:
```
Enumerating objects: 25, done.
Counting objects: 100% (25/25), done.
Delta compression using up to 8 threads
Compressing objects: 100% (20/20), done.
Writing objects: 100% (25/25), 250.00 KiB | 500.00 KiB/s, done.
Total 25 (delta 5), reused 0 (delta 0), reused pack 0 (delta 0)
remote: Resolving deltas: 100% (5/5), done.
To https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
 * [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

Then:
1. Go to your GitHub repository
2. Refresh the page
3. You should see all your files! 🎉

---

## 📝 Useful Git Commands for Future Updates

### Make Changes and Push Again

```powershell
# Check status
git status

# Add all changes
git add .

# Commit with message
git commit -m "Your change description"

# Push to GitHub
git push origin main
```

### View Commit History

```powershell
# See all commits
git log --oneline

# See last 5 commits
git log --oneline -5
```

### Create a New Branch (for features)

```powershell
# Create and switch to new branch
git checkout -b feature/new-feature-name

# Make changes, then:
git add .
git commit -m "Add new feature"
git push -u origin feature/new-feature-name

# Create Pull Request on GitHub website
```

### Pull Latest Changes (if working with team)

```powershell
git pull origin main
```

---

## 🔍 What Gets Uploaded to GitHub?

### ✅ Files INCLUDED (Judges Will See):
```
app.py                          # Main Flask application
database.py                     # Database setup
ml_engine.py                    # Machine Learning engine
skill_analyzer.py              # Skill analysis logic
dataset_generator.py           # Question loader
requirements.txt               # Python dependencies
README.md                       # Project documentation
.gitignore                      # Git ignore rules
static/style.css              # CSS styling
templates/index.html          # Web interface
data/questions.json           # Question database
```

### ❌ Files EXCLUDED (Not on GitHub):
```
__pycache__/                   # Python cache
venv_local/                    # Virtual environment (large!)
skill_analyzer.db              # SQLite database
models/*.pkl                   # Trained ML models (large!)
SKILL_ASSESSMENT_REPORT.md     # Report documentation
DEPLOYMENT_GUIDE.md            # Deployment instructions
```

---

## 🎯 For Judge Evaluation

**Judges will:**
1. Clone your repository
2. Create virtual environment: `python -m venv venv_local`
3. Install dependencies: `pip install -r requirements.txt`
4. Run setup: `python database.py && python dataset_generator.py && python train_model.py`
5. Start app: `python app.py`
6. Evaluate the web interface at `localhost:5000`

**Make sure:**
- ✅ requirements.txt is accurate and complete
- ✅ Code runs without errors after fresh installation
- ✅ README has clear setup instructions
- ✅ No hardcoded paths (use relative paths)

---

## 🚀 One-Line Summary Command Sequence

If you want to do everything at once:

```powershell
cd C:\AI_INNOVATION_HACK
git init
git config --global user.name "Your Name"
git config --global user.email "your.email@gmail.com"
git add .
git commit -m "Initial commit: AI Skill Assessment Platform"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

---

## 🆘 Common Issues & Solutions

### Issue: "fatal: not a git repository"
**Solution**: Run `git init` first in your project directory

### Issue: "fatal: 'origin' does not appear to be a 'git' repository"
**Solution**: Run `git remote add origin https://github.com/...` with correct URL

### Issue: "Authentication failed"
**Solution**: Make sure you're using Personal Access Token (not password) when prompted for password

### Issue: "Please commit your changes before merging"
**Solution**: Run `git add .` then `git commit -m "message"` before pushing

### Issue: ".gitignore not working"
**Solution**: 
```powershell
git rm --cached -r .
git add .
git commit -m "Apply gitignore"
git push
```

---

## 📚 Additional Resources

- [Git Documentation](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com)
- [Git Cheat Sheet](https://education.github.com/git-cheat-sheet-education.pdf)
- [GitHub Personal Access Token Help](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token)

---

**Last Updated**: January 2026
**Status**: Ready for GitHub Push
