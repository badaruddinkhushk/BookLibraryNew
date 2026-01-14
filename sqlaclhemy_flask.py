from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from sqlalchemy import Integer,Float,String
import os


class Base(DeclarativeBase):
    pass


db=SQLAlchemy(model_class=Base)


class Books(db.Model):
    id:Mapped[int]=mapped_column(primary_key = True,nullable=False,unique=True)
    title:Mapped[str]=mapped_column(String(255),nullable=False,unique=True)
    author:Mapped[str]=mapped_column(String(255),nullable=False,unique=True)
    rating:Mapped[float]=mapped_column(String(255),nullable=False)


app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get('DB_URL',"sqlite:///Book_Collections.db")
db.init_app(app)



def add_record(add_id,add_title,add_author,add_rating):
    with app.app_context():
    # inserting data into database...
        new_book = Books(id=add_id,title=add_title,author=add_author,rating=add_rating)
        db.session.add(new_book)
        db.session.commit()

def show_records():
    #fetching data:
    with app.app_context():
        all_books = db.session.execute(db.select(Books).order_by(Books.id))
        results = all_books.scalars()
        results= results.all()
        return results

def update_record(book_id,new_rating):
    # #update the record
    with app.app_context():
        all_books_update= db.session.execute(db.select(Books).where(Books.id==book_id)).scalar()
        all_books_update.rating=new_rating
        db.session.commit()

def delete_record(book_id):
    with app.app_context():
        all_books_delete= db.session.execute(db.select(Books).where(Books.id==book_id)).scalar()
        db.session.delete(all_books_delete)
        db.session.commit()



with app.app_context():
    db.create_all()


