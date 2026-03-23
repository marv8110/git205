# Imports
from flask import Flask, render_template
from flask_bootstrap import Bootstrap5

# create an instance of Flask
app = Flask(__name__)
# Pass app through bootstrap
bootstrap = Bootstrap5(app)

# route decorator binds a function to a URL
@app.route('/')
def acronym():
    return '<p>Gianna Powers: LMAO, because it is the one she uses the most</p> <p>David Martinez: LOL, because expresses joy.</p>'

@app.route('/wyatt')
def wyatt():
    return render_template('template.html')