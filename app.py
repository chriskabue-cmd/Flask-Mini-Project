from flask import Flask, render_template
import requests

app = Flask(__name__)

ACCESS_KEY = "your_access_key_here"

def get_photos(category):
    url = "https://api.unsplash.com/search/photos"

    params = {
        "query": category,
        "per_page": 10,
        "client_id": ACCESS_KEY
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return []

    data = response.json()
    return data.get("results", [])


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/category/<name>')
def category(name):
    photos = get_photos(name)
    return render_template('gallery.html', photos=photos, category=name)


if __name__ == "__main__":
    app.run(debug=True)