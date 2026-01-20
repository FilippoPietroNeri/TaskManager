import pymysql

class DBManager:
    def __init__(self, host, user, password, database, port):
        self.config = {
            'host': host,
            'user': user,
            'password': password,
            'database': database,
            'port': int(port),
            'cursorclass': pymysql.cursors.DictCursor
        }

    def _get_connection(self):
        return pymysql.connect(**self.config)

    def get_all_tasks(self):
        connection = self._get_connection()
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM tasks")
                return cursor.fetchall()
        finally:
            connection.close()

    def add_task(self, title):
        connection = self._get_connection()
        try:
            with connection.cursor() as cursor:
                cursor.execute("INSERT INTO tasks (title) VALUES (%s)", (title,))
            connection.commit()
        finally:
            connection.close()

    def delete_task(self, task_id):
        connection = self._get_connection()
        try:
            with connection.cursor() as cursor:
                cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
            connection.commit()
        finally:
            connection.close()
            
    def create_table(self):
        connection = self._get_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                CREATE TABLE IF NOT EXISTS tasks (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    title VARCHAR(255) NOT NULL,
                    completed BOOLEAN DEFAULT FALSE
                )
                """
                cursor.execute(sql)
            connection.commit()
            print("Tabella 'tasks' verificata/creata con successo.")
        except Exception as e:
            print(f"Errore durante la creazione della tabella: {e}")
        finally:
            connection.close()