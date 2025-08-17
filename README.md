# Library Management System

A comprehensive Python-based Library Management System with SQLite database and Tkinter GUI. This system provides complete management of books, students, book issues, and transactions with a user-friendly interface.

## 🚀 Features

### 🔐 Authentication System
- **User Management**: Admin and Librarian roles
- **Secure Login**: Password hashing for security
- **Role-based Access**: Different permissions for different user types

### 📚 Book Management
- **Add New Books**: Title, Author, Publication, Year, Price, Stock Quantity
- **Update Book Details**: Modify any book information
- **Delete Books**: Remove books from the system
- **Search Books**: Find books by ID, Title, or Author
- **Stock Management**: Track available quantity and availability status

### �� Student Management
- **Student Registration**: Name, Course, Year, Contact, Email
- **Update Student Details**: Modify student information
- **Delete Students**: Remove student records
- **Search Students**: Find students by ID or Name

### 📖 Issue & Return Management
- **Issue Books**: Assign books to students with due dates
- **Return Books**: Process book returns
- **Fine Calculation**: Automatic fine calculation for overdue books
- **Issue Tracking**: Monitor all book issues and returns

### �� Buy & Sell Books
- **Purchase Books**: Add new books to inventory with vendor details
- **Sell Books**: Record book sales with buyer information
- **Transaction History**: Complete log of all purchases and sales
- **Stock Updates**: Automatic inventory management

### 📊 Reports & Analytics
- **Available Books**: List of all available books with prices
- **Issued Books**: Current book issues and due dates
- **Overdue Books**: Late returns with fine calculations
- **Library Statistics**: Comprehensive system overview
- **Transaction Reports**: Purchase and sale summaries

## 🛠️ Technology Stack

- **Backend**: SQLite3 (Lightweight, file-based database)
- **Frontend**: Tkinter (Python's standard GUI toolkit)
- **Language**: Python 3.x
- **Architecture**: Object-Oriented Programming (OOP)
- **Security**: SHA-256 password hashing

## 📋 Requirements

- Python 3.6 or higher
- No external packages required (uses built-in modules)

## 🚀 Installation

1. **Clone or Download** the project files
2. **Ensure Python 3.6+** is installed on your system
3. **Run the application**:
   ```bash
   python library_system.py
   ```

## 🔑 Default Login

**Admin Account:**
- Username: `admin`
- Password: `admin123`

**Note**: Change the default password after first login for security.

## �� Usage Guide

### 1. **Login**
- Launch the application
- Enter username and password
- Click "Login" or press Enter

### 2. **Dashboard Navigation**
- **Books Management**: Add, edit, delete, and search books
- **Students Management**: Register and manage students
- **Issue & Return**: Handle book lending and returns
- **Buy & Sell Books**: Manage inventory purchases and sales
- **Reports & Search**: Generate various reports
- **Users Management**: Manage user accounts (Admin only)

### 3. **Book Operations**
- **Add Book**: Fill in all required fields and click "Add Book"
- **Edit Book**: Double-click on any book in the list
- **Delete Book**: Use the edit dialog to remove books
- **Search**: Use the search function to find specific books

### 4. **Student Operations**
- **Register Student**: Fill in student details and click "Add Student"
- **Edit Student**: Double-click on any student in the list
- **Search**: Find students by name or ID

### 5. **Issue & Return**
- **Issue Book**: Enter Book ID, Student ID, and due days
- **Return Book**: Enter Issue ID to process returns
- **View Issues**: See all current book issues

### 6. **Buy & Sell**
- **Buy Books**: Record new book purchases with vendor details
- **Sell Books**: Record book sales with buyer information
- **View Transactions**: Filter by transaction type

### 7. **Reports**
- **Available Books**: View all books currently in stock
- **Issued Books**: Check current book loans
- **Overdue Books**: Identify late returns
- **Statistics**: Get comprehensive system overview

## ��️ Database Schema

### Users Table
- `user_id` (Primary Key)
- `username` (Unique)
- `password` (SHA-256 hashed)
- `role` (Admin/Librarian)
- `created_date`

### Books Table
- `book_id` (Primary Key)
- `title`
- `author`
- `publication`
- `year`
- `price`
- `available` (Boolean)
- `stock_quantity`
- `created_date`

### Students Table
- `student_id` (Primary Key)
- `name`
- `course`
- `year`
- `contact`
- `email`
- `registration_date`

### Issues Table
- `issue_id` (Primary Key)
- `book_id` (Foreign Key)
- `student_id` (Foreign Key)
- `issue_date`
- `due_date`
- `return_date`
- `fine`

### Transactions Table
- `transaction_id` (Primary Key)
- `book_id` (Foreign Key)
- `transaction_type` (BUY/SELL)
- `quantity`
- `price`
- `vendor_buyer`
- `transaction_date`
- `notes`

## �� Customization

### Adding New Fields
- Modify the database schema in `database_operations.py`
- Update the GUI elements in `library_system.py`
- Adjust the display methods accordingly

### Changing Fine Calculation
- Modify the fine calculation logic in `database_operations.py`
- Default: $1 per day after due date

### Adding New Reports
- Create new methods in the reports section
- Add corresponding GUI elements

## 🐛 Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Ensure the application has write permissions in the directory
   - Check if SQLite3 is available in your Python installation

2. **GUI Not Displaying**
   - Verify Tkinter is installed: `python -c "import tkinter"`
   - On Linux, install: `sudo apt-get install python3-tk`

3. **Login Issues**
   - Use default credentials: admin/admin123
   - Check database file permissions

4. **Performance Issues**
   - Large datasets may slow down the interface
   - Consider implementing pagination for large lists

### Error Messages
- **"Book not found"**: Verify the Book ID exists
- **"Student not found"**: Check Student ID in the system
- **"Insufficient stock"**: Book quantity is not available
- **"Book currently issued"**: Cannot delete/update issued books

## 🤝 Contributing

1. **Fork** the repository
2. **Create** a feature branch
3. **Make** your changes
4. **Test** thoroughly
5. **Submit** a pull request

### Development Guidelines
- Follow PEP 8 style guidelines
- Add comments for complex logic
- Test all functionality before submitting
- Update documentation for new features

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Author

**Naveen Techno**
- **GitHub**: [@Naveentechno](https://github.com/Naveentechno)
- **Email**: [Your Email]
- **Website**: [Your Website]

## �� Acknowledgments

- **Python Community** for excellent documentation
- **Tkinter Developers** for the GUI framework
- **SQLite Team** for the lightweight database
- **Open Source Contributors** for inspiration and support

## 📞 Support

If you encounter any issues or have questions:

1. **Check** the troubleshooting section above
2. **Search** existing issues in the repository
3. **Create** a new issue with detailed information
4. **Contact** the author directly

### Issue Reporting
When reporting issues, please include:
- **Operating System** and version
- **Python version**
- **Error messages** (if any)
- **Steps to reproduce** the problem
- **Expected vs actual behavior**

---

**Happy Library Managing! ��✨**