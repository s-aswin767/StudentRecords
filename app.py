from flask import Flask,request,redirect,render_template
from database import add_student,get_student,get_all_students,edit_student,delete_student,st_statistics,st_search
app=Flask(__name__)
app.secret_key="strecordskey"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add",methods=["GET","POST"])
def add():
    if request.method=="POST":
       name = request.form["name"]
       age = int(request.form["age"])
       department = request.form["department"]
       year = int(request.form["year"])
       email = request.form["email"]
       phone = request.form["phoneno"]
       marks = int(request.form["marks"])
       attendance =int(request.form["attendance"])
       add_student(name,age,department,year,email,phone,marks,attendance)
       return redirect("/students")
    else:
        return render_template("add.html")
    
@app.route("/profile/<int:id>",methods=["GET","POST"])
def profile(id):
    student=get_student(id)
    return render_template("profile.html",student=student)

@app.route("/students",methods=["GET"])
def show_students():
    search=request.args.get("stname")
    if search:
        students=st_search(search)
        return render_template("students.html",students=students)
    else:
        students=get_all_students()
        return render_template("students.html",students=students)

@app.route("/edit/<int:id>",methods=["GET","POST"])
def edit(id):
    if request.method=="GET":
        student=get_student(id)
        return render_template("edit.html",student=student)
    else:
       name = request.form["name"]
       age = int(request.form["age"])
       department = request.form["department"]
       year = int(request.form["year"])
       email = request.form["email"]
       phone = request.form["phone"]
       marks = int(request.form["marks"])
       attendance =int(request.form["attendance"])
       edit_student(id,name,age,department,year,email,phone,marks,attendance)
       return redirect("/students")

@app.route("/delete/<int:id>",methods=["GET","POST"])
def delete(id):
    delete_student(id)
    return redirect("/students")

@app.route("/statistics",methods=["GET","POST"])
def statistic():
    statistics=st_statistics()
    return render_template("statistics.html",statistics=statistics)

if __name__=="__main__":
    app.run(debug=True)
