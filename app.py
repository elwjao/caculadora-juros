#calculadora de juros compostos
#criar calculadora web e usar o flask como backend
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():
    montante = None
    # Obter os dados do formulário
    if request.method == "POST":
     principal = float(request.form["principal"])
     taxa = float(request.form["taxa"])
     tempo = int(request.form["tempo"])

     print("Capital:", principal)
     print("Taxa:", taxa)
     print("Tempo:", tempo)

     montante = principal * (1 + taxa / 100) ** tempo
     print("Montante:", montante)


    return render_template('index.html', montante=montante)

if __name__ == '__main__':
    app.run(debug=True)