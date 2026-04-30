from jinja2 import Environment, FileSystemLoader

from models.reviews_model import (
    get_brand_list,
    get_country_list,
    get_model_list,
    get_reviews,
)
from utils import get_db_connection


def create_reviews():
    conn = get_db_connection()

    env = Environment(loader=FileSystemLoader("templates/"))
    template = env.get_template("reviews_templ.html")

    df_reviews = get_reviews(conn)
    country_list = get_country_list(conn)
    brand_list = get_brand_list(conn)
    model_list = get_model_list(conn)
    sort_list = ["Код", "Имя", "Страна", "Бренд", "Модель", "Рейтинг", "Текст"]

    result_html = template.render(
        df_reviews=df_reviews,
        country_list=country_list,
        brand_list=brand_list,
        model_list=model_list,
        sort_list=sort_list,
        len=len,
    )

    f = open("HTML/reviews.html", "w", encoding="utf-8-sig")
    f.write(result_html)
    f.close()

    conn.close()
