import sqlite3
import logging


class Database:

    def get_connection(self):
        return sqlite3.connect("anonbot.db", check_same_thread=False)

    def __init__(self):
        self.conn = self.get_connection()
        self.curr = self.conn.cursor()

    def create_users_table(self):
        SQL = """
        CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id CHAR(100) NOT NULL UNIQUE,
        username CHAR(255),
        full_name CHAR(500),
        date_joined DATETIME
        )
        """
        self.curr.execute(SQL)
        self.conn.commit()
        logging.info("Users table yaratildi")
        return
    

    def is_exist_user(self, user_id):
        SQL = "SELECT id FROM users WHERE user_id = ?"
        self.curr.execute(SQL, (user_id,))
        return bool(self.curr.fetchone())

    
    def register_user(self, user_id, username=None, full_name=None):

        self.create_users_table()

        from datetime import datetime

        now = datetime.now().strftime("%d-%m-%Y %H:%M")

        if not self.is_exist_user(user_id):
            SQL = """
            INSERT INTO users(user_id, username, full_name, date_joined) VALUES (?, ?, ?, ?)
            """
            self.curr.execute(SQL, (user_id, username, full_name, now))
            self.conn.commit()
            logging.info(f"Yangi user: {user_id}")
            return
        
    
    def create_queue_table(self):
        SQL = """
        CREATE TABLE IF NOT EXISTS queue(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id CHAR(100) NOT NULL UNIQUE
        )
        """
        self.curr.execute(SQL)
        self.conn.commit()
        print("Navbat jadvali yaratildi")
    
    def check_user_in_queue(self, user_id):
        self.create_queue_table()
        SQL = "SELECT id FROM queue WHERE user_id=?"
        self.curr.execute(SQL, (user_id,))
        return bool(self.curr.fetchone())

    def add_user_to_queue(self, user_id):

        if not self.check_user_in_queue(user_id):
            SQL = "INSERT INTO queue(user_id) VALUES (?)"
            self.curr.execute(SQL, (user_id,))
            self.conn.commit()

    def get_random_user_from_queue(self, user_id):
        SQL = "SELECT * FROM queue WHERE user_id != ? ORDER BY random() LIMIT 1"
        self.curr.execute(SQL, (user_id,))
        return self.curr.fetchone()
    
    def create_room_table(self):
        SQL = """
        CREATE TABLE IF NOT EXISTS room(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user1 CHAR(100),
            user2 CHAR(100)
        )
        """
        self.curr.execute(SQL)
        self.conn.commit()
    
    def remove_user_from_queue(self, user_id):
        SQL = "DELETE FROM queue WHERE user_id=?"
        self.curr.execute(SQL, (user_id,))
        self.conn.commit()

    def add_users_to_room(self, user1, user2):
        self.remove_user_from_queue(user1)
        self.remove_user_from_queue(user2)
        SQL = "INSERT INTO room(user1, user2) VALUES (?, ?)"
        self.curr.execute(SQL, (user1, user2))
        self.conn.commit()

    def get_user_room(self, user_id):
        SQL = "SELECT * FROM room WHERE user1=? or user2=?"
        self.curr.execute(SQL, (user_id, user_id))
        return self.curr.fetchone()

    def delete_room(self, user_id):
        SQL = "DELETE FROM room WHERE user1=? or user2=?"
        self.curr.execute(SQL, (user_id, user_id))
        self.conn.commit()