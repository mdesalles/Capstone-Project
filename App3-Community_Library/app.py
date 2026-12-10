
from flask import Flask, render_template, request

app = Flask(__name__)

# Sample book information
books = [
    {
        "title": "The Midnight Library",
        "author": "Matt Haig",
        "genre": "Fiction",
        "audience": "Adults",
        "description": "A thought-provoking story about choices and second chances.",
        "status": "Popular"
    },
    {
        "title": "The Wild Robot",
        "author": "Peter Brown",
        "genre": "Adventure",
        "audience": "Children",
        "description": "An exciting adventure about a robot living in the wilderness.",
        "status": "Popular"
    },
    {
        "title": "The House in the Cerulean Sea",
        "author": "TJ Klune",
        "genre": "Fantasy",
        "audience": "Adults",
        "description": "A heartwarming fantasy about family and belonging.",
        "status": "Upcoming"
    },
    {
        "title": "Front Desk",
        "author": "Kelly Yang",
        "genre": "Fiction",
        "audience": "Teens",
        "description": "A story about friendship, family, and following your dreams.",
        "status": "Popular"
    },
    {
        "title": "The Very Hungry Caterpillar",
        "author": "Eric Carle",
        "genre": "Picture Books",
        "audience": "Children",
        "description": "A beloved picture book for young readers.",
        "status": "Popular"
    }
]

# Monthly library events
events = [
    {
        "name": "Community Book Club",
        "date": "December 12",
        "time": "5:00 PM",
        "description": "Join neighbors to discuss this month's featured novel.",
        "audience": "Adults"
    },
    {
        "name": "Winter Art Competition",
        "date": "December 18",
        "time": "3:00 PM",
        "description": "Show off your creativity with a winter-themed artwork.",
        "audience": "All Ages"
    },
    {
        "name": "Saturday Storytime",
        "date": "December 20",
        "time": "10:30 AM",
        "description": "Enjoy fun stories, songs, and activities for young children.",
        "audience": "Children"
    }
]


# Home page
@app.route("/")
def index():
    popular_books = [book for book in books
                     if book["status"] == "Popular"]

    return render_template(
        "index.html",
        popular_books=popular_books,
        events=events
    )


# Books page
@app.route("/books")
def books_page():
    genre = request.args.get("genre", "All")

    if genre == "All":
        filtered_books = books
    else:
        filtered_books = [
            book for book in books
            if book["genre"] == genre
        ]

    genres = sorted(set(book["genre"] for book in books))

    return render_template(
        "books.html",
        books=filtered_books,
        genres=genres,
        selected_genre=genre
    )


# Events page
@app.route("/events")
def events_page():
    return render_template("events.html", events=events)


# Registration page
@app.route("/register", methods=["GET", "POST"])
def register():
    message = None

    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        event_name = request.form.get("event")

        if name and email and event_name:
            message = (
                f"Thank you, {name}! "
                f"You have registered for {event_name}. "
                f"A confirmation can be sent to {email}."
            )
        else:
            message = "Please complete all fields."

    return render_template("register.html", message=message)


if __name__ == "__main__":
    app.run(debug=True)
