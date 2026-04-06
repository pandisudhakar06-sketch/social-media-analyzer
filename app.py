import sqlite3

conn = sqlite3.connect("social.db")
cursor = conn.cursor()

# Create tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS posts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    caption TEXT,
    likes INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    post_id INTEGER,
    comment TEXT
)
""")

def add_post():
    user = input("Enter username: ")
    caption = input("Enter caption: ")
    likes = int(input("Enter likes: "))

    cursor.execute("INSERT INTO posts (username, caption, likes) VALUES (?, ?, ?)",
                   (user, caption, likes))
    conn.commit()
    print("Post added!")

def add_comment():
    post_id = int(input("Enter post ID: "))
    comment = input("Enter comment: ")

    cursor.execute("INSERT INTO comments (post_id, comment) VALUES (?, ?)",
                   (post_id, comment))
    conn.commit()
    print("Comment added!")

def view_posts():
    cursor.execute("SELECT * FROM posts")
    posts = cursor.fetchall()

    for post in posts:
        print("\nPost ID:", post[0])
        print("User:", post[1])
        print("Caption:", post[2])
        print("Likes:", post[3])

        cursor.execute("SELECT comment FROM comments WHERE post_id=?", (post[0],))
        comments = cursor.fetchall()

        print("Comments:")
        for c in comments:
            print("-", c[0])

def most_liked():
    cursor.execute("SELECT * FROM posts ORDER BY likes DESC LIMIT 1")
    print("Most liked post:", cursor.fetchone())

def most_active_user():
    cursor.execute("""
    SELECT username, COUNT(*) 
    FROM posts 
    GROUP BY username 
    ORDER BY COUNT(*) DESC 
    LIMIT 1
    """)
    print("Most active user:", cursor.fetchone())

while True:
    print("\n1.Add Post\n2.Add Comment\n3.View Posts\n4.Most Liked\n5.Active User\n6.Exit")
    ch = input("Choice: ")

    if ch == '1':
        add_post()
    elif ch == '2':
        add_comment()
    elif ch == '3':
        view_posts()
    elif ch == '4':
        most_liked()
    elif ch == '5':
        most_active_user()
    elif ch == '6':
        break