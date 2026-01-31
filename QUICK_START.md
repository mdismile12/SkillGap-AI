# 🚀 QUICK START CARD

## LOCAL DEVELOPMENT (Windows)

```batch
REM 1. Open Command Prompt, navigate to project
cd c:\AI_INNOVATION_HACK

REM 2. Create & activate virtual environment
python -m venv venv
venv\Scripts\activate

REM 3. Install dependencies
pip install -r requirements_new.txt

REM 4. Train ML model (optional, auto-trains on first run)
python train_model.py

REM 5. Run application
python app.py

REM 6. Open browser to:
REM    http://localhost:5000
```

---

## LOCAL DEVELOPMENT (macOS/Linux)

```bash
# 1. Navigate to project
cd /path/to/AI_INNOVATION_HACK

# 2. Create & activate virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements_new.txt

# 4. Train ML model
python train_model.py

# 5. Run application
python app.py

# 6. Open http://localhost:5000
```

---

## DOCKER (Easiest)

```bash
# Build image
docker build -t skillmaster-ai .

# Run container
docker run -p 5000:5000 skillmaster-ai

# Open http://localhost:5000
```

---

## DOCKER COMPOSE

```bash
# Start all services
docker-compose up

# Stop
docker-compose down

# Open http://localhost:5000
```

---

## RAILWAY.APP (Recommended - 5 minutes)

1. Push code to GitHub
2. Visit railway.app
3. Sign in with GitHub
4. Create new project → Select repository
5. Railway auto-deploys
6. Get public URL

---

## QUICK TROUBLESHOOTING

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | `pip install -r requirements_new.txt` |
| No questions | `python comprehensive_dataset.py` |
| ML model errors | `python train_model.py` |
| Port 5000 busy | `python app.py --port 5001` |
| Database errors | Delete `skill_analyzer.db`, restart |

---

## KEY FILES

| File | Purpose |
|------|---------|
| `app.py` | Main Flask application |
| `train_model.py` | ML model training |
| `comprehensive_dataset.py` | Question dataset |
| `templates/index.html` | Web interface |
| `DEPLOYMENT_GUIDE.md` | Hosting instructions |
| `README.md` | Project documentation |

---

## DEFAULT SETTINGS

- **Port**: 5000
- **Database**: SQLite (skill_analyzer.db)
- **ML Model**: Random Forest (100 trees)
- **Questions**: 100+ across 5 domains
- **Domains**: Python, Web, Data Science, Cloud, Database
- **Skills per domain**: 10

---

## FEATURES TO TEST

✅ Domain selection (5 options)  
✅ Personal information form  
✅ 15-question assessment  
✅ Confidence level selector  
✅ Real-time progress bar  
✅ Timer tracking  
✅ Results dashboard  
✅ Skill breakdown  
✅ YouTube resources  
✅ Learning recommendations  
✅ Mobile responsiveness  

---

## TIME ESTIMATES

- **Installation**: 2-3 minutes
- **Database setup**: 1 minute
- **First run**: 5 seconds
- **Full assessment**: 10-15 minutes
- **Results generation**: < 1 second

---

## DEPLOYMENT QUICK LINKS

- 🚀 **Railway.app**: railway.app (RECOMMENDED)
- 🌐 **Render**: render.com
- 🐳 **Docker Hub**: hub.docker.com
- 🌙 **PythonAnywhere**: pythonanywhere.com
- ☁️ **Heroku**: heroku.com
- 🔗 **AWS**: aws.amazon.com

---

## NEXT STEPS

1. ✅ Install and run locally
2. ✅ Test all features
3. ✅ Deploy to Railway.app (5 min)
4. ✅ Share public URL with evaluators
5. ✅ Monitor performance

---

**All systems GO! 🚀**
