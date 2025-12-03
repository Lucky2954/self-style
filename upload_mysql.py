import mysql.connector
from mysql.connector import Error

def create_connection():
    #创建mysql数据库连接
    connection = None
    try:
        connection = mysql.connector.connect(
            host = "localhost",
            user = "root",
            passwd = "12345",
            database = "test_db"
        )
        print("连接成功")
    except Error as e:
        print(f"出错了，{e}")
    return connection

# 将数据填入数据表
def insert_data(connection, movie_data):
    cursor = connection.cursor()
    try:
        for movie in movie_data:
            insert_query = "INSERT INTO movie(电影名称,上映年份,制片地区,评分,导演,票房,提交人 ) VALUES (%s,%s,%s,%s,%s,%s,%s)"
            cursor.execute(insert_query,(
                movie['name'],
                movie['year'],
                movie['nation_CN'],
                movie['score'],
                movie['director'],
                movie['number'],
                movie['submit'],
                ))
            connection.commit()
        print("成功插入数据")
    except Error as e:
        print("插入数据错误")
        connection.rollback()
    finally:
        cursor.close()
def main(args):
    pass
    # movie_data = [{'name': '哪吒之魔童闹海', 'year': '2025', 'nation_CN': '中国', 'score': '8.5', 'director': '饺子', 'number': '1467026', 'submit': '小微'}, {'name': '长津湖', 'year': '2021', 'nation_CN': '中国', 'score': '7.6', 'director': '陈凯歌 *', 'number': '577524', 'submit': '小微'}, {'name': '战狼2', 'year': '2017', 'nation_CN': '中国', 'score': '7.1', 'director': '吴京', 'number': '569456', 'submit': '小微'}, {'name': '你好，李焕英', 'year': '2021', 'nation_CN': '中国', 'score': '8.1', 'director': '贾玲', 'number': '541372', 'submit': '小微'}]
    # connection = create_connection()
    # insert_data(connection,movie_data)