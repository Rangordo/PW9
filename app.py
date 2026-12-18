
# ============================================================
# CYBERNEWS - FLASK APPLICATION
# ============================================================

# IMPORTS

from flask import Flask, render_template, abort

from database import (
    init_db,
    get_all_articles,
    get_article_by_id
)


# CONFIGURATION

app = Flask(__name__)


# DATABASE INITIALIZATION

init_db()


# ROUTES

@app.route("/")
def home():

    articles = get_all_articles()

    return render_template(
        "index.html",
        articles=articles
    )


@app.route("/article/<int:article_id>")
def article_detail(article_id):

    article = get_article_by_id(article_id)

    if article is None:
        abort(404)

    return render_template(
        "article.html",
        article=article
    )

# ERROR HANDLERS

@app.errorhandler(404)
def page_not_found(error):

    return render_template("404.html"), 404


# MAIN

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
