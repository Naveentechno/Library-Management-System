import sqlite3
from datetime import datetime, timedelta
import hashlib

class DatabaseOperations:
    def __init__(self, db_name='library.db'):
        self.db_name = db_name
        self.init_database()
    
    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_name)
    
    def init_database(self):
        """Initialize database tables if they don't exist"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Create users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                role TEXT NOT NULL,
                created_date DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create books table with enhanced fields
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                book_id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                publication TEXT,
                year INTEGER,
                price REAL DEFAULT 0.0,
                available BOOLEAN DEFAULT 1,
                stock_quantity INTEGER DEFAULT 1,
                created_date DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create students table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                course TEXT,
                year INTEGER,
                contact TEXT,
                email TEXT,
                registration_date DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create issues table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS issues (
                issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER,
                student_id INTEGER,
                issue_date DATE,
                due_date DATE,
                return_date DATE,
                fine REAL DEFAULT 0,
                FOREIGN KEY (book_id) REFERENCES books (book_id),
                FOREIGN KEY (student_id) REFERENCES students (student_id)
            )
        ''')
        
        # Create transactions table for buy/sell
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER,
                transaction_type TEXT NOT NULL,
                quantity INTEGER DEFAULT 1,
                price REAL NOT NULL,
                vendor_buyer TEXT,
                transaction_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                notes TEXT,
                FOREIGN KEY (book_id) REFERENCES books (book_id)
            )
        ''')
        
        # Insert default admin user if not exists
        cursor.execute("SELECT * FROM users WHERE username = 'admin'")
        if not cursor.fetchone():
            admin_password = hashlib.sha256('admin123'.encode()).hexdigest()
            cursor.execute('''
                INSERT INTO users (username, password, role) 
                VALUES (?, ?, ?)
            ''', ('admin', admin_password, 'Admin'))
        
        conn.commit()
        conn.close()
    
    # Book Operations
    def add_book(self, title, author, publication, year, price, stock_quantity=1):
        """Add a new book to the database"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO books (title, author, publication, year, price, stock_quantity, available)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (title, author, publication, year, price, stock_quantity, stock_quantity > 0))
            conn.commit()
            conn.close()
            return True, "Book added successfully!"
        except Exception as e:
            return False, f"Error adding book: {str(e)}"
    
    def update_book(self, book_id, title, author, publication, year, price, stock_quantity):
        """Update book details"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Check current stock and issued books
            cursor.execute("SELECT stock_quantity FROM books WHERE book_id = ?", (book_id,))
            current_book = cursor.fetchone()
            if not current_book:
                conn.close()
                return False, "Book not found!"
            
            # Check if there are active issues
            cursor.execute("SELECT COUNT(*) FROM issues WHERE book_id = ? AND return_date IS NULL", (book_id,))
            active_issues = cursor.fetchone()[0]
            
            if stock_quantity < active_issues:
                conn.close()
                return False, f"Cannot reduce stock below {active_issues} (active issues)"
            
            available = stock_quantity > active_issues
            
            cursor.execute('''
                UPDATE books 
                SET title = ?, author = ?, publication = ?, year = ?, price = ?, 
                    stock_quantity = ?, available = ?
                WHERE book_id = ?
            ''', (title, author, publication, year, price, stock_quantity, available, book_id))
            conn.commit()
            conn.close()
            return True, "Book updated successfully!"
        except Exception as e:
            return False, f"Error updating book: {str(e)}"
    
    def delete_book(self, book_id):
        """Delete a book from the database"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Check if book is currently issued
            cursor.execute("SELECT COUNT(*) FROM issues WHERE book_id = ? AND return_date IS NULL", (book_id,))
            if cursor.fetchone()[0] > 0:
                conn.close()
                return False, "Cannot delete book that is currently issued!"
            
            cursor.execute("DELETE FROM books WHERE book_id = ?", (book_id,))
            conn.commit()
            conn.close()
            return True, "Book deleted successfully!"
        except Exception as e:
            return False, f"Error deleting book: {str(e)}"
    
    def search_books(self, search_type, search_term):
        """Search books by title, author, or ID"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            if search_type == "id":
                cursor.execute("SELECT * FROM books WHERE book_id = ?", (search_term,))
            elif search_type == "title":
                cursor.execute("SELECT * FROM books WHERE title LIKE ?", (f"%{search_term}%",))
            elif search_type == "author":
                cursor.execute("SELECT * FROM books WHERE author LIKE ?", (f"%{search_term}%",))
            
            books = cursor.fetchall()
            conn.close()
            return books
        except Exception as e:
            print(f"Error searching books: {str(e)}")
            return []
    
    def get_all_books(self):
        """Get all books from the database"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM books ORDER BY book_id")
            books = cursor.fetchall()
            conn.close()
            return books
        except Exception as e:
            print(f"Error getting books: {str(e)}")
            return []
    
    def get_available_books(self):
        """Get all available books"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM books WHERE available = 1 ORDER BY book_id")
            books = cursor.fetchall()
            conn.close()
            return books
        except Exception as e:
            print(f"Error getting available books: {str(e)}")
            return []
    
    # Student Operations
    def add_student(self, name, course, year, contact, email=""):
        """Add a new student to the database"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO students (name, course, year, contact, email)
                VALUES (?, ?, ?, ?, ?)
            ''', (name, course, year, contact, email))
            conn.commit()
            conn.close()
            return True, "Student added successfully!"
        except Exception as e:
            return False, f"Error adding student: {str(e)}"
    
    def update_student(self, student_id, name, course, year, contact, email):
        """Update student details"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE students 
                SET name = ?, course = ?, year = ?, contact = ?, email = ?
                WHERE student_id = ?
            ''', (name, course, year, contact, email, student_id))
            conn.commit()
            conn.close()
            return True, "Student updated successfully!"
        except Exception as e:
            return False, f"Error updating student: {str(e)}"
    
    def delete_student(self, student_id):
        """Delete a student from the database"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Check if student has any active issues
            cursor.execute("SELECT COUNT(*) FROM issues WHERE student_id = ? AND return_date IS NULL", (student_id,))
            if cursor.fetchone()[0] > 0:
                conn.close()
                return False, "Cannot delete student with active book issues!"
            
            cursor.execute("DELETE FROM students WHERE student_id = ?", (student_id,))
            conn.commit()
            conn.close()
            return True, "Student deleted successfully!"
        except Exception as e:
            return False, f"Error deleting student: {str(e)}"
    
    def search_students(self, search_type, search_term):
        """Search students by name or ID"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            if search_type == "id":
                cursor.execute("SELECT * FROM students WHERE student_id = ?", (search_term,))
            elif search_type == "name":
                cursor.execute("SELECT * FROM students WHERE name LIKE ?", (f"%{search_term}%",))
            
            students = cursor.fetchall()
            conn.close()
            return students
        except Exception as e:
            print(f"Error searching students: {str(e)}")
            return []
    
    def get_all_students(self):
        """Get all students from the database"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM students ORDER BY student_id")
            students = cursor.fetchall()
            conn.close()
            return students
        except Exception as e:
            print(f"Error getting students: {str(e)}")
            return []
    
    # Issue Operations
    def issue_book(self, book_id, student_id, due_days):
        """Issue a book to a student"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Check if book is available
            cursor.execute("SELECT available, stock_quantity FROM books WHERE book_id = ?", (book_id,))
            book = cursor.fetchone()
            if not book or book[0] == 0:
                conn.close()
                return False, "Book is not available for issue!"
            
            # Check if student exists
            cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
            if not cursor.fetchone():
                conn.close()
                return False, "Student not found!"
            
            # Calculate dates
            issue_date = datetime.now().date()
            due_date = issue_date + timedelta(days=int(due_days))
            
            # Create issue record
            cursor.execute('''
                INSERT INTO issues (book_id, student_id, issue_date, due_date)
                VALUES (?, ?, ?, ?)
            ''', (book_id, student_id, issue_date, due_date))
            
            # Update book availability if stock becomes 0
            cursor.execute("SELECT COUNT(*) FROM issues WHERE book_id = ? AND return_date IS NULL", (book_id,))
            active_issues = cursor.fetchone()[0]
            
            if active_issues >= book[1]:
                cursor.execute("UPDATE books SET available = 0 WHERE book_id = ?", (book_id,))
            
            conn.commit()
            conn.close()
            return True, "Book issued successfully!"
        except Exception as e:
            return False, f"Error issuing book: {str(e)}"
    
    def return_book(self, issue_id):
        """Return a book and calculate fine if overdue"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Get issue details
            cursor.execute("SELECT book_id, due_date FROM issues WHERE issue_id = ?", (issue_id,))
            issue = cursor.fetchone()
            if not issue:
                conn.close()
                return False, "Issue record not found!"
            
            book_id, due_date = issue
            return_date = datetime.now().date()
            due_date = datetime.strptime(due_date, '%Y-%m-%d').date()
            
            # Calculate fine (1 dollar per day overdue)
            fine = 0
            if return_date > due_date:
                days_overdue = (return_date - due_date).days
                fine = days_overdue * 1.0
            
            # Update issue record
            cursor.execute('''
                UPDATE issues 
                SET return_date = ?, fine = ?
                WHERE issue_id = ?
            ''', (return_date, fine))
            
            # Update book availability
            cursor.execute("SELECT stock_quantity FROM books WHERE book_id = ?", (book_id,))
            stock = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM issues WHERE book_id = ? AND return_date IS NULL", (book_id,))
            active_issues = cursor.fetchone()[0]
            
            if active_issues < stock:
                cursor.execute("UPDATE books SET available = 1 WHERE book_id = ?", (book_id,))
            
            conn.commit()
            conn.close()
            
            if fine > 0:
                return True, f"Book returned successfully! Fine: ${fine:.2f}"
            else:
                return True, "Book returned successfully!"
        except Exception as e:
            return False, f"Error returning book: {str(e)}"
    
    def get_all_issues(self):
        """Get all book issues"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM issues ORDER BY issue_id DESC")
            issues = cursor.fetchall()
            conn.close()
            return issues
        except Exception as e:
            print(f"Error getting issues: {str(e)}")
            return []
    
    def get_issued_books(self):
        """Get currently issued books"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM issues WHERE return_date IS NULL ORDER BY issue_id DESC")
            issues = cursor.fetchone()
            conn.close()
            return issues
        except Exception as e:
            print(f"Error getting issued books: {str(e)}")
            return []
    
    def get_overdue_books(self):
        """Get overdue books"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            today = datetime.now().date()
            cursor.execute("SELECT * FROM issues WHERE due_date < ? AND return_date IS NULL ORDER BY due_date", (today,))
            issues = cursor.fetchone()
            conn.close()
            return issues
        except Exception as e:
            print(f"Error getting overdue books: {str(e)}")
            return []
    
    # Buy/Sell Operations
    def buy_book(self, book_id, quantity, price, vendor, notes=""):
        """Record book purchase"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Check if book exists
            cursor.execute("SELECT stock_quantity FROM books WHERE book_id = ?", (book_id,))
            book = cursor.fetchone()
            if not book:
                conn.close()
                return False, "Book not found!"
            
            # Record transaction
            cursor.execute('''
                INSERT INTO transactions (book_id, transaction_type, quantity, price, vendor_buyer, notes)
                VALUES (?, 'BUY', ?, ?, ?, ?)
            ''', (book_id, quantity, price, vendor, notes))
            
            # Update book stock
            new_stock = book[0] + quantity
            available = new_stock > 0
            
            cursor.execute('''
                UPDATE books 
                SET stock_quantity = ?, available = ?
                WHERE book_id = ?
            ''', (new_stock, available, book_id))
            
            conn.commit()
            conn.close()
            return True, f"Successfully purchased {quantity} copies of the book!"
        except Exception as e:
            return False, f"Error recording purchase: {str(e)}"
    
    def sell_book(self, book_id, quantity, price, buyer, notes=""):
        """Record book sale"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Check if book exists and has sufficient stock
            cursor.execute("SELECT stock_quantity FROM books WHERE book_id = ?", (book_id,))
            book = cursor.fetchone()
            if not book or book[0] < quantity:
                conn.close()
                return False, "Insufficient stock for sale!"
            
            # Check if there are active issues
            cursor.execute("SELECT COUNT(*) FROM issues WHERE book_id = ? AND return_date IS NULL", (book_id,))
            active_issues = cursor.fetchone()[0]
            
            if book[0] - quantity < active_issues:
                conn.close()
                return False, f"Cannot sell {quantity} copies due to {active_issues} active issues!"
            
            # Record transaction
            cursor.execute('''
                INSERT INTO transactions (book_id, transaction_type, quantity, price, vendor_buyer, notes)
                VALUES (?, 'SELL', ?, ?, ?, ?)
            ''', (book_id, quantity, price, buyer, notes))
            
            # Update book stock
            new_stock = book[0] - quantity
            available = new_stock > active_issues
            
            cursor.execute('''
                UPDATE books 
                SET stock_quantity = ?, available = ?
                WHERE book_id = ?
            ''', (new_stock, available, book_id))
            
            conn.commit()
            conn.close()
            return True, f"Successfully sold {quantity} copies of the book!"
        except Exception as e:
            return False, f"Error recording sale: {str(e)}"
    
    def get_transactions(self, transaction_type=None):
        """Get all transactions or filter by type"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            if transaction_type:
                cursor.execute("SELECT * FROM transactions WHERE transaction_type = ? ORDER BY transaction_date DESC", (transaction_type,))
            else:
                cursor.execute("SELECT * FROM transactions ORDER BY transaction_date DESC")
            
            transactions = cursor.fetchone()
            conn.close()
            return transactions
        except Exception as e:
            print(f"Error getting transactions: {str(e)}")
            return []
    
    # User Operations
    def add_user(self, username, password, role):
        """Add a new user to the database"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Check if username already exists
            cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
            if cursor.fetchone():
                conn.close()
                return False, "Username already exists!"
            
            # Hash password
            hashed_password = hashlib.sha256(password.encode()).hexdigest()
            
            cursor.execute('''
                INSERT INTO users (username, password, role)
                VALUES (?, ?, ?)
            ''', (username, hashed_password, role))
            conn.commit()
            conn.close()
            return True, "User added successfully!"
        except Exception as e:
            return False, f"Error adding user: {str(e)}"
    
    def delete_user(self, user_id):
        """Delete a user from the database"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Prevent admin from deleting themselves
            cursor.execute("SELECT username FROM users WHERE user_id = ?", (user_id,))
            user = cursor.fetchone()
            if user and user[0] == 'admin':
                conn.close()
                return False, "Cannot delete admin user!"
            
            cursor.execute("DELETE FROM users WHERE user_id = ?", (user_id,))
            conn.commit()
            conn.close()
            return True, "User deleted successfully!"
        except Exception as e:
            return False, f"Error deleting user: {str(e)}"
    
    def get_all_users(self):
        """Get all users (without passwords)"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT user_id, username, role, created_date FROM users ORDER BY user_id")
            users = cursor.fetchone()
            conn.close()
            return users
        except Exception as e:
            print(f"Error getting users: {str(e)}")
            return []
    
    # Report Operations
    def get_library_statistics(self):
        """Get library statistics for reports"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Total books
            cursor.execute("SELECT COUNT(*) FROM books")
            total_books = cursor.fetchone()[0]
            
            # Total stock value
            cursor.execute("SELECT SUM(stock_quantity * price) FROM books")
            total_stock_value = cursor.fetchone()[0] or 0
            
            # Available books
            cursor.execute("SELECT COUNT(*) FROM books WHERE available = 1")
            available_books = cursor.fetchone()[0]
            
            # Issued books
            cursor.execute("SELECT COUNT(*) FROM issues WHERE return_date IS NULL")
            issued_books = cursor.fetchone()[0]
            
            # Total students
            cursor.execute("SELECT COUNT(*) FROM students")
            total_students = cursor.fetchone()[0]
            
            # Total users
            cursor.execute("SELECT COUNT(*) FROM users")
            total_users = cursor.fetchone()[0]
            
            # Overdue books
            today = datetime.now().date()
            cursor.execute("SELECT COUNT(*) FROM issues WHERE due_date < ? AND return_date IS NULL", (today,))
            overdue_books = cursor.fetchone()[0]
            
            # Total fines
            cursor.execute("SELECT SUM(fine) FROM issues WHERE fine > 0")
            total_fines = cursor.fetchone()[0] or 0
            
            # Buy/Sell statistics
            cursor.execute("SELECT SUM(price * quantity) FROM transactions WHERE transaction_type = 'BUY'")
            total_purchases = cursor.fetchone()[0] or 0
            
            cursor.execute("SELECT SUM(price * quantity) FROM transactions WHERE transaction_type = 'SELL'")
            total_sales = cursor.fetchone()[0] or 0
            
            conn.close()
            
            return {
                'total_books': total_books,
                'total_stock_value': total_stock_value,
                'available_books': available_books,
                'issued_books': issued_books,
                'total_students': total_students,
                'total_users': total_users,
                'overdue_books': overdue_books,
                'total_fines': total_fines,
                'total_purchases': total_purchases,
                'total_sales': total_sales
            }
        except Exception as e:
            print(f"Error getting statistics: {str(e)}")
            return {}