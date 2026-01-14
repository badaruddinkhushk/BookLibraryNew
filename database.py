import sqlite3 as sql

sql_createtablebooks = """
CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title VARCHAR(250) NOT NULL UNIQUE,
    author VARCHAR(250) NOT NULL UNIQUE,
    rating FLOAT NOT NULL)
"""

sql_insertvalues = """
"""
# '''INSERT INTO BOOKS VALUES('02','Cryptography and Information Security','V.K Pachghare','9.5');
# INSERT INTO BOOKS VALUES('02','Harry Potter2','J.K Rowling2','8.5');
# INSERT INTO BOOKS VALUES('03','Harry Potter3','J.K Rowling3','7.5');
# """

conn = sql.connect("newBook_Collections.db")

cur = conn.cursor()
print(cur)


# try:
#     if cur.execute(sql_insertvalues):
#         conn.commit()
#         print('Record Inserted.')
#         print('Executed query')
# except sql.OperationalError as Error:
#     print('Error:'+str(Error))