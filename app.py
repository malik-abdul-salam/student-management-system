import os
from flask import Flask, request, redirect, render_template_string
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///students.db")
db = SQLAlchemy(app)


class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    course = db.Column(db.String(100), nullable=False)


PAGE = """
<h1>Student Management System v2</h1>
<h3>Add student</h3>
<form method="post" action="/add">
  <input name="name" placeholder="Name" required>
  <input name="course" placeholder="Course" required>
  <button>Add</button>
</form>
<h3>All students</h3>
{% for s in students %}
  <form method="post" action="/update/{{ s.id }}" style="display:inline">
    {{ s.id }}.
    <input name="name" value="{{ s.name }}" required>
    <input name="course" value="{{ s.course }}" required>
    <button>Update</button>
  </form>
  <form method="post" action="/delete/{{ s.id }}" style="display:inline">
    <button>Delete</button>
  </form>
  <br>
{% else %}
  <p>No students yet.</p>
{% endfor %}
"""


@app.route("/")
def index():
    students = Student.query.order_by(Student.id).all()
    return render_template_string(PAGE, students=students)


@app.route("/add", methods=["POST"])
def add():
    db.session.add(Student(name=request.form["name"], course=request.form["course"]))
    db.session.commit()
    return redirect("/")


@app.route("/update/<int:student_id>", methods=["POST"])
def update(student_id):
    student = db.get_or_404(Student, student_id)
    student.name = request.form["name"]
    student.course = request.form["course"]
    db.session.commit()
    return redirect("/")


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete(student_id):
    db.session.delete(db.get_or_404(Student, student_id))
    db.session.commit()
    return redirect("/")


with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
