# app.py
# this is the main file that starts the website

from flask import Flask, render_template

from models import db

from forms import RegistrationForm

app = Flask(__name__)

# secret key keeps logins secure
app.config["SECRET_KEY"] = "dev-only-change-me"

# tell Flask where the database file is - SQLite keeps it all in one file
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///skilltrack.db"

# connect the database to the app
db.init_app(app)

# create any tables that don't exist yet
with app.app_context():
    db.create_all()

# home page
@app.route("/")
def home():
    return render_template("home.html")

# register page - shows the sign-up form and checks it when submitted
@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegistrationForm()

    # validate_on_submit() is True only when the form was sent AND passed every rule
    if form.validate_on_submit():
        return "Form is valid! (saving to the database comes next step)"

    # first visit, or the form had errors - show the page again with the messages
    return render_template("register.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)