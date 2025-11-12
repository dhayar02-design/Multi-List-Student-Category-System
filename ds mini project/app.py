from flask import Flask, render_template, request, jsonify
import openpyxl
import os
from data_structures.student_list import StudentList
from data_structures.student_stack import StudentStack
from data_structures.student_queue import StudentQueue
from data_structures.student_linkedlist import StudentLinkedList

app = Flask(__name__)

# Initialize data structures
student_list = StudentList()
recent_stack = StudentStack()
pending_queue = StudentQueue()
category_nav = StudentLinkedList()

EXCEL_FILE = 'students_database.xlsx'

def init_excel():
    if not os.path.exists(EXCEL_FILE):
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Students"
        ws.append(["ID", "Name", "Category", "Email", "Phone"])
        # Sample data
        ws.append([1, "Alex Johnson", "Sports", "alex@email.com", "123-456-7890"])
        ws.append([2, "Sarah Chen", "Cultural", "sarah@email.com", "234-567-8901"])
        ws.append([3, "Mike Davis", "Academics", "mike@email.com", "345-678-9012"])
        wb.save(EXCEL_FILE)

def load_data():
    if os.path.exists(EXCEL_FILE):
        wb = openpyxl.load_workbook(EXCEL_FILE)
        ws = wb.active
        for row in ws.iter_rows(min_row=2, values_only=True):
            if row[0]:
                student = {
                    'id': row[0],
                    'name': row[1],
                    'category': row[2],
                    'email': row[3],
                    'phone': row[4]
                }
                student_list.add_student(student)

def save_to_excel():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Students"
    ws.append(["ID", "Name", "Category", "Email", "Phone"])
    
    for student in student_list.get_all_students():
        ws.append([student['id'], student['name'], student['category'], student['email'], student['phone']])
    
    wb.save(EXCEL_FILE)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/<category>')
def category_page(category):
    return render_template('category.html', category=category.title())

@app.route('/api/students/<category>')
def get_students(category):
    students = student_list.get_by_category(category)
    return jsonify(students)

@app.route('/api/add_student', methods=['POST'])
def add_student():
    data = request.json
    student = {
        'id': data['id'],
        'name': data['name'],
        'category': data['category'],
        'email': data['email'],
        'phone': data['phone']
    }
    
    # Add to pending queue first
    pending_queue.enqueue(student)
    
    # Process from queue to main list
    processed_student = pending_queue.dequeue()
    student_list.add_student(processed_student)
    
    # Add to recent stack for undo functionality
    recent_stack.push(processed_student)
    
    save_to_excel()
    return jsonify({'success': True, 'message': 'Student added successfully'})

@app.route('/api/search_student', methods=['POST'])
def search_student():
    data = request.json
    query = data['query']
    category = data.get('category', 'all')
    
    results = student_list.search_students(query, category)
    return jsonify(results)

@app.route('/api/delete_student', methods=['POST'])
def delete_student():
    data = request.json
    student_id = data['id']
    
    success = student_list.delete_student(student_id)
    if success:
        save_to_excel()
        return jsonify({'success': True, 'message': 'Student deleted successfully'})
    return jsonify({'success': False, 'message': 'Student not found'})

@app.route('/api/sort_students', methods=['POST'])
def sort_students():
    data = request.json
    category = data['category']
    sort_by = data['sort_by']
    
    students = student_list.sort_students(category, sort_by)
    return jsonify(students)

@app.route('/api/undo_last', methods=['POST'])
def undo_last():
    last_student = recent_stack.pop()
    if last_student:
        student_list.delete_student(last_student['id'])
        save_to_excel()
        return jsonify({'success': True, 'message': 'Last addition undone'})
    return jsonify({'success': False, 'message': 'No recent additions to undo'})

@app.route('/api/pending_count')
def pending_count():
    return jsonify({'count': pending_queue.size()})

if __name__ == '__main__':
    init_excel()
    load_data()
    app.run(debug=True, port=5000)