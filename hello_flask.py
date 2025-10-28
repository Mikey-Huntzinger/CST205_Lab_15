# hello_flask.py
from flask import Flask, render_template
from flask_bootstrap import Bootstrap5


# create an instance of Flask
app = Flask(__name__)
bootstrap = Bootstrap5(app)
# route decorator binds a function to a URL
@app.route('/')
def hello():
  s1='<p>Alice: my favorite is SCUBA</p>'
  s2='<p>Kyle: i like GUI</p>'
  s3='<p>Mat: LASER is cool</p>'
  return s1+s2+s3

@app.route('/welcome')
def wc():
  s1 = 'Welcome to my page'
  s2 = 'Have a nice day'
  return s1+s2

# in hello_flask.py
@app.route('/mytemplate')
def t_test():
   return render_template('my_template_1.html')

@app.route('/mikey')
def mikey():
   return render_template('mikey.html')