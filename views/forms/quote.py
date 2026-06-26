from flask_wtf import FlaskForm
from wtforms import validators
from wtforms.validators import StringField

class QuoteForm(FlaskForm):
    text = StringField('Quote text',
                       validators=[validators.DataRequired(),
                                   validators.length(min=2, max=200)],
                       )