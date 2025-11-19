from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "your_secret_key"

# Liste des tâches (en mémoire)
tasks = [
    {"id": 1, "title": "Acheter du pain", "done": False},
    {"id": 2, "title": "Réviser Flask", "done": True},
]

next_id = 3  # prochain ID disponible

# Route principale /
@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)


# Route d’ajout /add (POST)
@app.route("/add", methods=["POST"])
def add_task():
    global next_id

    title = request.form.get("title", "").strip()

    if not title:
        flash("Le titre ne doit pas être vide.", "error")
        return redirect(url_for("index"))

    tasks.append({
        "id": next_id,
        "title": title,
        "done": False
    })

    next_id += 1

    flash("Tâche ajoutée avec succès.", "success")
    return redirect(url_for("index"))


# Route pour marquer une tâche terminée
@app.route("/done/<int:task_id>")
def done(task_id):
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            flash("Tâche marquée comme terminée.", "success")
            break
    return redirect(url_for("index"))


# Route de suppression
@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    flash("Tâche supprimée.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
