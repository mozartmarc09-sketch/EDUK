from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def accueil():
    return render_template("index.html")


@app.route("/formations")
def formations():
    return render_template("formations.html")


@app.route("/apropos")
def apropos():
    return render_template("apropos.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")git --version


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)