import pandas as pd


def get_reviews(
    conn,
    p_title="",
    p_country="",
    p_brand="",
    p_model="",
    p_sort="review_id",
    p_direction="asc",
):
    query = """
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
    WHERE true
    """

    conditions = []
    params = {}

    conditions.append("review_text LIKE :p_title")
    params["p_title"] = f"%{p_title}%"

    if p_country != "" and p_country != "Все страны":
        conditions.append("country_name = :p_country")
        params["p_country"] = p_country

    if p_brand != "" and p_brand != "Все бренды":
        conditions.append("brand_name = :p_brand")
        params["p_brand"] = p_brand

    if p_model != "" and p_model != "Все модели":
        model_name = p_model.split(" (")[0]
        conditions.append("model_name = :p_model")
        params["p_model"] = model_name

    query += " AND " + " AND ".join(conditions)

    allowed_sorts = {
        "review_id": "review_id",
        "customer_name": "customer_name",
        "country_name": "country_name",
        "brand_name": "brand_name",
        "model_name": "model_name",
        "rating": "rating",
        "review_text": "review_text",
    }
    sort_col = allowed_sorts.get(p_sort, "review_id")
    direction = "desc" if p_direction == "desc" else "asc"

    query += f" ORDER BY {sort_col} {direction}"
    query += " LIMIT 500"

    return pd.read_sql(query, conn, params=params)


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
