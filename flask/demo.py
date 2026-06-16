from flask import Flask ,request

"""
This this tell the file we are using to the flask constructor 
and return an object
"""
app = Flask(__name__)

print("hello")
print(__name__)

"""
A decorator
"""
@app.route("/")
def home():
    return "hello this is my first API"

@app.route("/contact")
def contact():
    return "Thank u for contacting us "

"""
Convert the dict into JSON
"""
@app.route("/first")
def first():
    return {
        "message":"Welcome to the API",
        "Status":"Success",
        "version":1.0
    }
"""
Ensure user does not trigger the post request ,just by visiting the urls
"""
@app.route("/data", methods=["GET", "POST"])
def handle_data():
    if request.method == "POST":
        return {"message": "You sent a POST request", "data": request.json}
    else:
        return {"message": "You sent a GET request"}
    
"""
Tells the server whats exactly item we are looking for
"""
@app.route("/user/<username>")
def show_user_profile(username):
    # 'username' is passed from the URL into the function
    return {"user": username, "status": "active"}

"""
* Automatic casting
* input validation
"""
@app.route("/book/<int:book_id>")
def get_book(book_id):
    return{
        "book_id":book_id,
        "title":"Learning Flask",
        "author":"akka"
    }
@app.route("/library/book/<int:book_id>")
def book_info(book_id):
    return {
        "book_id":book_id,
        "Title":"The Mermaid"

    }
"""
Lets Simulate a databaase search using list of dict
"""
books = [
    {"id": 1, "title": "The Mermaid", "author": "The villan"},
    {"id": 2, "title": "The Automatic Habit", "author": "Unknown"}
]

@app.route("/library/database/<int:book_id>")
def book_infos(book_id):
    for book in books:
        if book["id"] == book_id:
            return book
    
    return {"error": "Book not found"}, 404


"""
Lets add new data using post request
1. reterive data
2. Validation 
3. create object
4. appending the object
5. return the books (201)"""

@app.route("/library/database/add_book",methods=['POST'])
def add_book():
    new_book=request.json
    if "title" not in new_book or "author" not in new_book:
        return {"error":"Missing title/author"},400
    new_id=len(books)+1
    new_book={
        "id":new_id,
        "author":new_book["author"],
        "title":new_book["title"]
    }
    books.append(new_book)
    return new_book,201

"""
Lets Perform The deletion operations
Just create a new list ,with status ok
"""
@app.route("/library/database/delete_book/<int:book_id>",methods=["DELETE"])
def delete_book(book_id):
    for book in books:
        if book["id"]==book_id:
            books.remove(book)
            return{"message":"Book deleted Successfully"},200
    return {"error":"Unable to fetch book0"},404
"""
Lets Perform the Put request
"""
@app.route("/library/database/update_book/<int:book_id>",methods=["PUT"])
def update_book(book_id):
    new_data=request.json
    for book in books:
        if book["id"]==book_id:
            # check first if not
            book["title"]=new_data.get("title",book["title"])
            book["author"]=new_data.get("author",book["author"])
            return {"message":"updated Successfully","book":book},200
    return {"error":"Error Updating Book"},404
"""
Ensure the system restarts if debug 
"""
if __name__== "__main__":
    app.run(debug=True)

