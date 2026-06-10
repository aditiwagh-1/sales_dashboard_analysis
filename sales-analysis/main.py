from flask import Flask
import mysql.connector

app = Flask(__name__)


db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Admin",
    database="sales_dashboard"
)

print("Connected Successfully!")


# text reading data 
# cursor = db.cursor()
# cursor.execute("SELECT * FROM sales")
# rows = cursor.fetchall()

# for row in rows:
#     print(row)


cursor = db.cursor()

@app.route("/")
def home():
    cursor.execute("SELECT * FROM sales")
    data = cursor.fetchall()
    return str(data)

if __name__ == "__main__":
    app.run(debug=True)