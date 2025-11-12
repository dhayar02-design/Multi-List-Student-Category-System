# 🎮 Multi-List Student Category System

A retro-themed student management system with multiple categories (Sports, Cultural, Academics) built using Flask, HTML/CSS/JavaScript, and Excel database.

## 🚀 Features

- **Retro 80s/90s Computer Interface** with neon colors and pixel fonts
- **Multi-Category Management**: Sports, Cultural, Academics
- **Data Structures Implementation**:
  - **List**: Main student storage
  - **Stack**: Undo functionality (recently added students)
  - **Queue**: Pending student registrations
  - **Linked List**: Category navigation
- **CRUD Operations**: Add, Search, Sort, Delete students
- **Excel Database**: Real-time data persistence
- **Responsive Design** with retro aesthetics
- **Sound Effects**: Retro beeps and clicks

## 📁 Project Structure

```
ds mini project/
├── app.py                          # Flask backend server
├── requirements.txt                # Python dependencies
├── students_database.xlsx          # Excel database (auto-created)
├── data_structures/
│   ├── __init__.py
│   ├── student_list.py            # List ADT implementation
│   ├── student_stack.py           # Stack ADT implementation
│   ├── student_queue.py           # Queue ADT implementation
│   └── student_linkedlist.py      # Linked List ADT implementation
├── templates/
│   ├── index.html                 # Home page
│   └── category.html              # Category management page
└── static/
    ├── style.css                  # Retro styling
    ├── script.js                  # Home page JavaScript
    └── category.js                # Category page JavaScript
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7+
- VS Code (recommended)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python app.py
```

### Step 3: Open in Browser
Navigate to: `http://localhost:5000`

## 🎯 How to Use

### Home Page
- Click on category cards (Sports, Cultural, Academics) to manage students
- Use keyboard shortcuts: 1, 2, 3 for quick navigation
- Press ESC to exit

### Category Pages
- **Add Student**: Fill the form and click "ADD STUDENT"
- **Search**: Type in search box to find students by name, email, or ID
- **Sort**: Click "SORT BY NAME" or "SORT BY ID" buttons
- **Delete**: Click "DELETE" button on any student card
- **Undo**: Click "UNDO" to remove the last added student

### Keyboard Shortcuts
- `Ctrl+N`: Focus on name input
- `Ctrl+F`: Focus on search box
- `Ctrl+Z`: Undo last addition
- `ESC`: Go back to home

## 🔧 Data Structures Used

1. **List (student_list.py)**
   - Stores all students
   - Supports CRUD operations
   - Category filtering and searching

2. **Stack (student_stack.py)**
   - Manages recently added students
   - Implements undo functionality
   - LIFO (Last In, First Out) principle

3. **Queue (student_queue.py)**
   - Handles pending registrations
   - FIFO (First In, First Out) principle
   - Processes students before adding to main list

4. **Linked List (student_linkedlist.py)**
   - Circular navigation between categories
   - Sports → Cultural → Academics → Sports

## 📊 API Endpoints

- `GET /` - Home page
- `GET /<category>` - Category page
- `GET /api/students/<category>` - Get students by category
- `POST /api/add_student` - Add new student
- `POST /api/search_student` - Search students
- `POST /api/delete_student` - Delete student
- `POST /api/sort_students` - Sort students
- `POST /api/undo_last` - Undo last addition

## 🎨 Theme Features

- **Retro Color Scheme**: Black background, neon green text, colorful accents
- **Pixel Font**: VT323 monospace font for authentic retro feel
- **Sound Effects**: Click sounds, success/error beeps
- **Animations**: Blinking cursors, hover effects, smooth transitions
- **Responsive Design**: Works on desktop and mobile devices

## 🔍 Troubleshooting

### Common Issues:

1. **Module not found error**:
   ```bash
   pip install flask openpyxl
   ```

2. **Port already in use**:
   - Change port in app.py: `app.run(debug=True, port=5001)`

3. **Excel file permissions**:
   - Close Excel if the database file is open
   - Check file permissions in the project directory

## 🚀 Running in VS Code

1. Open the project folder in VS Code
2. Open terminal in VS Code (`Ctrl+``)
3. Run: `python app.py`
4. Click on the localhost link in terminal or go to `http://localhost:5000`

## 📝 Sample Data

The system automatically creates sample data:
- **Sports**: Alex Johnson (ID: 1)
- **Cultural**: Sarah Chen (ID: 2)  
- **Academics**: Mike Davis (ID: 3)

## 🎮 Enjoy the Retro Experience!

Navigate through the nostalgic interface and manage your students with style! 🕹️