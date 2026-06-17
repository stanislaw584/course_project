import pandas as pd


def get_country(conn):
    return pd.read_sql(
        """
        SELECT country_id AS "Код", country_name AS "Страна"
        FROM country
        ORDER BY country_id
        """,
        conn,
    )


def get_brand(conn):
    return pd.read_sql(
        """
        SELECT brand_id AS "Код", brand_name AS "Бренд"
        FROM brand
        ORDER BY brand_id
        """,
        conn,
    )


def get_model(conn):
    return pd.read_sql(
        """
        SELECT
            phone_model.model_id AS "Код",
            brand.brand_name AS "Бренд",
            phone_model.model_name AS "Модель"
        FROM phone_model
        JOIN brand ON phone_model.brand_id = brand.brand_id
        ORDER BY phone_model.model_id
        """,
        conn,
    )


def get_review(conn):
    return pd.read_sql(
        """
        SELECT
            review.review_id AS "Код",
            review.customer_name AS "Имя",
            review.age AS "Возраст",
            country.country_name AS "Страна",
            brand.brand_name AS "Бренд",
            phone_model.model_name AS "Модель",
            review.price_usd AS "Цена USD",
            review.rating AS "Рейтинг",
            review.sentiment AS "Тональность",
            review.review_date AS "Дата",
            review.review_text AS "Текст отзыва"
        FROM review
        JOIN country ON review.country_id = country.country_id
        JOIN phone_model ON review.model_id = phone_model.model_id
        JOIN brand ON phone_model.brand_id = brand.brand_id
        ORDER BY review.review_id
        LIMIT 500
        """,
        conn,
    )
