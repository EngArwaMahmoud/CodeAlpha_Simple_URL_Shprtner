from flask import Flask, render_template, request, redirect
from models import db, URLModel 
from utils import generate_short_code 
import os

app = Flask(__name__)

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'urls.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

#create table at first time
with app.app_context():
    db.create_all()

@app.route("/", methods=['GET', 'POST'])

def index():
    if request.method == 'POST':

        original_url = request.form['long_url']
        
        code = generate_short_code()
        while URLModel.query.filter_by(short_code=code).first():
            code = generate_short_code()
            
        new_link = URLModel(long_url=original_url, short_code=code)
        db.session.add(new_link)
        db.session.commit()
        
        short_link = request.host_url + code
        return render_template("index.html", short_url=short_link)
    return render_template("index.html")

@app.route("/<string:code>")
def redirect_to_url(code):
    link_record = URLModel.query.filter_by(short_code=code).first()

    if link_record:
        return redirect(link_record.long_url)
    else:
        return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)