# 🚀 Python File Handling Project

✨ A simple and powerful **console-based File Handling System** built using Python.  
This project performs basic CRUD operations on files with the help of the `pathlib` and `os` modules.

---

# 🎯 Features

✅ Create Files  
✅ Read File Content  
✅ Update Existing Files  
✅ Rename Files  
✅ Append New Content  
✅ Delete Files  
✅ Recursively Scan Files & Folders  

---

# 🛠️ Technologies Used

🐍 Python  
📂 pathlib Module  
⚙️ os Module  

---

# 📁 Project Structure

```bash
📦 FileHandlingProject
 ┣ 📜 main.py
 ┗ 📜 README.md
```

---

# ⚡ Functionalities

## 📌 Create File

Creates a new file and writes user data into it.

```python
with open(p, "w") as fs:
    fs.write(data)
```

---

## 📖 Read File

Reads and displays the content of a selected file.

```python
with open(p, "r") as fs:
    data = fs.read()
```

---

## ✏️ Update File

Supports:

- 🔁 Rename File
- 📝 Overwrite Existing Data
- ➕ Append New Content

---

## 🗑️ Delete File

Deletes files safely using:

```python
os.remove(name)
```

---

# 🔍 Recursive File Searching

This project uses:

```python
Path().rglob("*")
```

to recursively display all files and folders.

---

# ▶️ How To Run

## Step 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/your-repository-name.git
```

---

## Step 2️⃣ Open Terminal

Move inside project folder:

```bash
cd your-repository-name
```

---

## Step 3️⃣ Run Program

```bash
python main.py
```

---

# 🖥️ Console Menu

```text
Press 1️⃣  for Creating a File
Press 2️⃣  for Reading a File
Press 3️⃣  for Updating a File
Press 4️⃣  for Deleting a File
```

---

# 📚 Concepts Covered

✨ File Handling  
✨ Exception Handling  
✨ Functions  
✨ pathlib Module  
✨ os Module  
✨ CRUD Operations  
✨ Recursive Searching  

---

# 🚧 Future Improvements

🔹 GUI Version using Tkinter  
🔹 File Encryption  
🔹 Search Functionality  
🔹 Better Error Handling  
🔹 Database Support  

---

# 🌟 Project Goal

This project is created for learning and practicing:

💡 Python File Handling  
💡 Real-world CRUD Operations  
💡 Path Management  
💡 Beginner Friendly Project Development  

---

# 👨‍💻 Author

## Ravi Ranjan

⭐ If you like this project, don't forget to star the repository!
