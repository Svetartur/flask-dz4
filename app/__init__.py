from flask import Flask
from app.controllers.article_controller import ArticleController

def create_app():
    app = Flask(__name__, template_folder="views/templates")
    app.secret_key = "articles-app-key"
    controller = ArticleController()

    @app.route("/")
    def index():
        return controller.index()

    @app.route("/articles", methods=["POST"])
    def store():
        return controller.store()

    @app.route("/articles/<int:article_id>/delete", methods=["POST"])
    def delete(article_id):
        return controller.delete(article_id)

    return app
