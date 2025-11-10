const API_URL = "http://localhost:8080/api/students";
const tabs = document.querySelectorAll(".tab");
const studentList = document.getElementById("studentList");
const form = document.getElementById("studentForm");
const themeToggle = document.getElementById("themeToggle");

async function fetchStudents(category = "sports") {
  const res = await fetch(`${API_URL}?category=${category}`);
  const data = await res.json();
  displayStudents(data);
}

function displayStudents(students) {
  studentList.innerHTML = "";
  students.forEach(stu => {
    const div = document.createElement("div");
    div.className = "student-card";
    div.innerHTML = `
      <h3>${stu.name}</h3>
      <p>Category: <strong>${stu.category}</strong></p>
      <p>Achievement: ${stu.achievement || "N/A"}</p>
    `;
    studentList.appendChild(div);
  });
}

form.addEventListener("submit", async e => {
  e.preventDefault();
  const name = document.getElementById("name").value;
  const category = document.getElementById("category").value;
  const achievement = document.getElementById("achievement").value;

  await fetch(API_URL, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({name, category, achievement})
  });

  form.reset();
  fetchStudents(category);
});

tabs.forEach(tab => {
  tab.addEventListener("click", () => {
    tabs.forEach(t => t.classList.remove("active"));
    tab.classList.add("active");
    fetchStudents(tab.dataset.category);
  });
});

themeToggle.addEventListener("click", () => {
  document.body.classList.toggle("dark");
});

fetchStudents();
