from jinja2 import Environment, FileSystemLoader

from models.tables_model import get_brand, get_country, get_model, get_review
from utils import get_db_connection


def create_tables():
    conn = get_db_connection()

    env = Environment(loader=FileSystemLoader("templates/"))
    template = env.get_template("tables_templ.html")

    df_country = get_country(conn)
    df_brand = get_brand(conn)
    df_model = get_model(conn)
    df_review = get_review(conn)

    tables = ["Страны", "Бренды", "Модели", "Отзывы"]
    tables_checked = [0, 1, 2, 3]

    result_html = template.render(
        df_country=df_country,
        df_brand=df_brand,
        df_model=df_model,
        df_review=df_review,
        tables=tables,
        tables_checked=tables_checked,
        len=len,
    )

    f = open("HTML/tables.html", "w", encoding="utf-8-sig")
    f.write(result_html)
    f.close()

    conn.close()
