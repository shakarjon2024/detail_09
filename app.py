from flask import Flask, render_template

app = Flask(__name__)


@app.route('/mahsulot/<int:indeks>')
def mahsulot_detail(indeks):
    mahsulotlar = ["Noutbuk", "Telefon", "Planshet", "Qulaqchin", "Kamera"]
    if 0 <= indeks < len(mahsulotlar):
        return render_template("detail.html", nom=mahsulotlar[indeks])
    return "Bunday mahsulot mavjud emas"




if __name__ == '__main__':
    app.run(debug=True)
