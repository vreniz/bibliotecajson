# 📚 Library Management System (JSON Version)

## 📌 Description
A command-line application to manage library books and loans using JSON storage.

---

## 🚀 Features

- Add new books (unique ID)
- List all books
- Search by ID, title, or author
- Borrow books (status → borrowed)
- Return books (status → available)
- Delete books (only if available)
- List available books (extra feature)

---

## 🧱 Data Model

Each book includes:

- id
- title
- author
- genre
- status

---

## 💾 Storage

Data is stored in:

data/ data.json


---

## ▶️ Run

```bash
python main.py
```
---
## 📋 Menu

1. Add Book  
2. List Books  
3. Search Book  
4. Borrow Book  
5. Return Book  
6. Delete Book  
7. Show Available Books  
8. Exit  

---

## 🧠 Input Validation

- Ensures correct data types  
- Prevents invalid input  
- Uses reusable validation functions  

---

## 📈 Improvements

- Add due dates  
- Prevent duplicates (title + author)  
- GUI interface  
- Database integration  

---

## 👩‍💻 Author

Developed for practicing CRUD operations and file handling in Python