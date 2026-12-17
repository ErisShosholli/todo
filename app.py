from flask import Flask, render_template
 
app = Flask(__name__)
 
detyrat = [
    {"id": 1, "teksti": "Mëso për testin", "kryer": False},
    {"id": 2, "teksti": "Lexo kapitullin 3", "kryer": True},
]
 
@app.route("/")
def ballina():
    return render_template("index.html", detyrat=detyrat)
