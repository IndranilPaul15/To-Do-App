from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"

db = SQLAlchemy(app)


class Todo(db.Model):
    sl = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(300), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.now)

    def __repr__(self):
        return f"{self.sl} - {self.title}"


@app.route("/", methods=["GET", "POST"])
def todo():
    if request.method == "POST":
        title = request.form["title"]
        print("Todo-" + title)
        todo = Todo(title=title)
        db.session.add(todo)
        db.session.commit()
    alltodo = Todo.query.all()
    return render_template("main.html", alltodo=alltodo)


@app.route("/delete/<int:sl>")
def delete(sl):
    todo = Todo.query.filter_by(sl=sl).first()
    db.session.delete(todo)
    db.session.commit()
    return redirect("/")


@app.route("/update/<int:sl>", methods=["GET", "POST"])
def update(sl):
    if request.method == "POST":
        title = request.form["title"]
        print("Todo Update -" + title)
        todo = Todo.query.filter_by(sl=sl).first()
        todo.title=title
        db.session.add(todo)
        db.session.commit()
        return redirect("/")
    todo = Todo.query.filter_by(sl=sl).first()
    return render_template("update.html", todo=todo)


if __name__ == "__main__":
    app.run(debug=True)
