"""
freeze.py — Flask 앱을 정적 HTML로 변환합니다.
Frozen-Flask 대신 간단한 requests 방식으로 직접 생성합니다.

사용법:
    # 먼저 app.py를 백그라운드에서 실행:
    #   python app.py &
    # 그 다음:
    #   python freeze.py

결과물: build/ 폴더에 index.html 생성
"""

import os
import subprocess
import sys
import time

import requests


BUILD_DIR = os.path.join(os.path.dirname(__file__), "build")


def freeze():
    os.makedirs(BUILD_DIR, exist_ok=True)

    # Flask 앱을 subprocess로 실행
    server = subprocess.Popen(
        [sys.executable, "app.py"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    time.sleep(2)  # 서버 시작 대기

    try:
        # 메인 페이지 저장 (검색어 없음)
        r = requests.get("http://127.0.0.1:5000/")
        r.raise_for_status()
        with open(os.path.join(BUILD_DIR, "index.html"), "w", encoding="utf-8") as f:
            f.write(r.text)
        print("✅ index.html 생성 완료")

    except Exception as e:
        print(f"❌ 오류 발생: {e}")
    finally:
        server.terminate()
        print(f"\n📁 빌드 결과물: {BUILD_DIR}")
        print("👉 build/ 폴더를 GitHub Pages (gh-pages 브랜치)에 업로드하세요.")


if __name__ == "__main__":
    freeze()
