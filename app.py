from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from GKJ in the terminal! "

@app.route("/about")
def about():
    return "This is the About page."

if __name__ == "__main__":
    app.run(debug=True)

