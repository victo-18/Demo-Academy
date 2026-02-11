from extensions import db
from models import Curso


def obtener_todos():
    return Curso.query.all()


def obtener_por_id(id_curso):
    return Curso.query.get_or_404(id_curso)


def agregar_curso(nombre, instructor, duracion):
    nuevo_curso = Curso(
        nombre=nombre,
        instructor=instructor,
        duracion=duracion
    )
    db.session.add(nuevo_curso)
    db.session.commit()


def editar_curso(id_curso, nombre, instructor, duracion):
    curso = Curso.query.get_or_404(id_curso)
    curso.nombre = nombre
    curso.instructor = instructor
    curso.duracion = duracion
    db.session.commit()


def eliminar_curso(id_curso):
    curso = Curso.query.get_or_404(id_curso)
    db.session.delete(curso)
    db.session.commit()
