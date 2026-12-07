import os
from pymongo import MongoClient

MONGO_URI = os.getenv("MONGO_URI", "mongodb://admin:admin123@localhost:27017/ticket_db")
client = MongoClient(MONGO_URI)
db = client.get_default_database()  # подключится к ticket_db из URI
book_texts = db.book_texts


def save_book_text(book_id, title, content):
    """Сохранить текст книги в MongoDB"""
    return book_texts.insert_one({
        "book_id": book_id,
        "title": title,
        "content": content
    })


def search_books(query, limit=10):
    """Поиск по текстам книг (требуется текстовый индекс)"""
    return list(book_texts.find(
        {"$text": {"$search": query}},
        {"score": {"$meta": "textScore"}}
    ).sort([("score", {"$meta": "textScore"})]).limit(limit))