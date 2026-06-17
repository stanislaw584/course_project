from app import app
from flask import render_template


@app.route("/", methods=["get"])
def create_index():
    result_html = render_template("index_templ.html")
    return result_html
