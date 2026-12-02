from sqlalchemy import text

def buscar_usuario_como_vampi(db, username):
    user_query = f"SELECT * FROM users WHERE username = '{username}'"
    # ruleid: sql-parametrico-u-orm
    return db.session.execute(text(user_query))

def buscar_usuario_fstring_directo(db, username):
    # ruleid: sql-parametrico-u-orm
    return db.session.execute(text(f"SELECT * FROM users WHERE username = '{username}'"))

def buscar_usuario_porcentaje(cursor, username):
    # ruleid: sql-parametrico-u-orm
    cursor.execute("SELECT * FROM users WHERE username = '%s'" % username)

def buscar_usuario_format(db, username):
    consulta = "SELECT * FROM users WHERE username = '{}'".format(username)
    # ruleid: sql-parametrico-u-orm
    return db.session.execute(text(consulta))

def buscar_usuario_concatenado(cursor, username):
    # ruleid: sql-parametrico-u-orm
    cursor.execute("SELECT * FROM users WHERE username = '" + username + "'")

def buscar_usuario_parametrizado(db, username):
    # ok: sql-parametrico-u-orm
    return db.session.execute(text("SELECT * FROM users WHERE username = :u"), {"u": username})

def buscar_usuario_cursor_parametrizado(cursor, username):
    # ok: sql-parametrico-u-orm
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))

def buscar_usuario_orm(User, username):
    # ok: sql-parametrico-u-orm
    return User.query.filter_by(username=username).first()
