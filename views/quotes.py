from http import HTTPStatus
from flask import (
Blueprint,
render_template,
flash,
redirect,
request,
url_for,
)
from sqlalchemy.ext import IntegrateError, DatabaseError
from werkzeug.exceptions import BadRequest,InternalServerError
from models import db,Quote
from views.forms.quote import QuoteForm

quotes_app = Blueprint('quotes_app',__name__, url_prefix='/quotes')

@quotes_app.route('/',endpoint='list')
def get_quotes():
    return render_template(
        "quotes/list.html",
        quotes = Quote.query.order_by(Quote.id).all()
    )

@quotes_app.route('/<int:quote_id>',endpoint='details')
def get_quote_by_id(quote_id:int):
    quote = Quote.query.get_or_404(indent=quote_id,
                                   description='Quote details')
    return render_template(
        "quotes/details.html"
        ,quote=quote
    )

@quotes_app.route('/add',endpoint='add', methods=['POST',"GET"])
def create_quote():
    form = QuoteForm()
    if form.validate_on_submit():