from flask import flask
app = flask(__name__)


@app.route('/')
def genius():
	return '<h1>hello, Genius!</h1>'

