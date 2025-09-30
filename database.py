from sqlite3 import connect, Connection


class Database:
    _conn: Connection

    def __init__(self, database: str):
        self._conn = connect(database)
        self.execute_up()

    def insert_ingredient(self, ingredient_name: str):
        cursor = self._conn.cursor()
        cursor.execute(f"INSERT INTO ingredients (ingredient_name) VALUES ('{ingredient_name}')")
        self._conn.commit()
        cursor.close()

    def insert_substitution(self, ing1: int, ing2: int):
        cursor = self._conn.cursor()
        cursor.execute(f"INSERT INTO substitutions (ingredient_1, ingredient_2) VALUES ({ing1}, {ing2})")
        self._conn.commit()

    def execute_up(self):
        cursor = self._conn.cursor()

        with open("up.sql", "r") as f:
            commands = f.read().split(";")
            for command in commands:
                cursor.execute(command)
