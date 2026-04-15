# import statements
from flask import Flask

app = Flask(__name__)  # creating the app instance

#todo
@app.route("/my_name")
def my_name():
    return "<h3>Winnie "" Among</h3>"


# # app decorator
# @app.route('/')
# def home():
#     return '<h2> Welcom to Flask mastery crush course</h2>'


if __name__ == '__main__':
    app.run(debug = True)
