from flask import render_template, request, redirect, url_for, flash
from app.models.article import ArticleModel

class ArticleController:
    def __init__(self):
        self.model = ArticleModel()

    def index(self):
        return render_template("articles/index.html", articles=self.model.get_all())

    def store(self):
        if self.model.add(request.form.get("title", ""), request.form.get("text", "")):
            flash("Статья добавлена", "success")
        else:
            flash("Заполните оба поля", "error")
        return redirect(url_for("index"))

    def delete(self, article_id):
        if self.model.delete(article_id):
            flash("Статья удалена", "success")
        else:
            flash("Статья не найдена", "error")
        return redirect(url_for("index"))
