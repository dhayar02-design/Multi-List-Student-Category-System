class StudentList:
    def __init__(self):
        self.students = []
    
    def add_student(self, student):
        self.students.append(student)
    
    def get_all_students(self):
        return self.students
    
    def get_by_category(self, category):
        if category.lower() == 'all':
            return self.students
        return [s for s in self.students if s['category'].lower() == category.lower()]
    
    def search_students(self, query, category='all'):
        students = self.get_by_category(category)
        query = query.lower()
        return [s for s in students if 
                query in s['name'].lower() or 
                query in s['email'].lower() or 
                query in str(s['id'])]
    
    def delete_student(self, student_id):
        for i, student in enumerate(self.students):
            if student['id'] == student_id:
                del self.students[i]
                return True
        return False
    
    def sort_students(self, category, sort_by):
        students = self.get_by_category(category)
        if sort_by == 'name':
            return sorted(students, key=lambda x: x['name'])
        elif sort_by == 'id':
            return sorted(students, key=lambda x: x['id'])
        return students