class Node:
    def __init__(self, category):
        self.category = category
        self.next = None

class StudentLinkedList:
    def __init__(self):
        self.head = None
        self.setup_categories()
    
    def setup_categories(self):
        # Create circular linked list: Sports -> Cultural -> Academics -> Sports
        sports = Node("Sports")
        cultural = Node("Cultural")
        academics = Node("Academics")
        
        sports.next = cultural
        cultural.next = academics
        academics.next = sports
        
        self.head = sports
    
    def get_next_category(self, current_category):
        current = self.head
        while current:
            if current.category == current_category:
                return current.next.category
            current = current.next
            if current == self.head:  # Prevent infinite loop
                break
        return "Sports"  # Default
    
    def get_all_categories(self):
        categories = []
        current = self.head
        for _ in range(3):  # We know there are 3 categories
            categories.append(current.category)
            current = current.next
        return categories