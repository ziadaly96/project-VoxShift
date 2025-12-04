import csv
from flask import render_template


with open("static/data/languages.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    LANGUAGES = list(reader)
    names = []
    for lang in LANGUAGES:
        names.append(lang["language"])


def lookup(language):
    for lang in LANGUAGES:
        if lang["language"] == language.lower().strip():
            return lang["code"]
    return None


def validate(name):
    extentions = {"mp4"}
    if "." in name and name.rsplit(".", 1)[1].lower() in extentions:
        return True
    return False


def apology(message, error_type):
    return render_template("apology.html", MESSAGE = message, ERROR = error_type)
