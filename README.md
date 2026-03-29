# 🔎 JobHunt — Job Scraper

berlinstartupjobs.com, weworkremotely.com, web3.career 의 채용 공고를 한 번에 검색하는 Flask 웹앱입니다.

---

## 📁 프로젝트 구조

```
job-scraper/
├── app.py                  # Flask 메인 앱
├── freeze.py               # 정적 HTML 생성 스크립트
├── requirements.txt
├── templates/
│   └── index.html          # Jinja2 템플릿
└── scraper/
    ├── __init__.py         # scrape_all() 통합 함수
    ├── bsj_scraper.py      # berlinstartupjobs.com
    ├── wwr_scraper.py      # weworkremotely.com
    └── web3_scraper.py     # web3.career
```

---

## 🚀 로컬 실행

```bash
# 1. 의존성 설치
pip install -r requirements.txt

# 2. Flask 앱 실행
python app.py

# 3. 브라우저에서 접속
# http://127.0.0.1:5000
```

---

## 🌐 GitHub Pages 배포

### 1단계 — 정적 HTML 생성

```bash
# app.py를 먼저 실행한 채로 (다른 터미널에서)
python app.py

# 새 터미널에서:
python freeze.py
# → build/index.html 생성됨
```

### 2단계 — GitHub에 push

```bash
# gh-pages 브랜치 생성 (처음 한 번만)
git checkout --orphan gh-pages
git rm -rf .

# build 폴더 내용 복사 후 push
cp build/index.html ./index.html
git add index.html
git commit -m "Deploy to GitHub Pages"
git push origin gh-pages
```

### 3단계 — GitHub Pages 설정

1. GitHub 레포지토리 → **Settings** → **Pages**
2. Source: **Deploy from a branch**
3. Branch: **gh-pages** / `/ (root)`
4. Save

### 4단계 — 접속 URL

```
https://<userID>.github.io/<repositoryName>
```

---

## 🔍 검색 URL 구조

| 사이트 | URL 패턴 |
|--------|---------|
| Berlin Startup Jobs | `https://berlinstartupjobs.com/skill-areas/<keyword>/` |
| We Work Remotely | `https://weworkremotely.com/remote-jobs/search?utf8=✓&term=<keyword>` |
| Web3 Career | `https://web3.career/<keyword>-jobs` |
