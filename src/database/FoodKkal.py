import sqlite3
import os
import sys 
import logging
from utils.helpers import db_safe
from datetime import datetime
from src.database.db_manager import DatabaseManager
from contextlib import closing

logger = logging.getLogger(__name__) # Має бути створений поза класом

class FoodKkalManager(DatabaseManager):
    def __init__(self, db_path = None):
        super().__init__(db_path)
        self.init_db()

    @db_safe
    def init_db(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON")
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS food_kkal (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER,
                mass REAL NOT NULL,
                kkal REAL NOT NULL,
                protein REAL NOT NULL,
                carbs REAL NOT NULL,
                fat REAL NOT NULL,
                date_added TEXT NOT NULL,
                comment TEXT,
                meal_type TEXT,
                FOREIGN KEY (product_id) REFERENCES products_db(id) ON DELETE RESTRICT
            )
        ''')
        conn.commit()
        conn.close()
    
    @db_safe
    def add_product(self, product_id, mass, kkal, protein, carbs, fat, comment=None):
        date_added = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
        with closing(self.get_connection()) as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA foreign_keys = ON")
            cursor.execute('''
                INSERT INTO food_kkal (product_id, mass, kkal, protein, carbs, fat, date_added, comment)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (product_id, mass, kkal, protein, carbs, fat, date_added, comment))
            conn.commit()
        
    @db_safe
    def get_all_products(self):
        with closing(self.get_connection()) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT 
                    f.id,
                    p.product,
                    f.mass,
                    f.kkal,
                    f.protein,
                    f.carbs,
                    f.fat,
                    f.date_added
                FROM food_kkal f 
                JOIN products_db p ON f.product_id = p.id
            """)
            return cursor.fetchall()
        
    @db_safe
    def get_total_calories_today(self, date=None):
        """Потрібно брати дані за конкретний день, а не за всі дні"""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")

        with closing(self.get_connection()) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*), SUM(kkal) AS total_kkal, " \
                                  "SUM(protein) AS total_protein, " \
                                  "SUM(carbs) AS total_sacharidy, " \
                                  "SUM(fat) AS total_fat " \
                            "FROM food_kkal WHERE date(date_added) = date(?)", (date,))
            return cursor.fetchone()
    @db_safe
    def delete_product(self, product_id):
        """Видаляє продукт з бази даних за його ID"""
        with closing(self.get_connection()) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM food_kkal WHERE id = ?", (product_id,)) 
            conn.commit()
    @db_safe
    def get_full_info_by_id(self, record_id):
        """ Отримання всієї інформації про запис """
        with closing(self.get_connection()) as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA foreign_keys = ON")
            cursor.execute("""
                SELECT 
                    f.id,
                    p.product,
                    f.mass,
                    f.kkal, 
                    f.protein, 
                    f.carbs, 
                    f.fat, 
                    f.date_added,
                    f.comment
                FROM food_kkal f
                JOIN products_db p ON f.product_id = p.id
                WHERE f.id = ?
            """,(record_id,))
            return cursor.fetchone()


    @db_safe
    def edit_product(self, record_id, product_id, mass, kkal, protein, carbs, fat, comment=None):
        """Редагує продукт у базі даних за його ID
            - Приймає першим аргументом id запису, щоб редагувати в sql він іде як останім аргументом
        """
        with closing(self.get_connection()) as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA foreign_keys = ON")
            cursor.execute('''
                UPDATE food_kkal
                SET product_id = ?, mass = ?, kkal = ?, protein = ?, carbs = ?, fat = ?, comment = ?
                WHERE id = ?
            ''', (product_id, mass, kkal, protein, carbs, fat, comment, record_id))
            conn.commit()
            return cursor.rowcount > 0 # Повертає True or False 