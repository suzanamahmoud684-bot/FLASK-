from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

class Notes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)     
    subtitle = db.Column(db.String(150), nullable=True)  
    text = db.Column(db.Text, nullable=False)            

@app.route('/', methods=['GET', 'POST'])
def diary():
    if request.method == 'POST':
        title = request.form.get('title')
        subtitle = request.form.get('subtitle')
        text = request.form.get('text')
        
        new_note = Notes(title=title, subtitle=subtitle, text=text)
        db.session.add(new_note)
        db.session.commit()
        return redirect(url_for('diary'))
    
    all_notes = Notes.query.all()
    return render_template('index1.html', notes=all_notes)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)  


