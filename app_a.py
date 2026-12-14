import sqlite3


def get_user(conn, username):
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    return conn.execute(query).fetchone()


def run_expression(expr):
    return eval(expr)
