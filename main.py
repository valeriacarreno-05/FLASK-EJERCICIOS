from flask import Flask, render_template, request

app = Flask(__name__, template_folder="templates")

PRECIO_TARRO = 9000

USUARIOS = {
    "juan": {"password": "admin", "rol": "administrador"},
    "pepe": {"password": "user", "rol": "usuario"}
}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    datos = {"nombre": "", "edad": "", "tarros": ""}

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad = request.form.get("edad", "").strip()
        tarros = request.form.get("tarros", "").strip()

        datos = {"nombre": nombre, "edad": edad, "tarros": tarros}

        if not nombre or not edad.isdigit() or not tarros.isdigit():
            resultado = {"error": "Debe completar todos los campos con datos válidos."}
        else:
            edad = int(edad)
            tarros = int(tarros)

            if tarros <= 0:
                resultado = {"error": "La cantidad de tarros debe ser mayor que cero."}
            else:
                total_sin_descuento = tarros * PRECIO_TARRO

                if edad < 18:
                    porcentaje_descuento = 0
                elif edad <= 30:
                    porcentaje_descuento = 15
                else:
                    porcentaje_descuento = 25

                descuento = total_sin_descuento * porcentaje_descuento / 100
                total_a_pagar = total_sin_descuento - descuento

                resultado = {
                    "nombre": nombre,
                    "edad": edad,
                    "tarros": tarros,
                    "total_sin_descuento": total_sin_descuento,
                    "porcentaje_descuento": porcentaje_descuento,
                    "descuento": descuento,
                    "total_a_pagar": total_a_pagar
                }

    return render_template("ejercicio1.html", resultado=resultado, datos=datos)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    tipo_mensaje = None

    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip().lower()
        password = request.form.get("password", "")

        datos_usuario = USUARIOS.get(usuario)

        if datos_usuario and datos_usuario["password"] == password:
            mensaje = f"Bienvenido {datos_usuario['rol']} {usuario}"
            tipo_mensaje = "exito"
        else:
            mensaje = "Usuario o contraseña incorrectos."
            tipo_mensaje = "error"

    return render_template(
        "ejercicio2.html",
        mensaje=mensaje,
        tipo_mensaje=tipo_mensaje
    )


if __name__ == "__main__":
    app.run(debug=True)