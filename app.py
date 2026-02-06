from flask import Flask, render_template, request
import math

app = Flask(__name__)

@app.get("/")
def index():
    return render_template("index.html")

@app.post("/calcular")
def calcular():
    # leer datos del formulario
    x1 = float(request.form["x1"])
    y1 = float(request.form["y1"])
    x2 = float(request.form["x2"])
    y2 = float(request.form["y2"])

    dx = x2 - x1
    dy = y2 - y1
    d = math.sqrt(dx**2 + dy**2)

    
    pasosf = [
        f"d = √((x2 - x1)² + (y2 - y1)²)",
        f"d = √(({x2} - ({x1}))² + ({y2} - ({y1}))²)",
        f"d = √(({dx})² + ({dy})²)",
        f"d = √({dx**2} + {dy**2})",
        f"d = √({dx**2 + dy**2})",
        f"d = {d}"
    ]

    return render_template(
        "resultado.html",
        x1=x1, y1=y1, x2=x2, y2=y2,
        dx=dx, dy=dy, d=d, pasosf=pasosf
    )

if __name__ == "__main__":
    app.run(debug=True)