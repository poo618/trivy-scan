from flask import Flask

app = Flask(__name__)
API_KEY="sk_test_ABC123SECRETKEY"

@app.route('/')
def home():
    return "Hello Flask App Running on Google Cloud"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)