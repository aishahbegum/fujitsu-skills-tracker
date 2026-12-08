# models.py
# this file sets up the database tables for the skills tracker.
# each class is one table, and each line inside it is a column.

from flask_sqlalchemy import SQLAlchemy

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