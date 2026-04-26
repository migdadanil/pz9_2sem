from database import Database

db = Database()

# READ с фильтрацией - первые 3 студента отсортированные по фамилии
print("--- READ с ORDER BY и LIMIT ---")
rows = db.read("students", order_by="last_name", limit=3)
for row in rows:
    print(row["last_name"], row["first_name"])

# INNER JOIN - предметы с именами учителей
print("\n--- INNER JOIN teachers + subjects ---")
rows = db.inner_join("subjects", "teachers", "teacher_id", "id")
for row in rows:
    print(row["subject_name"], "-", row["last_name"], row["first_name"])

# LEFT JOIN - все предметы, даже без учителя
print("\n--- LEFT JOIN subjects + teachers ---")
rows = db.left_join("subjects", "teachers", "teacher_id", "id")
for row in rows:
    print(row["subject_name"], "-", row.get("last_name", "нет учителя"))

# RIGHT JOIN - все учителя, даже без предмета
print("\n--- RIGHT JOIN subjects + teachers ---")
rows = db.right_join("subjects", "teachers", "teacher_id", "id")
for row in rows:
    print(row.get("subject_name", "нет предмета"), "-", row["last_name"])

# UNION - объединяем имена студентов и учителей
print("\n--- UNION students + teachers ---")
rows = db.union(
    "SELECT first_name, last_name FROM students",
    "SELECT first_name, last_name FROM teachers",
)
for row in rows:
    print(row["first_name"], row["last_name"])

db.close()
