from flask import Flask, jsonify, request

app = Flask(__name__)

# Fake base de données (simulation)
my_fake_db = [
    {"title": f"fake news {i}"} for i in range(200)
]

@app.get("/")
def index():
    return jsonify({})

@app.get("/news")
def list_news():
    page = int(request.args.get("page", 0))
    page_size = 10

    start = page * page_size
    end = start + page_size

    return jsonify(my_fake_db[start:end])

