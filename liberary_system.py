import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime, timedelta
from database_operations import DatabaseOperations

class LibraryManagementSystem:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Library Management System")
        self.root.geometry("1200x700")
        self.root.resizable(False, False)
        
        # Initialize database operations
        self.db = DatabaseOperations()
        
        # Initialize database
        self.init_database()
        
        # Current user info
        self.current_user = None
        self.current_role = None
        
        # Show login first
        self.show_login()
        
    def init_database(self):
        """Initialize SQLite database and create tables if they don't exist"""
        # Database tables will be created automatically when first accessed
        # Default admin user is created in database_operations.py
        pass
    
    def show_login(self):
        """Show login window"""
        self.login_frame = tk.Frame(self.root, bg='#f0f0f0')
        self.login_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Login title
        title_label = tk.Label(self.login_frame, text="Library Management System", 
                              font=('Arial', 20, 'bold'), bg='#f0f0f0')
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 30))
        
        # Username
        tk.Label(self.login_frame, text="Username:", font=('Arial', 12), 
                bg='#f0f0f0').grid(row=1, column=0, sticky='e', padx=5, pady=5)
        self.username_entry = tk.Entry(self.login_frame, font=('Arial', 12), width=20)
        self.username_entry.grid(row=1, column=1, padx=5, pady=5)
        
        # Password
        tk.Label(self.login_frame, text="Password:", font=('Arial', 12), 
                bg='#f0f0f0').grid(row=2, column=0, sticky='e', padx=5, pady=5)
        self.password_entry = tk.Entry(self.login_frame, font=('Arial', 12), 
                                      width=20, show='*')
        self.password_entry.grid(row=2, column=1, padx=5, pady=5)
        
        # Login button
        login_btn = tk.Button(self.login_frame, text="Login", font=('Arial', 12, 'bold'),
                             bg='#4CAF50', fg='white', width=15, command=self.authenticate)
        login_btn.grid(row=3, column=0, columnspan=2, pady=20)
        
        # Bind Enter key to login
        self.root.bind('<Return>', lambda event: self.authenticate())
        self.username_entry.focus()
    
    def authenticate(self):
        """Authenticate user credentials"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
        
        # Hash password and check credentials
        import hashlib
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", 
                      (username, hashed_password))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            self.current_user = username
            self.current_role = user[3]
            self.show_main_dashboard()
        else:
            messagebox.showerror("Error", "Invalid username or password")
            self.password_entry.delete(0, tk.END)
            self.password_entry.focus()
    
    def show_main_dashboard(self):
        """Show main library management dashboard"""
        # Clear login frame
        self.login_frame.destroy()
        
        # Create main menu
        self.create_main_menu()
        
        # Create notebook for different sections
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create different tabs
        self.create_books_tab()
        self.create_students_tab()
        self.create_issues_tab()
        self.create_buy_sell_tab()
        self.create_reports_tab()
        
        if self.current_role == 'Admin':
            self.create_users_tab()
    
    def create_main_menu(self):
        """Create main menu bar"""
        menu_frame = tk.Frame(self.root, bg='#333333', height=50)
        menu_frame.pack(fill='x')
        menu_frame.pack_propagate(False)
        
        # Welcome message
        welcome_label = tk.Label(menu_frame, 
                                text=f"Welcome, {self.current_user} ({self.current_role})", 
                                font=('Arial', 12, 'bold'), bg='#333333', fg='white')
        welcome_label.pack(side='left', padx=20, pady=15)
        
        # Logout button
        logout_btn = tk.Button(menu_frame, text="Logout", font=('Arial', 10),
                              bg='#f44336', fg='white', command=self.logout)
        logout_btn.pack(side='right', padx=20, pady=10)
    
    def create_books_tab(self):
        """Create books management tab"""
        books_frame = ttk.Frame(self.notebook)
        self.notebook.add(books_frame, text="Books Management")
        
        # Left frame for book operations
        left_frame = tk.Frame(books_frame)
        left_frame.pack(side='left', fill='y', padx=10, pady=10)
        
        # Book operations
        tk.Label(left_frame, text="Book Operations", font=('Arial', 14, 'bold')).pack(pady=10)
        
        # Add book section
        tk.Label(left_frame, text="Add New Book", font=('Arial', 12, 'bold')).pack(pady=5)
        
        tk.Label(left_frame, text="Title:").pack()
        self.book_title_entry = tk.Entry(left_frame, width=25)
        self.book_title_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Author:").pack()
        self.book_author_entry = tk.Entry(left_frame, width=25)
        self.book_author_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Publication:").pack()
        self.book_pub_entry = tk.Entry(left_frame, width=25)
        self.book_pub_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Year:").pack()
        self.book_year_entry = tk.Entry(left_frame, width=25)
        self.book_year_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Price ($):").pack()
        self.book_price_entry = tk.Entry(left_frame, width=25)
        self.book_price_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Stock Quantity:").pack()
        self.book_stock_entry = tk.Entry(left_frame, width=25)
        self.book_stock_entry.insert(0, "1")
        self.book_stock_entry.pack(pady=2)
        
        tk.Button(left_frame, text="Add Book", bg='#4CAF50', fg='white',
                 command=self.add_book).pack(pady=10)
        
        # Search section
        tk.Label(left_frame, text="Search Books", font=('Arial', 12, 'bold')).pack(pady=10)
        tk.Label(left_frame, text="Search by:").pack()
        
        self.search_var = tk.StringVar(value="title")
        search_frame = tk.Frame(left_frame)
        search_frame.pack()
        
        tk.Radiobutton(search_frame, text="Title", variable=self.search_var, 
                      value="title").pack(side='left')
        tk.Radiobutton(search_frame, text="Author", variable=self.search_var, 
                      value="author").pack(side='left')
        tk.Radiobutton(search_frame, text="ID", variable=self.search_var, 
                      value="id").pack(side='left')
        
        self.search_entry = tk.Entry(left_frame, width=25)
        self.search_entry.pack(pady=5)
        
        tk.Button(left_frame, text="Search", bg='#2196F3', fg='white',
                 command=self.search_books).pack(pady=5)
        tk.Button(left_frame, text="Show All", bg='#FF9800', fg='white',
                 command=self.show_all_books).pack(pady=5)
        
        # Right frame for books display
        right_frame = tk.Frame(books_frame)
        right_frame.pack(side='right', fill='both', expand=True, padx=10, pady=10)
        
        # Books treeview
        tk.Label(right_frame, text="Books List", font=('Arial', 14, 'bold')).pack()
        
        columns = ('ID', 'Title', 'Author', 'Publication', 'Year', 'Price', 'Stock', 'Available')
        self.books_tree = ttk.Treeview(right_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.books_tree.heading(col, text=col)
            if col == 'Title':
                self.books_tree.column(col, width=200)
            elif col == 'Author':
                self.books_tree.column(col, width=150)
            else:
                self.books_tree.column(col, width=100)
        
        self.books_tree.pack(fill='both', expand=True)
        
        # Scrollbar for books
        books_scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.books_tree.yview)
        books_scrollbar.pack(side='right', fill='y')
        self.books_tree.configure(yscrollcommand=books_scrollbar.set)
        
        # Bind double-click for editing
        self.books_tree.bind('<Double-1>', self.edit_book)
        
        # Load initial books
        self.show_all_books()
    
    def create_students_tab(self):
        """Create students management tab"""
        students_frame = ttk.Frame(self.notebook)
        self.notebook.add(students_frame, text="Students Management")
        
        # Left frame for student operations
        left_frame = tk.Frame(students_frame)
        left_frame.pack(side='left', fill='y', padx=10, pady=10)
        
        # Student operations
        tk.Label(left_frame, text="Student Operations", font=('Arial', 14, 'bold')).pack(pady=10)
        
        # Add student section
        tk.Label(left_frame, text="Add New Student", font=('Arial', 12, 'bold')).pack(pady=5)
        
        tk.Label(left_frame, text="Name:").pack()
        self.student_name_entry = tk.Entry(left_frame, width=25)
        self.student_name_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Course:").pack()
        self.student_course_entry = tk.Entry(left_frame, width=25)
        self.student_course_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Year:").pack()
        self.student_year_entry = tk.Entry(left_frame, width=25)
        self.student_year_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Contact:").pack()
        self.student_contact_entry = tk.Entry(left_frame, width=25)
        self.student_contact_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Email:").pack()
        self.student_email_entry = tk.Entry(left_frame, width=25)
        self.student_email_entry.pack(pady=2)
        
        tk.Button(left_frame, text="Add Student", bg='#4CAF50', fg='white',
                 command=self.add_student).pack(pady=10)
        
        # Search section
        tk.Label(left_frame, text="Search Students", font=('Arial', 12, 'bold')).pack(pady=10)
        tk.Label(left_frame, text="Search by:").pack()
        
        self.student_search_var = tk.StringVar(value="name")
        student_search_frame = tk.Frame(left_frame)
        student_search_frame.pack()
        
        tk.Radiobutton(student_search_frame, text="Name", variable=self.student_search_var, 
                      value="name").pack(side='left')
        tk.Radiobutton(student_search_frame, text="ID", variable=self.student_search_var, 
                      value="id").pack(side='left')
        
        self.student_search_entry = tk.Entry(left_frame, width=25)
        self.student_search_entry.pack(pady=5)
        
        tk.Button(left_frame, text="Search", bg='#2196F3', fg='white',
                 command=self.search_students).pack(pady=5)
        tk.Button(left_frame, text="Show All", bg='#FF9800', fg='white',
                 command=self.show_all_students).pack(pady=5)
        
        # Right frame for students display
        right_frame = tk.Frame(students_frame)
        right_frame.pack(side='right', fill='both', expand=True, padx=10, pady=10)
        
        # Students treeview
        tk.Label(right_frame, text="Students List", font=('Arial', 14, 'bold')).pack()
        
        columns = ('ID', 'Name', 'Course', 'Year', 'Contact', 'Email')
        self.students_tree = ttk.Treeview(right_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.students_tree.heading(col, text=col)
            if col == 'Name':
                self.students_tree.column(col, width=150)
            elif col == 'Email':
                self.students_tree.column(col, width=200)
            else:
                self.students_tree.column(col, width=100)
        
        self.students_tree.pack(fill='both', expand=True)
        
        # Scrollbar for students
        students_scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.students_tree.yview)
        students_scrollbar.pack(side='right', fill='y')
        self.students_tree.configure(yscrollcommand=students_scrollbar.set)
        
        # Bind double-click for editing
        self.students_tree.bind('<Double-1>', self.edit_student)
        
        # Load initial students
        self.show_all_students()
    
    def create_issues_tab(self):
        """Create book issues management tab"""
        issues_frame = ttk.Frame(self.notebook)
        self.notebook.add(issues_frame, text="Issue & Return")
        
        # Left frame for issue operations
        left_frame = tk.Frame(issues_frame)
        left_frame.pack(side='left', fill='y', padx=10, pady=10)
        
        # Issue operations
        tk.Label(left_frame, text="Issue Operations", font=('Arial', 14, 'bold')).pack(pady=10)
        
        # Issue book section
        tk.Label(left_frame, text="Issue Book", font=('Arial', 12, 'bold')).pack(pady=5)
        
        tk.Label(left_frame, text="Book ID:").pack()
        self.issue_book_id_entry = tk.Entry(left_frame, width=25)
        self.issue_book_id_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Student ID:").pack()
        self.issue_student_id_entry = tk.Entry(left_frame, width=25)
        self.issue_student_id_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Due Date (days):").pack()
        self.issue_due_days_entry = tk.Entry(left_frame, width=25)
        self.issue_due_days_entry.insert(0, "14")
        self.issue_due_days_entry.pack(pady=2)
        
        tk.Button(left_frame, text="Issue Book", bg='#4CAF50', fg='white',
                 command=self.issue_book).pack(pady=10)
        
        # Return book section
        tk.Label(left_frame, text="Return Book", font=('Arial', 12, 'bold')).pack(pady=10)
        
        tk.Label(left_frame, text="Issue ID:").pack()
        self.return_issue_id_entry = tk.Entry(left_frame, width=25)
        self.return_issue_id_entry.pack(pady=2)
        
        tk.Button(left_frame, text="Return Book", bg='#FF9800', fg='white',
                 command=self.return_book).pack(pady=10)
        
        # Right frame for issues display
        right_frame = tk.Frame(issues_frame)
        right_frame.pack(side='right', fill='both', expand=True, padx=10, pady=10)
        
        # Issues treeview
        tk.Label(right_frame, text="Issued Books", font=('Arial', 14, 'bold')).pack()
        
        columns = ('Issue ID', 'Book ID', 'Student ID', 'Issue Date', 'Due Date', 'Return Date', 'Fine')
        self.issues_tree = ttk.Treeview(right_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.issues_tree.heading(col, text=col)
            self.issues_tree.column(col, width=100)
        
        self.issues_tree.pack(fill='both', expand=True)
        
        # Scrollbar for issues
        issues_scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.issues_tree.yview)
        issues_scrollbar.pack(side='right', fill='y')
        self.issues_tree.configure(yscrollcommand=issues_scrollbar.set)
        
        # Load initial issues
        self.show_all_issues()
    
    def create_reports_tab(self):
        """Create reports and search tab"""
        reports_frame = ttk.Frame(self.notebook)
        self.notebook.add(reports_frame, text="Reports & Search")
        
        # Left frame for report options
        left_frame = tk.Frame(reports_frame)
        left_frame.pack(side='left', fill='y', padx=10, pady=10)
        
        # Report options
        tk.Label(left_frame, text="Reports", font=('Arial', 14, 'bold')).pack(pady=10)
        
        tk.Button(left_frame, text="Available Books", bg='#4CAF50', fg='white',
                 command=self.show_available_books, width=20).pack(pady=5)
        
        tk.Button(left_frame, text="Issued Books", bg='#2196F3', fg='white',
                 command=self.show_issued_books, width=20).pack(pady=5)
        
        tk.Button(left_frame, text="Overdue Books", bg='#f44336', fg='white',
                 command=self.show_overdue_books, width=20).pack(pady=5)
        
        tk.Button(left_frame, text="Library Statistics", bg='#9C27B0', fg='white',
                 command=self.show_statistics, width=20).pack(pady=10)
        
        # Right frame for report display
        right_frame = tk.Frame(reports_frame)
        right_frame.pack(side='right', fill='both', expand=True, padx=10, pady=10)
        
        # Report display area
        tk.Label(right_frame, text="Report Results", font=('Arial', 14, 'bold')).pack()
        
        self.report_text = tk.Text(right_frame, height=20, width=80, font=('Courier', 10))
        self.report_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Scrollbar for report
        report_scrollbar = tk.Scrollbar(right_frame, orient='vertical', command=self.report_text.yview)
        report_scrollbar.pack(side='right', fill='y')
        self.report_text.configure(yscrollcommand=report_scrollbar.set)
    
    def create_users_tab(self):
        """Create users management tab (Admin only)"""
        users_frame = ttk.Frame(self.notebook)
        self.notebook.add(users_frame, text="Users Management")
        
        # Left frame for user operations
        left_frame = tk.Frame(users_frame)
        left_frame.pack(side='left', fill='y', padx=10, pady=10)
        
        # User operations
        tk.Label(left_frame, text="User Operations", font=('Arial', 14, 'bold')).pack(pady=10)
        
        # Add user section
        tk.Label(left_frame, text="Add New User", font=('Arial', 12, 'bold')).pack(pady=5)
        
        tk.Label(left_frame, text="Username:").pack()
        self.user_username_entry = tk.Entry(left_frame, width=25)
        self.user_username_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Password:").pack()
        self.user_password_entry = tk.Entry(left_frame, width=25, show='*')
        self.user_password_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Role:").pack()
        self.user_role_var = tk.StringVar(value="Librarian")
        role_frame = tk.Frame(left_frame)
        role_frame.pack()
        
        tk.Radiobutton(role_frame, text="Admin", variable=self.user_role_var, 
                      value="Admin").pack(side='left')
        tk.Radiobutton(role_frame, text="Librarian", variable=self.user_role_var, 
                      value="Librarian").pack(side='left')
        
        tk.Button(left_frame, text="Add User", bg='#4CAF50', fg='white',
                 command=self.add_user).pack(pady=10)
        
        # Right frame for users display
        right_frame = tk.Frame(users_frame)
        right_frame.pack(side='right', fill='both', expand=True, padx=10, pady=10)
        
        # Users treeview
        tk.Label(right_frame, text="Users List", font=('Arial', 14, 'bold')).pack()
        
        columns = ('ID', 'Username', 'Role', 'Created Date')
        self.users_tree = ttk.Treeview(right_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.users_tree.heading(col, text=col)
            if col == 'Username':
                self.users_tree.column(col, width=150)
            elif col == 'Created Date':
                self.users_tree.column(col, width=150)
            else:
                self.users_tree.column(col, width=100)
        
        self.users_tree.pack(fill='both', expand=True)
        
        # Scrollbar for users
        users_scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.users_tree.yview)
        users_scrollbar.pack(side='right', fill='y')
        self.users_tree.configure(yscrollcommand=users_scrollbar.set)
        
        # Load initial users
        self.show_all_users()
    
    def create_buy_sell_tab(self):
        """Create buy/sell books management tab"""
        buy_sell_frame = ttk.Frame(self.notebook)
        self.notebook.add(buy_sell_frame, text="Buy & Sell Books")
        
        # Left frame for buy/sell operations
        left_frame = tk.Frame(buy_sell_frame)
        left_frame.pack(side='left', fill='y', padx=10, pady=10)
        
        # Buy books section
        tk.Label(left_frame, text="Buy Books", font=('Arial', 14, 'bold')).pack(pady=10)
        
        tk.Label(left_frame, text="Book ID:").pack()
        self.buy_book_id_entry = tk.Entry(left_frame, width=25)
        self.buy_book_id_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Quantity:").pack()
        self.buy_quantity_entry = tk.Entry(left_frame, width=25)
        self.buy_quantity_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Price per Book:").pack()
        self.buy_price_entry = tk.Entry(left_frame, width=25)
        self.buy_price_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Vendor:").pack()
        self.buy_vendor_entry = tk.Entry(left_frame, width=25)
        self.buy_vendor_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Notes:").pack()
        self.buy_notes_entry = tk.Entry(left_frame, width=25)
        self.buy_notes_entry.pack(pady=2)
        
        tk.Button(left_frame, text="Buy Books", bg='#4CAF50', fg='white',
                 command=self.buy_books).pack(pady=10)
        
        # Sell books section
        tk.Label(left_frame, text="Sell Books", font=('Arial', 14, 'bold')).pack(pady=10)
        
        tk.Label(left_frame, text="Book ID:").pack()
        self.sell_book_id_entry = tk.Entry(left_frame, width=25)
        self.sell_book_id_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Quantity:").pack()
        self.sell_quantity_entry = tk.Entry(left_frame, width=25)
        self.sell_quantity_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Price per Book:").pack()
        self.sell_price_entry = tk.Entry(left_frame, width=25)
        self.sell_price_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Buyer:").pack()
        self.sell_buyer_entry = tk.Entry(left_frame, width=25)
        self.sell_buyer_entry.pack(pady=2)
        
        tk.Label(left_frame, text="Notes:").pack()
        self.sell_notes_entry = tk.Entry(left_frame, width=25)
        self.sell_buyer_entry.pack(pady=2)
        
        tk.Button(left_frame, text="Sell Books", bg='#FF9800', fg='white',
                 command=self.sell_books).pack(pady=10)
        
        # Right frame for transactions display
        right_frame = tk.Frame(buy_sell_frame)
        right_frame.pack(side='right', fill='both', expand=True, padx=10, pady=10)
        
        # Transactions treeview
        tk.Label(right_frame, text="Transaction History", font=('Arial', 14, 'bold')).pack()
        
        columns = ('ID', 'Book ID', 'Type', 'Quantity', 'Price', 'Vendor/Buyer', 'Date', 'Notes')
        self.transactions_tree = ttk.Treeview(right_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.transactions_tree.heading(col, text=col)
            self.transactions_tree.column(col, width=100)
        
        self.transactions_tree.pack(fill='both', expand=True)
        
        # Scrollbar for transactions
        transactions_scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.transactions_tree.yview)
        transactions_scrollbar.pack(side='right', fill='y')
        self.transactions_tree.configure(yscrollcommand=transactions_scrollbar.set)
        
        # Filter buttons
        filter_frame = tk.Frame(right_frame)
        filter_frame.pack(pady=5)
        
        tk.Button(filter_frame, text="All Transactions", bg='#2196F3', fg='white',
                 command=self.show_all_transactions).pack(side='left', padx=5)
        tk.Button(filter_frame, text="Buy Transactions", bg='#4CAF50', fg='white',
                 command=self.show_buy_transactions).pack(side='left', padx=5)
        tk.Button(filter_frame, text="Sell Transactions", bg='#FF9800', fg='white',
                 command=self.show_sell_transactions).pack(side='left', padx=5)
        
        # Load initial transactions
        self.show_all_transactions()
    
    # Book Management Methods
    def add_book(self):
        """Add a new book"""
        title = self.book_title_entry.get().strip()
        author = self.book_author_entry.get().strip()
        publication = self.book_pub_entry.get().strip()
        year = self.book_year_entry.get().strip()
        price = self.book_price_entry.get().strip() if hasattr(self, 'book_price_entry') else "0"
        stock = self.book_stock_entry.get().strip() if hasattr(self, 'book_stock_entry') else "1"
        
        if not all([title, author, publication, year]):
            messagebox.showerror("Error", "Please fill all required fields!")
            return
        
        try:
            year = int(year)
            price = float(price)
            stock = int(stock)
        except ValueError:
            messagebox.showerror("Error", "Year, Price, and Stock must be numbers!")
            return
        
        success, message = self.db.add_book(title, author, publication, year, price, stock)
        if success:
            messagebox.showinfo("Success", message)
            self.clear_book_entries()
            self.show_all_books()
        else:
            messagebox.showerror("Error", message)
    
    def clear_book_entries(self):
        """Clear book entry fields"""
        self.book_title_entry.delete(0, tk.END)
        self.book_author_entry.delete(0, tk.END)
        self.book_pub_entry.delete(0, tk.END)
        self.book_year_entry.delete(0, tk.END)
        if hasattr(self, 'book_price_entry'):
            self.book_price_entry.delete(0, tk.END)
        if hasattr(self, 'book_stock_entry'):
            self.book_stock_entry.delete(0, tk.END)
    
    def search_books(self):
        """Search books based on criteria"""
        search_term = self.search_entry.get().strip()
        search_type = self.search_var.get()
        
        if not search_term:
            messagebox.showwarning("Warning", "Please enter a search term!")
            return
        
        books = self.db.search_books(search_type, search_term)
        self.display_books(books)
    
    def show_all_books(self):
        """Show all books"""
        books = self.db.get_all_books()
        self.display_books(books)
    
    def display_books(self, books):
        """Display books in the treeview"""
        # Clear existing items
        for item in self.books_tree.get_children():
            self.books_tree.delete(item)
        
        # Add new items
        for book in books:
            available = "Yes" if book[6] else "No"
            self.books_tree.insert('', 'end', values=(
                book[0], book[1], book[2], book[3], book[4], f"${book[5]:.2f}", 
                book[7], available
            ))
    
    def edit_book(self, event):
        """Edit book on double-click"""
        selection = self.books_tree.selection()
        if not selection:
            return
        
        item = self.books_tree.item(selection[0])
        book_data = item['values']
        
        # Create edit dialog
        self.create_edit_book_dialog(book_data)
    
    def create_edit_book_dialog(self, book_data):
        """Create dialog for editing book"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Edit Book")
        dialog.geometry("400x300")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Book details
        tk.Label(dialog, text="Title:").grid(row=0, column=0, padx=5, pady=5)
        title_entry = tk.Entry(dialog, width=30)
        title_entry.insert(0, book_data[1])
        title_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Author:").grid(row=1, column=0, padx=5, pady=5)
        author_entry = tk.Entry(dialog, width=30)
        author_entry.insert(0, book_data[2])
        author_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Publication:").grid(row=2, column=0, padx=5, pady=5)
        pub_entry = tk.Entry(dialog, width=30)
        pub_entry.insert(0, book_data[3])
        pub_entry.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Year:").grid(row=3, column=0, padx=5, pady=5)
        year_entry = tk.Entry(dialog, width=30)
        year_entry.insert(0, book_data[4])
        year_entry.grid(row=3, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Price:").grid(row=4, column=0, padx=5, pady=5)
        price_entry = tk.Entry(dialog, width=30)
        price_entry.insert(0, book_data[5])
        price_entry.grid(row=4, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Stock:").grid(row=5, column=0, padx=5, pady=5)
        stock_entry = tk.Entry(dialog, width=30)
        stock_entry.insert(0, book_data[7])
        stock_entry.grid(row=5, column=1, padx=5, pady=5)
        
        # Buttons
        button_frame = tk.Frame(dialog)
        button_frame.grid(row=6, column=0, columnspan=2, pady=20)
        
        tk.Button(button_frame, text="Update", bg='#4CAF50', fg='white',
                 command=lambda: self.update_book_from_dialog(
                     book_data[0], title_entry.get(), author_entry.get(),
                     pub_entry.get(), year_entry.get(), price_entry.get(), stock_entry.get(), dialog
                 )).pack(side='left', padx=5)
        
        tk.Button(button_frame, text="Delete", bg='#f44336', fg='white',
                 command=lambda: self.delete_book_from_dialog(book_data[0], dialog)).pack(side='left', padx=5)
        
        tk.Button(button_frame, text="Cancel", bg='#9E9E9E', fg='white',
                 command=dialog.destroy).pack(side='left', padx=5)
    
    def update_book_from_dialog(self, book_id, title, author, publication, year, price, stock, dialog):
        """Update book from edit dialog"""
        try:
            year = int(year)
            price = float(price)
            stock = int(stock)
        except ValueError:
            messagebox.showerror("Error", "Year, Price, and Stock must be numbers!")
            return
        
        success, message = self.db.update_book(book_id, title, author, publication, year, price, stock)
        if success:
            messagebox.showinfo("Success", message)
            dialog.destroy()
            self.show_all_books()
        else:
            messagebox.showerror("Error", message)
    
    def delete_book_from_dialog(self, book_id, dialog):
        """Delete book from edit dialog"""
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this book?"):
            success, message = self.db.delete_book(book_id)
            if success:
                messagebox.showinfo("Success", message)
                dialog.destroy()
                self.show_all_books()
            else:
                messagebox.showerror("Error", message)
    
    # Student Management Methods
    def add_student(self):
        """Add a new student"""
        name = self.student_name_entry.get().strip()
        course = self.student_course_entry.get().strip()
        year = self.student_year_entry.get().strip()
        contact = self.student_contact_entry.get().strip()
        email = self.student_email_entry.get().strip() if hasattr(self, 'student_email_entry') else ""
        
        if not all([name, course, year, contact]):
            messagebox.showerror("Error", "Please fill all required fields!")
            return
        
        try:
            year = int(year)
        except ValueError:
            messagebox.showerror("Error", "Year must be a number!")
            return
        
        success, message = self.db.add_student(name, course, year, contact, email)
        if success:
            messagebox.showinfo("Success", message)
            self.clear_student_entries()
            self.show_all_students()
        else:
            messagebox.showerror("Error", message)
    
    def clear_student_entries(self):
        """Clear student entry fields"""
        self.student_name_entry.delete(0, tk.END)
        self.student_course_entry.delete(0, tk.END)
        self.student_year_entry.delete(0, tk.END)
        self.student_contact_entry.delete(0, tk.END)
        if hasattr(self, 'student_email_entry'):
            self.student_email_entry.delete(0, tk.END)
    
    def search_students(self):
        """Search students based on criteria"""
        search_term = self.student_search_entry.get().strip()
        search_type = self.student_search_var.get()
        
        if not search_term:
            messagebox.showwarning("Warning", "Please enter a search term!")
            return
        
        students = self.db.search_students(search_type, search_term)
        self.display_students(students)
    
    def show_all_students(self):
        """Show all students"""
        students = self.db.get_all_students()
        self.display_students(students)
    
    def display_students(self, students):
        """Display students in the treeview"""
        # Clear existing items
        for item in self.students_tree.get_children():
            self.students_tree.delete(item)
        
        # Add new items
        for student in students:
            self.students_tree.insert('', 'end', values=(
                student[0], student[1], student[2], student[3], student[4], student[5]
            ))
    
    def edit_student(self, event):
        """Edit student on double-click"""
        selection = self.students_tree.selection()
        if not selection:
            return
        
        item = self.students_tree.item(selection[0])
        student_data = item['values']
        
        # Create edit dialog
        self.create_edit_student_dialog(student_data)
    
    def create_edit_student_dialog(self, student_data):
        """Create dialog for editing student"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Edit Student")
        dialog.geometry("400x300")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Student details
        tk.Label(dialog, text="Name:").grid(row=0, column=0, padx=5, pady=5)
        name_entry = tk.Entry(dialog, width=30)
        name_entry.insert(0, student_data[1])
        name_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Course:").grid(row=1, column=0, padx=5, pady=5)
        course_entry = tk.Entry(dialog, width=30)
        course_entry.insert(0, student_data[2])
        course_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Year:").grid(row=2, column=0, padx=5, pady=5)
        year_entry = tk.Entry(dialog, width=30)
        year_entry.insert(0, student_data[3])
        year_entry.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Contact:").grid(row=3, column=0, padx=5, pady=5)
        contact_entry = tk.Entry(dialog, width=30)
        contact_entry.insert(0, student_data[4])
        contact_entry.grid(row=3, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Email:").grid(row=4, column=0, padx=5, pady=5)
        email_entry = tk.Entry(dialog, width=30)
        email_entry.insert(0, student_data[5] if student_data[5] else "")
        email_entry.grid(row=4, column=1, padx=5, pady=5)
        
        # Buttons
        button_frame = tk.Frame(dialog)
        button_frame.grid(row=5, column=0, columnspan=2, pady=20)
        
        tk.Button(button_frame, text="Update", bg='#4CAF50', fg='white',
                 command=lambda: self.update_student_from_dialog(
                     student_data[0], name_entry.get(), course_entry.get(),
                     year_entry.get(), contact_entry.get(), email_entry.get(), dialog
                 )).pack(side='left', padx=5)
        
        tk.Button(button_frame, text="Delete", bg='#f44336', fg='white',
                 command=lambda: self.delete_student_from_dialog(student_data[0], dialog)).pack(side='left', padx=5)
        
        tk.Button(button_frame, text="Cancel", bg='#9E9E9E', fg='white',
                 command=dialog.destroy).pack(side='left', padx=5)
    
    def update_student_from_dialog(self, student_id, name, course, year, contact, email, dialog):
        """Update student from edit dialog"""
        try:
            year = int(year)
        except ValueError:
            messagebox.showerror("Error", "Year must be a number!")
            return
        
        success, message = self.db.update_student(student_id, name, course, year, contact, email)
        if success:
            messagebox.showinfo("Success", message)
            dialog.destroy()
            self.show_all_students()
        else:
            messagebox.showerror("Error", message)
    
    def delete_student_from_dialog(self, student_id, dialog):
        """Delete student from edit dialog"""
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this student?"):
            success, message = self.db.delete_student(student_id)
            if success:
                messagebox.showinfo("Success", message)
                dialog.destroy()
                self.show_all_students()
            else:
                messagebox.showerror("Error", message)
    
    # Issue & Return Methods
    def issue_book(self):
        """Issue a book to a student"""
        book_id = self.issue_book_id_entry.get().strip()
        student_id = self.issue_student_id_entry.get().strip()
        due_days = self.issue_due_days_entry.get().strip()
        
        if not all([book_id, student_id, due_days]):
            messagebox.showerror("Error", "Please fill all fields!")
            return
        
        try:
            book_id = int(book_id)
            student_id = int(student_id)
            due_days = int(due_days)
        except ValueError:
            messagebox.showerror("Error", "Book ID, Student ID, and Due Days must be numbers!")
            return
        
        success, message = self.db.issue_book(book_id, student_id, due_days)
        if success:
            messagebox.showinfo("Success", message)
            self.clear_issue_entries()
            self.show_all_issues()
        else:
            messagebox.showerror("Error", message)
    
    def clear_issue_entries(self):
        """Clear issue entry fields"""
        self.issue_book_id_entry.delete(0, tk.END)
        self.issue_student_id_entry.delete(0, tk.END)
        self.issue_due_days_entry.delete(0, tk.END)
        self.issue_due_days_entry.insert(0, "14")
    
    def return_book(self):
        """Return a book"""
        issue_id = self.return_issue_id_entry.get().strip()
        
        if not issue_id:
            messagebox.showerror("Error", "Please enter Issue ID!")
            return
        
        try:
            issue_id = int(issue_id)
        except ValueError:
            messagebox.showerror("Error", "Issue ID must be a number!")
            return
        
        success, message = self.db.return_book(issue_id)
        if success:
            messagebox.showinfo("Success", message)
            self.return_issue_id_entry.delete(0, tk.END)
            self.show_all_issues()
        else:
            messagebox.showerror("Error", message)
    
    def show_all_issues(self):
        """Show all book issues"""
        issues = self.db.get_all_issues()
        self.display_issues(issues)
    
    def display_issues(self, issues):
        """Display issues in the treeview"""
        # Clear existing items
        for item in self.issues_tree.get_children():
            self.issues_tree.delete(item)
        
        # Add new items
        for issue in issues:
            return_date = issue[5] if issue[5] else "Not Returned"
            fine = f"${issue[6]:.2f}" if issue[6] else "N/A"
            self.issues_tree.insert('', 'end', values=(
                issue[0], issue[1], issue[2], issue[3], issue[4], return_date, fine
            ))
    
    # Buy & Sell Methods
    def buy_books(self):
        """Buy books and add to stock"""
        book_id = self.buy_book_id_entry.get().strip()
        quantity = self.buy_quantity_entry.get().strip()
        price = self.buy_price_entry.get().strip()
        vendor = self.buy_vendor_entry.get().strip()
        notes = self.buy_notes_entry.get().strip()
        
        if not all([book_id, quantity, price, vendor]):
            messagebox.showerror("Error", "Please fill all required fields!")
            return
        
        try:
            book_id = int(book_id)
            quantity = int(quantity)
            price = float(price)
        except ValueError:
            messagebox.showerror("Error", "Book ID, Quantity, and Price must be numbers!")
            return
        
        success, message = self.db.buy_book(book_id, quantity, price, vendor, notes)
        if success:
            messagebox.showinfo("Success", message)
            self.clear_buy_entries()
            self.show_all_transactions()
        else:
            messagebox.showerror("Error", message)
    
    def clear_buy_entries(self):
        """Clear buy entry fields"""
        self.buy_book_id_entry.delete(0, tk.END)
        self.buy_quantity_entry.delete(0, tk.END)
        self.buy_price_entry.delete(0, tk.END)
        self.buy_vendor_entry.delete(0, tk.END)
        self.buy_notes_entry.delete(0, tk.END)
    
    def sell_books(self):
        """Sell books from stock"""
        book_id = self.sell_book_id_entry.get().strip()
        quantity = self.sell_quantity_entry.get().strip()
        price = self.sell_price_entry.get().strip()
        buyer = self.sell_buyer_entry.get().strip()
        notes = self.sell_notes_entry.get().strip()
        
        if not all([book_id, quantity, price, buyer]):
            messagebox.showerror("Error", "Please fill all required fields!")
            return
        
        try:
            book_id = int(book_id)
            quantity = int(quantity)
            price = float(price)
        except ValueError:
            messagebox.showerror("Error", "Book ID, Quantity, and Price must be numbers!")
            return
        
        success, message = self.db.sell_book(book_id, quantity, price, buyer, notes)
        if success:
            messagebox.showinfo("Success", message)
            self.clear_sell_entries()
            self.show_all_transactions()
        else:
            messagebox.showerror("Error", message)
    
    def clear_sell_entries(self):
        """Clear sell entry fields"""
        self.sell_book_id_entry.delete(0, tk.END)
        self.sell_quantity_entry.delete(0, tk.END)
        self.sell_price_entry.delete(0, tk.END)
        self.sell_buyer_entry.delete(0, tk.END)
        self.sell_notes_entry.delete(0, tk.END)
    
    def show_all_transactions(self):
        """Show all transactions"""
        transactions = self.db.get_transactions()
        self.display_transactions(transactions)
    
    def show_buy_transactions(self):
        """Show only buy transactions"""
        transactions = self.db.get_transactions(transaction_type="BUY")
        self.display_transactions(transactions)
    
    def show_sell_transactions(self):
        """Show only sell transactions"""
        transactions = self.db.get_transactions(transaction_type="SELL")
        self.display_transactions(transactions)
    
    def display_transactions(self, transactions):
        """Display transactions in the treeview"""
        # Clear existing items
        for item in self.transactions_tree.get_children():
            self.transactions_tree.delete(item)
        
        # Add new items
        for transaction in transactions:
            self.transactions_tree.insert('', 'end', values=(
                transaction[0], transaction[1], transaction[2], transaction[3],
                f"${transaction[4]:.2f}", transaction[5], transaction[6], transaction[7]
            ))
    
    # Reports Methods
    def show_available_books(self):
        """Show available books report"""
        books = self.db.get_available_books()
        self.report_text.delete(1.0, tk.END)
        
        report = "=== AVAILABLE BOOKS REPORT ===\n\n"
        report += f"{'ID':<5} {'Title':<30} {'Author':<20} {'Price':<10} {'Stock':<8}\n"
        report += "-" * 75 + "\n"
        
        for book in books:
            report += f"{book[0]:<5} {book[1]:<30} {book[2]:<20} ${book[5]:<9.2f} {book[7]:<8}\n"
        
        report += f"\nTotal Available Books: {len(books)}"
        self.report_text.insert(1.0, report)
    
    def show_issued_books(self):
        """Show issued books report"""
        issues = self.db.get_all_issues()
        self.report_text.delete(1.0, tk.END)
        
        report = "=== ISSUED BOOKS REPORT ===\n\n"
        report += f"{'Issue ID':<10} {'Book ID':<8} {'Student ID':<12} {'Issue Date':<12} {'Due Date':<12} {'Fine':<8}\n"
        report += "-" * 70 + "\n"
        
        for issue in issues:
            return_date = issue[5] if issue[5] else "Not Returned"
            fine = f"${issue[6]:.2f}" if issue[6] else "N/A"
            report += f"{issue[0]:<10} {issue[1]:<8} {issue[2]:<12} {issue[3]:<12} {issue[4]:<12} {fine:<8}\n"
        
        report += f"\nTotal Issued Books: {len(issues)}"
        self.report_text.insert(1.0, report)
    
    def show_overdue_books(self):
        """Show overdue books report"""
        overdue_issues = self.db.get_overdue_issues()
        self.report_text.delete(1.0, tk.END)
        
        report = "=== OVERDUE BOOKS REPORT ===\n\n"
        report += f"{'Issue ID':<10} {'Book ID':<8} {'Student ID':<12} {'Due Date':<12} {'Days Overdue':<15} {'Fine':<8}\n"
        report += "-" * 75 + "\n"
        
        for issue in overdue_issues:
            days_overdue = (datetime.now() - datetime.strptime(issue[4], '%Y-%m-%d')).days
            fine = days_overdue * 0.50  # $0.50 per day
            report += f"{issue[0]:<10} {issue[1]:<8} {issue[2]:<12} {issue[4]:<12} {days_overdue:<15} ${fine:<7.2f}\n"
        
        report += f"\nTotal Overdue Books: {len(overdue_issues)}"
        self.report_text.insert(1.0, report)
    
    def show_statistics(self):
        """Show library statistics"""
        stats = self.db.get_library_statistics()
        self.report_text.delete(1.0, tk.END)
        
        report = "=== LIBRARY STATISTICS ===\n\n"
        report += f"Total Books: {stats['total_books']}\n"
        report += f"Available Books: {stats['available_books']}\n"
        report += f"Issued Books: {stats['issued_books']}\n"
        report += f"Total Students: {stats['total_students']}\n"
        report += f"Total Users: {stats['total_users']}\n"
        report += f"Total Stock Value: ${stats['total_stock_value']:.2f}\n"
        report += f"Total Purchases: ${stats['total_purchases']:.2f}\n"
        report += f"Total Sales: ${stats['total_sales']:.2f}\n"
        report += f"Net Value: ${stats['total_stock_value'] - stats['total_purchases'] + stats['total_sales']:.2f}\n"
        
        self.report_text.insert(1.0, report)
    
    # User Management Methods (Admin only)
    def add_user(self):
        """Add a new user"""
        username = self.user_username_entry.get().strip()
        password = self.user_password_entry.get().strip()
        role = self.user_role_var.get()
        
        if not all([username, password]):
            messagebox.showerror("Error", "Please fill all fields!")
            return
        
        if len(password) < 6:
            messagebox.showerror("Error", "Password must be at least 6 characters!")
            return
        
        success, message = self.db.add_user(username, password, role)
        if success:
            messagebox.showinfo("Success", message)
            self.user_username_entry.delete(0, tk.END)
            self.user_password_entry.delete(0, tk.END)
            self.show_all_users()
        else:
            messagebox.showerror("Error", message)
    
    def show_all_users(self):
        """Show all users"""
        users = self.db.get_all_users()
        self.display_users(users)
    
    def display_users(self, users):
        """Display users in the treeview"""
        # Clear existing items
        for item in self.users_tree.get_children():
            self.users_tree.delete(item)
        
        # Add new items
        for user in users:
            self.users_tree.insert('', 'end', values=(
                user[0], user[1], user[3], user[4]
            ))
    
    def logout(self):
        """Logout user and return to login"""
        self.current_user = None
        self.current_role = None
        
        # Destroy notebook
        if hasattr(self, 'notebook'):
            self.notebook.destroy()
        
        # Show login again
        self.show_login()
    
    def run(self):
        """Start the application"""
        self.root.mainloop()

if __name__ == "__main__":
    app = LibraryManagementSystem()
    app.run()