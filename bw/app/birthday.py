from flask import Flask, render_template

app = Flask(__name__, template_folder="../templates", static_folder="../assets")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/next")
def flowers():
    return render_template("flowers.html")

if __name__ == "__main__":
    app.run(debug=True)