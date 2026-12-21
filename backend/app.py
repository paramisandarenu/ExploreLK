
from flask import Flask, jsonify
from models.db import get_db_connection

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "project": "ExploreLK",
        "message": "Welcome to ExploreLK API!",
        "status": "Running"
    })


@app.route("/api/health")
def health_check():
    return jsonify({
        "status": "success",
        "message": "ExploreLK backend is working correctly."
    })


@app.route("/api/test-db")
def test_database():
    connection = get_db_connection()

    if connection is None:
        return jsonify({
            "status": "error",
            "message": "Database connection failed."
        }), 500

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE()")
        database_name = cursor.fetchone()[0]

        cursor.close()

        return jsonify({
            "status": "success",
            "message": "MySQL database connected successfully!",
            "database": database_name
        })

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        connection.close()


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
