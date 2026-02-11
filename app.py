import os

from dotenv import load_dotenv
from flask import Flask, render_template, redirect, url_for, flash

#from FlaskAcademy.models import Curso
from extensions import db, migrate
from forms import CursoForm
from services.curso_service import (
    obtener_todos,
    obtener_por_id,
    agregar_curso,
    editar_curso,
    eliminar_curso
)

load_dotenv()

app = Flask(__name__, template_folder='template')

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
# Variables de entorno de la base de datos
DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST')
DB_PORT = os.getenv('DB_PORT')
DB_NAME = os.getenv('DB_NAME')
# password_encoded = urllib.parse.quote_plus(DB_PASSWORD)
app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate.init_app(app, db)


@app.route('/')
def index():
    cursos = obtener_todos()
    return render_template('index.html', cursos=cursos)


@app.route('/agregar', methods=['GET', 'POST'])
def agregar():
    form = CursoForm()

    if form.validate_on_submit():
        agregar_curso(
            form.nombre.data,
            form.instructor.data,
            form.duracion.data
        )
        return redirect(url_for('index'))

    return render_template('agregar_curso.html', form=form)


@app.route('/editar/<int:id_curso>', methods=['GET', 'POST'])
def editar(id_curso):
    curso = obtener_por_id(id_curso)
    form = CursoForm(obj=curso)

    if form.validate_on_submit():
        editar_curso(
            id_curso,
            form.nombre.data,
            form.instructor.data,
            form.duracion.data
        )
        return redirect(url_for('index'))

    return render_template('editar_curso.html', form=form)

@app.route('/eliminar/<int:id_curso>', methods=['POST'])
def eliminar(id_curso):
    eliminar_curso(id_curso)
    flash('Curso eliminado correctamente', 'danger')
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
