# 📚 Flashcards AI

Generate smart flashcards from PDF/DOCX files using AI.

Upload a document and instantly get study-ready flashcards — perfect for exams, summaries and fast learning.

---

## 🚀 Features

- 📄 Upload PDF/DOCX files
- 🤖 AI-generated flashcards
- 🌍 Automatic language detection (Romanian, English, etc.)
- 🎴 Interactive flashcards with flip animation
- 🌙 Dark / Light mode toggle

---

## 🧠 How it works

1. User uploads a PDF/DOCX
2. Backend extracts text using `pdfplumber` or `docx`
3. AI generates flashcards using Google Gemini
4. Frontend displays them in an interactive UI

---

## 🛠 Tech Stack

### Frontend

- HTML
- CSS
- JavaScript (vanilla)

### Backend

- Python (Flask)
- pdfplumber
- docx
- Google Generative AI (Gemini)
- langdetect

---

## ⚙️ Setup & Local Development

### Prerequisites

- Python 3.x
- An API Key for Google Gemini (set in a `.env` file)

### 1. Clone the repository

```bash
git clone https://github.com/andrada0410/FlashcardsApp.git
cd FlashcardsApp
```

### 2. Set Up Environment Variables

Create a `.env` file inside the `backend/` directory and add your API Key:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-2.5-flash
GEMINI_FALLBACK_MODEL=gemini-2.5-flash-lite
```

If the primary model is unavailable, the backend tries the fallback model. Both
models use Gemini, so the fallback may not help during a provider-wide outage.

### 3. Install Dependencies & Start Backend

Navigate to the backend/ directory, set up a virtual environment, install dependencies, and run the server:

```bash
cd backend
```

Create virtual environment

```bash
python -m venv .venv
```

 Activate virtual environment

On Windows:

```bash
.venv\Scripts\activate
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

 Install required packages

```bash
pip install -r requirements.txt
```

 Run the app

```bash
python app.py
```

### 4. Access the Application

Open your browser and navigate to: http://127.0.0.1:5000

---

## 📸 Demo & Screenshots

### Home / Upload Page

Here you can upload your PDF and start the generation process:

![Upload Page](./frontend/app/img1.png)
![Upload Page](./frontend/app/img2.png)
![Upload Page](./frontend/app/img3.png)
![Upload Page](./frontend/app/img4.png)
![Upload Page](./frontend/app/img5.png)
![Upload Page](./frontend/app/img6.png)
![Upload Page](./frontend/app/img7.png)
