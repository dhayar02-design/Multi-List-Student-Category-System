let students = [];

// Load students when page loads
document.addEventListener('DOMContentLoaded', function() {
    loadStudents();
    setupEventListeners();
});

function setupEventListeners() {
    document.getElementById('addStudentForm').addEventListener('submit', addStudent);
    document.getElementById('searchQuery').addEventListener('input', debounce(searchStudents, 300));
}

async function loadStudents() {
    try {
        const response = await fetch(`/api/students/${currentCategory}`);
        students = await response.json();
        displayStudents(students);
        updateStatus(`Loaded ${students.length} students`);
    } catch (error) {
        console.error('Error loading students:', error);
        updateStatus('Error loading students');
    }
}

function displayStudents(studentList) {
    const container = document.getElementById('studentsList');
    const noResults = document.getElementById('noResults');
    
    if (studentList.length === 0) {
        container.innerHTML = '';
        noResults.style.display = 'block';
        return;
    }
    
    noResults.style.display = 'none';
    container.innerHTML = studentList.map(student => `
        <div class="student-card">
            <div class="student-info">
                <div class="student-name">${student.name}</div>
                <div class="student-details">
                    ID: ${student.id} | Email: ${student.email} | Phone: ${student.phone}
                </div>
            </div>
            <button class="delete-btn" onclick="deleteStudent(${student.id})">DELETE</button>
        </div>
    `).join('');
    
    document.getElementById('studentCount').textContent = `${studentList.length} students`;
}

async function addStudent(event) {
    event.preventDefault();
    
    const formData = {
        id: parseInt(document.getElementById('studentId').value),
        name: document.getElementById('studentName').value,
        category: currentCategory,
        email: document.getElementById('studentEmail').value,
        phone: document.getElementById('studentPhone').value
    };
    
    try {
        const response = await fetch('/api/add_student', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        const result = await response.json();
        
        if (result.success) {
            updateStatus('Student added successfully');
            document.getElementById('addStudentForm').reset();
            loadStudents();
            playSuccessSound();
        } else {
            updateStatus('Error adding student');
            playErrorSound();
        }
    } catch (error) {
        console.error('Error adding student:', error);
        updateStatus('Error adding student');
        playErrorSound();
    }
}

async function deleteStudent(studentId) {
    if (!confirm('Delete this student?')) return;
    
    try {
        const response = await fetch('/api/delete_student', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ id: studentId })
        });
        
        const result = await response.json();
        
        if (result.success) {
            updateStatus('Student deleted successfully');
            loadStudents();
            playSuccessSound();
        } else {
            updateStatus('Error deleting student');
            playErrorSound();
        }
    } catch (error) {
        console.error('Error deleting student:', error);
        updateStatus('Error deleting student');
        playErrorSound();
    }
}

async function searchStudents() {
    const query = document.getElementById('searchQuery').value;
    
    if (!query.trim()) {
        displayStudents(students);
        return;
    }
    
    try {
        const response = await fetch('/api/search_student', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ 
                query: query,
                category: currentCategory 
            })
        });
        
        const results = await response.json();
        displayStudents(results);
        updateStatus(`Found ${results.length} matching students`);
    } catch (error) {
        console.error('Error searching students:', error);
        updateStatus('Error searching students');
    }
}

async function sortStudents(sortBy) {
    try {
        const response = await fetch('/api/sort_students', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ 
                category: currentCategory,
                sort_by: sortBy 
            })
        });
        
        const sortedStudents = await response.json();
        displayStudents(sortedStudents);
        updateStatus(`Sorted by ${sortBy}`);
        playClickSound();
    } catch (error) {
        console.error('Error sorting students:', error);
        updateStatus('Error sorting students');
    }
}

async function undoLast() {
    try {
        const response = await fetch('/api/undo_last', {
            method: 'POST'
        });
        
        const result = await response.json();
        
        if (result.success) {
            updateStatus('Last addition undone');
            loadStudents();
            playSuccessSound();
        } else {
            updateStatus('No recent additions to undo');
            playErrorSound();
        }
    } catch (error) {
        console.error('Error undoing last action:', error);
        updateStatus('Error undoing last action');
    }
}

function goHome() {
    window.location.href = '/';
}

function updateStatus(message) {
    document.getElementById('statusMessage').textContent = message;
    setTimeout(() => {
        document.getElementById('statusMessage').textContent = 'Ready';
    }, 3000);
}

// Sound effects
function playClickSound() {
    const audioContext = new (window.AudioContext || window.webkitAudioContext)();
    const oscillator = audioContext.createOscillator();
    const gainNode = audioContext.createGain();
    
    oscillator.connect(gainNode);
    gainNode.connect(audioContext.destination);
    
    oscillator.frequency.setValueAtTime(800, audioContext.currentTime);
    oscillator.type = 'square';
    
    gainNode.gain.setValueAtTime(0.1, audioContext.currentTime);
    gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.1);
    
    oscillator.start(audioContext.currentTime);
    oscillator.stop(audioContext.currentTime + 0.1);
}

function playSuccessSound() {
    const audioContext = new (window.AudioContext || window.webkitAudioContext)();
    const oscillator = audioContext.createOscillator();
    const gainNode = audioContext.createGain();
    
    oscillator.connect(gainNode);
    gainNode.connect(audioContext.destination);
    
    oscillator.frequency.setValueAtTime(600, audioContext.currentTime);
    oscillator.frequency.setValueAtTime(800, audioContext.currentTime + 0.1);
    oscillator.type = 'sine';
    
    gainNode.gain.setValueAtTime(0.1, audioContext.currentTime);
    gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.2);
    
    oscillator.start(audioContext.currentTime);
    oscillator.stop(audioContext.currentTime + 0.2);
}

function playErrorSound() {
    const audioContext = new (window.AudioContext || window.webkitAudioContext)();
    const oscillator = audioContext.createOscillator();
    const gainNode = audioContext.createGain();
    
    oscillator.connect(gainNode);
    gainNode.connect(audioContext.destination);
    
    oscillator.frequency.setValueAtTime(300, audioContext.currentTime);
    oscillator.type = 'sawtooth';
    
    gainNode.gain.setValueAtTime(0.1, audioContext.currentTime);
    gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.3);
    
    oscillator.start(audioContext.currentTime);
    oscillator.stop(audioContext.currentTime + 0.3);
}

// Debounce function for search
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Keyboard shortcuts
document.addEventListener('keydown', function(event) {
    if (event.ctrlKey) {
        switch(event.key) {
            case 'n':
                event.preventDefault();
                document.getElementById('studentName').focus();
                break;
            case 'f':
                event.preventDefault();
                document.getElementById('searchQuery').focus();
                break;
            case 'z':
                event.preventDefault();
                undoLast();
                break;
        }
    }
    
    if (event.key === 'Escape') {
        goHome();
    }
});