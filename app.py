from flask import Flask, render_template, request
from dictionary_data import dictionary_data
import difflib

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    suggestion = None
    if request.method == "POST":
        word = request.form.get("word").lower()
        result = dictionary_data.get(word)

        if not result:
            close_matches = difflib.get_close_matches(word, dictionary_data.keys(), n=1, cutoff=0.6)
            if close_matches:
                suggestion = close_matches[0]

    return render_template("index.html", result=result, suggestion=suggestion)

if __name__ == "__main__":
    app.run(debug=True)
