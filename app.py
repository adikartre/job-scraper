from flask import Flask, render_template, request
from scraper import scrape_all

app = Flask(__name__, template_folder="templates")


@app.route("/")
def home():
    keyword = request.args.get("keyword", "").strip().lower()
    results = None
    error = None

    if keyword:
        try:
            results = scrape_all(keyword)
        except Exception as e:
            error = str(e)

    return render_template("index.html", keyword=keyword, results=results, error=error)


if __name__ == "__main__":
    app.run(debug=True)
