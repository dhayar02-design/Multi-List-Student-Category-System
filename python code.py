 #!/usr/bin/env python3
"""
Multi-List Student Category System (Sports/Cultural/Academics)

Data Structures used:
- Array/List: central directory (hash map + lists for reporting)
- Singly Linked List: membership lists per category (stores student IDs)
- Stack: per-student achievements (LIFO)
- Queue: event registrations per category (FIFO)

Author: (you)
"""

from dataclasses import dataclass, field
from typing import Any, Dict, Iterator, Optional, List as PyList
from collections import deque


# =========================
# Basic ADTs Implementations
# =========================

class Stack:
    """Array-backed Stack (LIFO) for student achievements."""
    def _init_(self):
        self._a: PyList[Any] = []

    def push(self, x: Any) -> None:
        self._a.append(x)

    def pop(self) -> Any:
        if not self._a:
            raise IndexError("pop from empty Stack")
        return self._a.pop()

    def peek(self) -> Any:
        if not self._a:
            raise IndexError("peek from empty Stack")
        return self._a[-1]

    def is_empty(self) -> bool:
        return not self._a

    def _len_(self) -> int:
        return len(self._a)

    def _iter_(self) -> Iterator[Any]:
        # iterate from top to bottom
        for i in range(len(self._a)-1, -1, -1):
            yield self._a[i]


class Queue:
    """Queue (FIFO) for event registrations."""
    def _init_(self):
        self._q: deque[Any] = deque()

    def enqueue(self, x: Any) -> None:
        self._q.append(x)

    def dequeue(self) -> Any:
        if not self._q:
            raise IndexError("dequeue from empty Queue")
        return self._q.popleft()

    def peek(self) -> Any:
        if not self._q:
            raise IndexError("peek from empty Queue")
        return self._q[0]

    def is_empty(self) -> bool:
        return not self._q

    def _len_(self) -> int:
        return len(self._q)

    def _iter_(self) -> Iterator[Any]:
        return iter(self._q)


# -------------------------
# Singly Linked List (LL)
# -------------------------

class _Node:
    _slots_ = ("data", "next")
    def _init_(self, data: Any):
        self.data = data
        self.next: Optional["_Node"] = None

class LinkedList:
    """
    Singly Linked List to store student IDs for category membership.
    We insert at tail (preserves join order). Remove by value.
    """
    def _init_(self):
        self.head: Optional[_Node] = None
        self.tail: Optional[_Node] = None
        self._size = 0

    def insert_end(self, value: Any) -> None:
        node = _Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def remove(self, value: Any) -> bool:
        prev = None
        cur = self.head
        while cur:
            if cur.data == value:
                if prev is None:
                    # removing head
                    self.head = cur.next
                else:
                    prev.next = cur.next
                if cur == self.tail:
                    self.tail = prev
                self._size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def _contains_(self, value: Any) -> bool:
        cur = self.head
        while cur:
            if cur.data == value:
                return True
            cur = cur.next
        return False

    def _len_(self) -> int:
        return self._size

    def _iter_(self) -> Iterator[Any]:
        cur = self.head
        while cur:
            yield cur.data
            cur = cur.next


# =========================
# Domain Model
# =========================

CATEGORIES = ("Academics", "Sports", "Cultural")

@dataclass
class Student:
    sid: str
    name: str
    year: int
    department: str
    achievements: Stack = field(default_factory=Stack)  # Stack of strings

class StudentDirectory:
    """
    Central 'List' + Hash Map: quick lookup of students by ID.
    """
    def _init_(self):
        self._by_id: Dict[str, Student] = {}

    def add(self, student: Student) -> None:
        if student.sid in self._by_id:
            raise ValueError(f"Student ID {student.sid} already exists.")
        self._by_id[student.sid] = student

    def get(self, sid: str) -> Student:
        if sid not in self._by_id:
            raise KeyError(f"No student with ID {sid}")
        return self._by_id[sid]

    def exists(self, sid: str) -> bool:
        return sid in self._by_id

    def all(self) -> PyList[Student]:
        return list(self._by_id.values())


