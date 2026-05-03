from flask import Flask

app = Flask(__name__)
app.config['SECRET_KEY'] = '1b1bdc96eb8dba64b0fc5ae1'

from restaurant import routes 
