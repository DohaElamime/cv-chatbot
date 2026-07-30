# 🤖 Intelligent CV Builder

An interactive web application that helps users create a professional CV through a conversational chatbot. Instead of filling out a traditional form, users answer guided questions while the application generates a real-time CV preview and exports it as a PDF.

![Demo](demo.png)

---

# 📖 Overview

**Intelligent CV Builder** is a full-stack web application designed to simplify the resume creation process.

The chatbot guides users step by step, collects their professional information, updates a live CV preview, and generates a downloadable PDF resume.

This project demonstrates the integration of a modern frontend with a Python Flask backend using REST APIs.

---

# ✨ Features

- 💬 Interactive conversational chatbot
- 📄 Real-time CV preview
- 📈 Progress tracking
- 📥 PDF resume generation
- 💾 Automatic data storage in JSON
- 🔄 Restart and regenerate CV
- 🌐 REST API built with Flask
- 🎨 Responsive user interface

---

# 🛠️ Technologies Used

## Backend

- Python
- Flask
- Flask-CORS
- FPDF
- JSON

## Frontend

- HTML5
- CSS3
- JavaScript

---

# 📂 Project Structure

```text
intelligent-cv-builder/
│
├── backend/
│   ├── server.py
│   ├── cv_data.json
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── script.js
│
├── demo.png
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

## Clone the repository

```bash
git clone https://github.com/DohaElamime/intelligent-cv-builder.git
```

```bash
cd intelligent-cv-builder
```

---

## Backend Setup

Go to the backend folder

```bash
cd backend
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Start the Flask server

```bash
python server.py
```

The backend will be available at

```text
http://localhost:5000
```

---

## Frontend

Open a second terminal

```bash
cd frontend
```

Start a local server

```bash
python -m http.server 8000
```

Open your browser

```text
http://localhost:8000
```

---

# 🚀 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/api/chat` | Chat with the assistant |
| GET | `/api/health` | Check server status |
| GET | `/api/download-cv/<user_id>` | Download generated CV |
| POST | `/api/restart/<user_id>` | Restart CV creation |

---

# 💡 How It Works

1. The chatbot welcomes the user.
2. It asks questions one by one.
3. Each answer is sent to the Flask backend.
4. User data is stored in a JSON file.
5. The frontend updates the CV preview instantly.
6. Once completed, the application generates a professional PDF resume.

---

# 📸 Screenshot

![Application](demo.png)

---

# 🔮 Future Improvements

- 🤖 AI-generated professional summaries
- 📄 Multiple CV templates
- 🌙 Dark mode
- 📥 Export to DOCX
- 📷 Profile picture upload
- 🌍 Multi-language support
- 🔐 User authentication
- ☁️ Database integration
- 📱 Mobile optimization

---

# 🎯 Learning Objectives

This project demonstrates practical knowledge of:

- Full Stack Web Development
- REST API Design
- Python Flask
- Frontend Development
- DOM Manipulation
- JSON Data Management
- PDF Generation
- Client–Server Communication

---

# 👨‍💻 Author

**Doha Elamime**

Computer Science Engineering Student

GitHub:
https://github.com/DohaElamime

---

# 📄 License

This project is licensed for educational purposes.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.