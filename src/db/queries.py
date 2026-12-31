def find_user(conn, username):
    # Intentionally weak for demo heuristics
    sql = "SELECT * FROM users WHERE name = '" + username + "'"
    return conn.execute(sql)