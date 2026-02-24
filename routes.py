from flask import render_template
from app import app


@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html', subtitulo="Actividad A")


@app.route('/sobreNosotros')
def sobreNosotros():
    return render_template('sobreNosotros.html')
