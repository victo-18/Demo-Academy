from flask_wtf import FlaskForm
from wtforms import StringField, DecimalField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange


class CursoForm(FlaskForm):
    nombre = StringField(
        'Nombre del Curso',
        validators=[DataRequired(), Length(min=3, max=100)]
    )

    instructor = StringField(
        'Instructor',
        validators=[DataRequired(), Length(min=3, max=100)]
    )

    duracion = DecimalField(
        'Duración (horas)',
        validators=[DataRequired(), NumberRange(min=1)]
    )

    submit = SubmitField('Guardar Curso')
