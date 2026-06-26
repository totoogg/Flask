from http import HTTPStatus
from sqlite3 import IntegrityError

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
    template = "quotes/add.html"
    if request.method == 'GET':
        return render_template(template,form=form)

    if not form.validate_on_submit():
        return (render_template(template,form=form),
                HTTPStatus.BAD_REQUEST)
    quote = Quote(text=form.text.data,)
    db.session.add(quote)
    try:
        db.session.commit()
    except IntegrityError:
        raise BadRequest("Quote already exists")
    except DatabaseError:
        raise InternalServerError("Quote already exists")
    flash("Quote added successfully")
    url = url_for("quotes_app.details",quote_id=quote.id)
    return redirect(url)

@quotes_app.route('/<int:quote_id>/delete',endpoint='delete',
                  methods=['GET','POST'])
def delete_quote(quote_id: int):
    quote = Quote.query.get_or_404(indent=quote_id,
                                   description='Quote details')
    if request.method == 'GET':
        return render_template("quote/delete",quote=quote)

    flash("Quote deleted successfully")
    db.session.delete(quote)
    db.session.commit()
    url = url_for("quotes_app.list")

    return redirect(url)