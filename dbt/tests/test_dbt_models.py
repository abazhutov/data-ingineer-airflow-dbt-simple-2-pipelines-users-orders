def test_dim_users_exists(postgres_cursor):
    postgres_cursor.execute(
        "select count(*) from analytics.dim_users"
    )
    assert postgres_cursor.fetchone()[0] >= 0
