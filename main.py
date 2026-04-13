from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/")
def server_info():
    autos = [
      {
        "id": 1,
        "marca": "Toyota",
        "modelo": "Corolla",
        "año": 2022,
        "precio": 350000,
        "color": "Rojo"
      },
      {
        "id":2,
        "marca": "Nissan",
        "modelo": "Sentra",
        "año": 2023,
        "precio": 300000,
        "color": "Negro"
      },
      {
        "id": 3,
        "marca": "Honda",
        "modelo": "Civic",
        "año": 2023,
        "precio": 450000,
        "color": "Blanco"
      }
    ]
    return jsonify(autos)

if  __name__ == "__main__":
   app.run(host="0.0.0.0", port=10000)