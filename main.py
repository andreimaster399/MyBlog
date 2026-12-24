from flask import Flask
import random
app = Flask(__name__)


@app.route('/')
def hello():
    file = open("hub.html")
    code = file.read()
    return code
@app.route('/post1')
def hello2():
    file = open("index.html")
    code = file.read()
    return code
@app.route('/post2')
def hello3():
    file = open("index2.html")
    code = file.read()
    return code
@app.route('/post3')
def hello4():
    file = open("index3.html")
    code = file.read()
    return code

app.run(debug=True)