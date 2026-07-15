import sqlite3
DATABASE="students.db"
def connect():
    connection=sqlite3.connect(DATABASE)
    return connection
def create_table():
    connection=connect()
    cursor=connection.cursor()
    cursor.execute("""create table if not exist students(
                   CREATE TABLE students(
                   ID integer PRIMARY KEY AUTOINCREMENT,
                   Name TEXT not null,
                   Age integer not null,
                   Department TEXT not null,
                   Year integer not null,
                   email TEXT unique not null,
                   Phone TEXT,
                   Marks REAL,
                   Attendance REAL,
                   Created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);)
                   """)
    connection.commit()
    connection.close()

def add_student(name,age,department,year,email,phone,marks,attendance):
    connection=connect()
    cursor=connection.cursor()
    cursor.execute("""insert into students (name,age,department,year,email,phone,marks,attendance) 
                   values (?,?,?,?,?,?,?,?)""",
                   (name,age,department,year,email,phone,marks,attendance))
    connection.commit()
    connection.close()

def get_student(id):
    connection=connect()
    cursor=connection.cursor()
    cursor.execute("""select * from students where id=?""",(id,))
    student=cursor.fetchone()
    connection.close()
    return student

def get_all_students():
    connection=connect()
    cursor=connection.cursor()
    cursor.execute("""select *from students""")
    students=cursor.fetchall()
    connection.close()
    return students

def edit_student(id,name,age,department,year,email,phone,marks,attendance):
    connection=connect()
    cursor=connection.cursor()
    cursor.execute("""update students set name=?,age=?,department=?,year=?,email=?,
                   phone=?,marks=?,attendance=? where ID=?""",
                   (name,age,department,year,email,phone,marks,attendance,id))
    connection.commit()
    connection.close()

def delete_student(id):
    connection=connect()
    cursor=connection.cursor()
    cursor.execute("""delete from students where ID=?""",(id,))
    connection.commit()
    connection.close()

def st_statistics():
    connection=connect()
    cursor=connection.cursor()
    cursor.execute("""
        SELECT
            COUNT(*),
            AVG(marks),
            MAX(marks),
            MIN(marks),
            AVG(attendance)
        FROM students
    """)
    statistics = cursor.fetchone()
    connection.close()
    return statistics

def st_search(name):
    connection=connect()
    cursor=connection.cursor()
    search="%"+ name +"%"
    cursor.execute("""select * from students where name like ?""",(search,))
    students=cursor.fetchall()
    connection.close()
    return students
