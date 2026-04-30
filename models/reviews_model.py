import pandas as pd


def get_reviews(conn):
    return pd.read_sql(
        """
        SELECT
            review.review_id AS "Код",
            review.customer_name AS "Имя",
            country.country_name AS "Страна",
            brand.brand_name AS "Бренд",
            phone_model.model_name AS "Модель",
            review.rating AS "Рейтинг",
            review.review_text AS "Текст"
        FROM review
        JOIN country ON review.country_id = country.country_id
        JOIN phone_model ON review.model_id = phone_model.model_id
        JOIN brand ON phone_model.brand_id = brand.brand_id
        ORDER BY review.review_id
        LIMIT 500
        """,
        conn,
    )


def get_country_list(conn):
    df = pd.read_sql(
        """
        SELECT country_name
        FROM country
        ORDER BY country_name
        """,
        conn,
    )
    r = ["Все страны"]
    for i in range(df.shape[0]):
        r.append(df.loc[i, "country_name"])
    return r


def get_brand_list(conn):
    df = pd.read_sql(
        """
        SELECT brand_name
        FROM brand
        ORDER BY brand_name
        """,
        conn,
    )
    r = ["Все бренды"]
    for i in range(df.shape[0]):
        r.append(df.loc[i, "brand_name"])
    return r


def get_model_list(conn):
    df = pd.read_sql(
        """
        SELECT phone_model.model_name, brand.brand_name
        FROM phone_model
        JOIN brand ON phone_model.brand_id = brand.brand_id
        ORDER BY brand.brand_name, phone_model.model_name
        """,
        conn,
    )
    r = ["Все модели"]
    for i in range(df.shape[0]):
        b = df.loc[i, "brand_name"]
        m = df.loc[i, "model_name"]
        r.append(str(m) + " (" + str(b) + ")")
    return r
