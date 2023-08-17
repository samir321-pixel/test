import mysql.connector

db_config = {
    "username": "inter_user",
    "password": "inter_password",
    "host": "db4free.net",
    "port": 3306,
    "database": "test_inter"
}


class MYSQLDatabase:
    def __init__(self, db_config):
        self.db_config = db_config
        self.db = None
        self.cursor = None

    def connect(self):
        self.db = mysql.connector.connect(host=db_config["host"], user=db_config["username"],
                                          password=db_config["password"],
                                          database=db_config["database"])
        self.cursor = self.db.cursor()

    def show_table(self):
        try:
            self.cursor.execute("SELECT * from student_table")
            result = self.cursor.fetchall()
            print(result)
            # for table in result:
            #     print(table[)
        except Exception as e:
            print(e, "error")

    def calculate_distinct(self):
        try:
            self.cursor.execute("SELECT DISTINCT age from student_table")
            ages = self.cursor.fetchall()
            total = len(ages)
            self.cursor.execute("SELECT COUNT(*) from student_table")
            total_rows = self.cursor.fetchone()[0]
            percentage = (total / total_rows) * 100
            return percentage
        except  Exception as e:
            print(e)

    def unique_percentage(self):
        try:
            self.cursor.execute("SELECT age, COUNT(*) as count from student_table GROUP by age")
            age_counts = self.cursor.fetchall()
            self.cursor.execute("SELECT COUNT(*) from student_table")
            total_rows = self.cursor.fetchone()[0]
            unique_age_percentage = 0.0

            for age, count in age_counts:
                if count == 1:
                    unique_age_percentage += (1 / total_rows) * 100
            return unique_age_percentage
        except mysql.connector.Error as e:
            print(e)


database = MYSQLDatabase(db_config=db_config)
database.connect()
database.show_table()
result = database.calculate_distinct()
# print(result)
result2 = database.unique_percentage()
print(result2)