class CategoryManager:
    """
    Manages membership per category using Linked Lists.
    """
    def _init_(self):
        self._lists: Dict[str, LinkedList] = {cat: LinkedList() for cat in CATEGORIES}

    def enroll(self, category: str, sid: str) -> None:
        self._validate_category(category)
        ll = self._lists[category]
        if sid in ll:
            return  # already enrolled
        ll.insert_end(sid)

    def unenroll(self, category: str, sid: str) -> bool:
        self._validate_category(category)
        return self._lists[category].remove(sid)

    def members(self, category: str) -> LinkedList:
        self._validate_category(category)
        return self._lists[category]

    def _validate_category(self, category: str) -> None:
        if category not in self._lists:
            raise ValueError(f"Unknown category '{category}'. Valid: {CATEGORIES}")


class EventBook:
    """
    Event queues per category (Queue ADT).
    """
    def _init_(self):
        # mapping: category -> event_name -> Queue[sid]
        self._events: Dict[str, Dict[str, Queue]] = {cat: {} for cat in CATEGORIES}

    def register(self, category: str, event_name: str, sid: str) -> None:
        self._check_cat(category)
        cat_events = self._events[category]
        if event_name not in cat_events:
            cat_events[event_name] = Queue()
        cat_events[event_name].enqueue(sid)

    def next_participant(self, category: str, event_name: str) -> str:
        self._check_cat(category)
        q = self._get_queue(category, event_name)
        return q.dequeue()

    def peek_next(self, category: str, event_name: str) -> str:
        self._check_cat(category)
        q = self._get_queue(category, event_name)
        return q.peek()

    def list_event(self, category: str, event_name: str) -> PyList[str]:
        self._check_cat(category)
        q = self._get_queue(category, event_name)
        return list(iter(q))

    def events_in_category(self, category: str) -> PyList[str]:
        self._check_cat(category)
        return list(self._events[category].keys())

    def _get_queue(self, category: str, event_name: str) -> Queue:
        cat_events = self._events[category]
        if event_name not in cat_events:
            raise KeyError(f"No event named '{event_name}' in category '{category}'.")
        return cat_events[event_name]

    def _check_cat(self, category: str) -> None:
        if category not in self._events:
            raise ValueError(f"Unknown category '{category}'. Valid: {CATEGORIES}")


# =========================
# System Facade
# =========================

class StudentSystem:
    """
    High-level API combining all ADTs.
    """
    def _init_(self):
        self.students = StudentDirectory()
        self.categories = CategoryManager()
        self.events = EventBook()

    # ---- Student ops ----
    def add_student(self, sid: str, name: str, year: int, dept: str) -> None:
        self.students.add(Student(sid=sid, name=name, year=year, department=dept))

    def push_achievement(self, sid: str, text: str) -> None:
        s = self.students.get(sid)
        s.achievements.push(text)

    def pop_achievement(self, sid: str) -> str:
        s = self.students.get(sid)
        return s.achievements.pop()

    def list_achievements(self, sid: str) -> PyList[str]:
        s = self.students.get(sid)
        return list(s.achievements)

    # ---- Category ops ----
    def enroll_category(self, sid: str, category: str) -> None:
        if not self.students.exists(sid):
            raise KeyError(f"Student {sid} not found.")
        self.categories.enroll(category, sid)

    def unenroll_category(self, sid: str, category: str) -> bool:
        return self.categories.unenroll(category, sid)

    def list_members(self, category: str) -> PyList[Student]:
        ids = list(self.categories.members(category))
        return [self.students.get(sid) for sid in ids]

    # ---- Event ops ----
    def register_event(self, sid: str, category: str, event_name: str) -> None:
        if not self.students.exists(sid):
            raise KeyError(f"Student {sid} not found.")
        if sid not in self.categories.members(category):
            raise PermissionError(f"Student {sid} is not enrolled in {category}. Enroll first.")
        self.events.register(category, event_name, sid)

    def next_event_participant(self, category: str, event_name: str) -> Student:
        sid = self.events.next_participant(category, event_name)
        return self.students.get(sid)

    def peek_event_participant(self, category: str, event_name: str) -> Student:
        sid = self.events.peek_next(category, event_name)
        return self.students.get(sid)

    def list_event_queue(self, category: str, event_name: str) -> PyList[Student]:
        ids = self.events.list_event(category, event_name)
        return [self.students.get(sid) for sid in ids]


