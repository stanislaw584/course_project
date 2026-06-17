from app import app
from flask import render_template, request

from utils import get_db_connection
from models.reviews_model import (
    get_brand_list,
    get_country_list,
    get_model_list,
    get_reviews,
)


@app.route("/reviews", methods=["get"])
def create_reviews():
    conn = get_db_connection()

    country_list = get_country_list(conn)
    brand_list = get_brand_list(conn)
    model_list = get_model_list(conn)
    sort_list = ["Код", "Имя", "Страна", "Бренд", "Модель", "Рейтинг", "Текст"]
    sort_sql = [
        "review_id",
        "customer_name",
        "country_name",
        "brand_name",
        "model_name",
        "rating",
        "review_text",
    ]

    p_title = ""
    country_index = 0
    brand_index = 0
    model_index = 0
    sort_column = 0
    checked_direct = ""
    p_direction = "asc"

    if request.values.get("clear"):
        pass
    elif request.values.get("submit"):
        p_title = request.values.get("title", "")

        try:
            country_index = int(request.values.get("country", "0"))
        except ValueError:
            country_index = 0

        try:
            brand_index = int(request.values.get("brand", "0"))
        except ValueError:
            brand_index = 0

        try:
            model_index = int(request.values.get("model", "0"))
        except ValueError:
            model_index = 0

        try:
            sort_column = int(request.values.get("sort_column", "0"))
        except ValueError:
            sort_column = 0

        if request.values.get("direct"):
            checked_direct = "checked"
            p_direction = "desc"

    p_country = ""
    if country_index > 0 and country_index < len(country_list):
        p_country = country_list[country_index]

    p_brand = ""
    if brand_index > 0 and brand_index < len(brand_list):
        p_brand = brand_list[brand_index]

    p_model = ""
    if model_index > 0 and model_index < len(model_list):
        p_model = model_list[model_index]

    p_sort = sort_sql[sort_column] if 0 <= sort_column < len(sort_sql) else "review_id"

    df_reviews = get_reviews(
        conn,
        p_title=p_title,
        p_country=p_country,
        p_brand=p_brand,
        p_model=p_model,
        p_sort=p_sort,
        p_direction=p_direction,
    )

    result_html = render_template(
        "reviews_templ.html",
        df_reviews=df_reviews,
        country_list=country_list,
        brand_list=brand_list,
        model_list=model_list,
        sort_list=sort_list,
        p_title=p_title,
        country_index=country_index,
        brand_index=brand_index,
        model_index=model_index,
        sort_column=sort_column,
        checked_direct=checked_direct,
        len=len,
    )

    conn.close()
    return result_html
