from jinja2 import Environment, FileSystemLoader
import matplotlib.pyplot as plt

from models.groups_model import (
    get_group_brand,
    get_group_country,
    get_group_model,
    get_group_sentiment,
)
from utils import get_db_connection


def draw_chart(df, title):
    plt.figure(figsize=(9, 3))
    plt.plot(df[title], df["Средний рейтинг"], marker="o", linestyle="")
    plt.xticks(fontsize=8, rotation=30, ha="right")
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    plt.tight_layout()
    plt.savefig("images/stat.jpg")
    plt.close()


def create_groups():
    conn = get_db_connection()

    env = Environment(loader=FileSystemLoader("templates/"))
    template = env.get_template("groups_templ.html")

    index_group = 1

    if index_group == 0:
        df_group = get_group_country(conn)
        title = "Страна"
    elif index_group == 1:
        df_group = get_group_brand(conn)
        title = "Бренд"
    elif index_group == 2:
        df_group = get_group_sentiment(conn)
        title = "Тональность"
    else:
        df_group = get_group_model(conn)
        title = "Модель"

    draw_chart(df_group, title)

    result_html = template.render(
        df_group=df_group,
        index_group=index_group,
        len=len,
    )

    f = open("HTML/groups.html", "w", encoding="utf-8-sig")
    f.write(result_html)
    f.close()

    conn.close()