# =========================
# Simple Text Menu (Demo)
# =========================

def demo_menu():
    sys = StudentSystem()

    # Seed sample data for quick testing
    sys.add_student("S101", "Aravindh GB", 3, "CSE")
    sys.add_student("S102", "Nikita Jogi", 2, "ECE")
    sys.add_student("S103", "Rahul Verma", 1, "MECH")

    sys.enroll_category("S101", "Academics")
    sys.enroll_category("S101", "Sports")
    sys.enroll_category("S102", "Cultural")
    sys.enroll_category("S103", "Sports")

    sys.push_achievement("S101", "Won Hackathon 2025")
    sys.push_achievement("S101", "CGPA 9.1")
    sys.push_achievement("S102", "Solo Dance Silver")

    sys.register_event("S101", "Sports", "Cricket Trials")
    sys.register_event("S103", "Sports", "Cricket Trials")
    sys.register_event("S102", "Cultural", "Dance Auditions")

    MENU = """
======== Student Category System (Lists / LL / Stack / Queue) ========
1) Add Student
2) Enroll in Category
3) Add Achievement (push)
4) Remove Achievement (pop)
5) List Achievements (top->bottom)
6) List Members by Category
7) Register for Event (enqueue)
8) View Next Event Participant (peek)
9) Call Next Event Participant (dequeue)
10) Show Event Queue
0) Exit
======================================================================
Choose: """
    while True:
        try:
            choice = input(MENU).strip()
            if choice == "0":
                print("Bye!")
                break

            elif choice == "1":
                sid = input("Student ID: ").strip()
                name = input("Name: ").strip()
                year = int(input("Year: ").strip())
                dept = input("Department: ").strip()
                sys.add_student(sid, name, year, dept)
                print("Added.")

            elif choice == "2":
                sid = input("Student ID: ").strip()
                category = input(f"Category {CATEGORIES}: ").strip().title()
                sys.enroll_category(sid, category)
                print("Enrolled.")

            elif choice == "3":
                sid = input("Student ID: ").strip()
                text = input("Achievement: ").strip()
                sys.push_achievement(sid, text)
                print("Pushed to Stack.")

            elif choice == "4":
                sid = input("Student ID: ").strip()
                popped = sys.pop_achievement(sid)
                print("Popped:", popped)

            elif choice == "5":
                sid = input("Student ID: ").strip()
                ach = sys.list_achievements(sid)
                print("Achievements (Top->Bottom):")
                for a in ach:
                    print(" -", a)

            elif choice == "6":
                category = input(f"Category {CATEGORIES}: ").strip().title()
                members = sys.list_members(category)
                print(f"Members in {category} (via LinkedList traversal):")
                for m in members:
                    print(f" - {m.sid}: {m.name} (Y{m.year},{m.department})")

            elif choice == "7":
                sid = input("Student ID: ").strip()
                category = input(f"Category {CATEGORIES}: ").strip().title()
                event = input("Event Name: ").strip()
                sys.register_event(sid, category, event)
                print("Registered (enqueued).")

            elif choice == "8":
                category = input(f"Category {CATEGORIES}: ").strip().title()
                event = input("Event Name: ").strip()
                stu = sys.peek_event_participant(category, event)
                print(f"Next up: {stu.sid} - {stu.name}")

            elif choice == "9":
                category = input(f"Category {CATEGORIES}: ").strip().title()
                event = input("Event Name: ").strip()
                stu = sys.next_event_participant(category, event)
                print(f"Calling: {stu.sid} - {stu.name}")

            elif choice == "10":
                category = input(f"Category {CATEGORIES}: ").strip().title()
                event = input("Event Name: ").strip()
                q = sys.list_event_queue(category, event)
                print(f"Queue for {event} ({category}) [front -> back]:")
                for s in q:
                    print(f" - {s.sid}: {s.name}")

            else:
                print("Invalid choice.")

        except Exception as e:
            print("Error:", e)


# =========================
# Entry Point
# =========================

if _name_ == "_main_":
    demo_menu()