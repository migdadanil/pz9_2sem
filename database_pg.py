import psycopg2
import psycopg2.extras


class DatabasePG:
    def __init__(self, host, port, database, user, password):
        self.connection = psycopg2.connect(
            host=host, port=port, database=database, user=user, password=password
        )
        self.cursor = self.connection.cursor(
            cursor_factory=psycopg2.extras.RealDictCursor
        )

    def create(self, table, data):
        columns = ", ".join(data.keys())
        values = ", ".join(["%s"] * len(data))
        query = f"INSERT INTO {table} ({columns}) VALUES ({values}) RETURNING id"
        self.cursor.execute(query, list(data.values()))
        self.connection.commit()
        return self.cursor.fetchone()["id"]

    def read(self, table, condition=None, order_by=None, limit=None):
        query = f"SELECT * FROM {table}"
        if condition:
            query += f" WHERE {condition}"
        if order_by:
            query += f" ORDER BY {order_by}"
        if limit:
            query += f" LIMIT {limit}"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def update(self, table, data, condition):
        set_clause = ", ".join([f"{k} = %s" for k in data.keys()])
        query = f"UPDATE {table} SET {set_clause} WHERE {condition}"
        self.cursor.execute(query, list(data.values()))
        self.connection.commit()

    def delete(self, table, condition):
        query = f"DELETE FROM {table} WHERE {condition}"
        self.cursor.execute(query)
        self.connection.commit()

    def inner_join(self, table1, table2, key1, key2, condition=None):
        query = f"SELECT * FROM {table1} INNER JOIN {table2} ON {table1}.{key1} = {table2}.{key2}"
        if condition:
            query += f" WHERE {condition}"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def left_join(self, table1, table2, key1, key2, condition=None):
        query = f"SELECT * FROM {table1} LEFT JOIN {table2} ON {table1}.{key1} = {table2}.{key2}"
        if condition:
            query += f" WHERE {condition}"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def right_join(self, table1, table2, key1, key2, condition=None):
        query = f"SELECT * FROM {table1} RIGHT JOIN {table2} ON {table1}.{key1} = {table2}.{key2}"
        if condition:
            query += f" WHERE {condition}"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def union(self, query1, query2):
        query = f"{query1} UNION {query2}"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def close(self):
        self.cursor.close()
        self.connection.close()
