from app import app
from flask import render_template, request
import numpy as np

from utils import get_db_connection
from models.tables_model import get_brand, get_country, get_model, get_review


@app.route("/tables", methods=["get"])
def create_tables():
    conn = get_db_connection()

    df_country = get_country(conn)
    df_brand = get_brand(conn)
    df_model = get_model(conn)
    df_review = get_review(conn)

    tables = ["Страны", "Бренды", "Модели", "Отзывы"]

    if request.values.get("submit"):
        tables_checked = np.array(request.values.getlist("tables"), dtype=int)
    else:
        tables_checked = [0, 1, 2, 3]

    result_html = render_template(
        "tables_templ.html",
        df_country=df_country,
        df_brand=df_brand,
        df_model=df_model,
        df_review=df_review,
        tables=tables,
        tables_checked=tables_checked,
        len=len,
    )

    conn.close()
    return result_html
