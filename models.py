# models.py
# this file sets up the database tables for the skills tracker.
# each class is one table, and each line inside it is a column.

from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

# db is the connection to the database - every table uses it
db = SQLAlchemy()


# skills table - the list of skills people can pick from (e.g. Python, AWS)
class Skill(db.Model):
    # id gives each skill its own number (1,2,3...) so we can tell them apart
    id = db.Column(db.Integer, primary_key=True)

    # name of the skill - text, max 80 chars
    name = db.Column(db.String(80))

    # what group the skill belongs to, e.g. "Cloud" or "Development"
    category = db.Column(db.String(40))


# user table - one row for each employee who signs up
class User(UserMixin, db.Model):
    # each user gets their own number
    id = db.Column(db.Integer, primary_key=True)

    # nullable=False means this field can't be left empty
    full_name = db.Column(db.String(100), nullable=False)

    # unique=True stops two people signing up with the same email
    email = db.Column(db.String(120), unique=True, nullable=False)

    # the password is stored scrambled (hashed), never as the real password
    password_hash = db.Column(db.String(255), nullable=False)

    job_title = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(60), nullable=False)

    # everyone starts as an "employee" - admins are set separately
    role = db.Column(db.String(20), default="employee")

    def set_password(self, password):
        # scramble the password before saving it
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        # compare a typed password with the scrambled one - gives True or False
        return check_password_hash(self.password_hash, password)