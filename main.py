from flask import Flask,render_template,request,redirect
import sqlaclhemy_flask as flasksql
import os



app = Flask(__name__)
api.config['SECRET_KEY']=os.environ.get("FLASK_KEY")


all_books=[]


@app.route('/home')
def index_page():
    all_books=flasksql.show_records()
    return render_template('homepage.html',books=all_books)

@app.route('/add',methods=['GET','POST'])
def add_book():
    if request.method == 'POST':
        book_id = request.form['id_book']
        book_title = request.form['title']
        book_author = request.form['author']
        book_rating = request.form['rating']
        flasksql.add_record(book_id,book_title,book_author,book_rating)
        return redirect('/home')
    return render_template('add_book.html')

@app.route('/edit/<int:id>',methods=["GET","POST"])
def edit_rating(id):  
    if request.method == "POST":
        book_id = f'{id}'
        book_rating=request.form['new_rating']
        flasksql.update_record(book_id,book_rating)
        return redirect('/home')
    all_books=flasksql.show_records()
    return render_template("editrecord.html",books=all_books,book_id=id)  

@app.route('/<int:delete_id>',methods=["GET"])
def delete_book(delete_id):
    flasksql.delete_record(delete_id)
    return redirect('/home')


if __name__=="__main__":
    app.run(debug=True)





