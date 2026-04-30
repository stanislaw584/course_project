import pandas as pd


def get_group_country(conn):
    return pd.read_sql(
        """
        SELECT
            country.country_name AS "Страна",
            MIN(review.rating) AS "Минимальный рейтинг",
            ROUND(AVG(review.rating), 2) AS "Средний рейтинг",
            MAX(review.rating) AS "Максимальный рейтинг"
        FROM country
        JOIN review ON country.country_id = review.country_id
        GROUP BY country.country_name
        ORDER BY country.country_name
        """,
        conn,
    )


def get_group_brand(conn):
    return pd.read_sql(
        """
        SELECT
            brand.brand_name AS "Бренд",
            MIN(review.rating) AS "Минимальный рейтинг",
            ROUND(AVG(review.rating), 2) AS "Средний рейтинг",
            MAX(review.rating) AS "Максимальный рейтинг"
        FROM brand
        JOIN phone_model ON brand.brand_id = phone_model.brand_id
        JOIN review ON phone_model.model_id = review.model_id
        GROUP BY brand.brand_name
        ORDER BY brand.brand_name
        """,
        conn,
    )


def get_group_sentiment(conn):
    return pd.read_sql(
        """
        SELECT
            review.sentiment AS "Тональность",
            MIN(review.rating) AS "Минимальный рейтинг",
            ROUND(AVG(review.rating), 2) AS "Средний рейтинг",
            MAX(review.rating) AS "Максимальный рейтинг"
        FROM review
        GROUP BY review.sentiment
        ORDER BY review.sentiment
        """,
        conn,
    )


def get_group_model(conn):
    return pd.read_sql(
        """
        SELECT
            phone_model.model_name AS "Модель",
            MIN(review.rating) AS "Минимальный рейтинг",
            ROUND(AVG(review.rating), 2) AS "Средний рейтинг",
            MAX(review.rating) AS "Максимальный рейтинг"
        FROM phone_model
        JOIN review ON phone_model.model_id = review.model_id
        GROUP BY phone_model.model_id, phone_model.model_name
        ORDER BY phone_model.model_id
        """,
        conn,
    )
