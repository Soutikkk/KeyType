# ⌨️ KeyType - Premium Typing Speed Test


> KeyType is a modern, responsive typing speed test web application built with Python (Flask) and vanilla Javascript/CSS. It features a sleek glassmorphism design, dark mode, an automatic timer, and real-time typing analytics saved to a local SQLite database.

## ✨ Features

- **⏱️ Multiple Timer Modes:** Choose between 15s, 30s, 60s, or Infinite typing sessions.
- **🌙 Dark Mode:** Premium dark mode toggle that saves your preference.
- **📊 Real-time Stats:** Calculates strict WPM (Words Per Minute), Error Count, and Accuracy.
- **📈 Typing History Graph:** Visualizes your past typing speeds dynamically using Chart.js.
- **🏆 Leaderboard:** Tracks your top 5 best typing speeds natively using SQLite.
- **🔄 Dynamic Texts:** Fetches random quotes and development-related text snippets without reloading the page.

## 📸 Screenshots
<img width="1094" height="870" alt="keytype" src="https://github.com/user-attachments/assets/3a15ac13-f584-4717-87e1-f35bb15252d5" />



## 🛠️ Tech Stack

- **Backend:** Python 🐍, Flask 🌶️, SQLite3 🗄️
- **Frontend:** HTML5 🌐, Vanilla CSS3 (Glassmorphism UI) 🎨, Vanilla JavaScript ⚡
- **Libraries:** Chart.js 📉 (for the history graph), FontAwesome 🎭 (for icons)

## 📂 Project Structure

```text
typing_speed_app/
│
├── app.py               # 🚀 Main Flask application and API routes
├── agents.py            # 🧠 Decision layer bridging logic and Flask
├── database.py          # 💾 SQLite database initialization and queries
├── utils.py             # ⚙️ Core logic for calculating WPM and errors
│
├── static/
│   └── style.css        # 💅 Premium styling, animations, and dark mode variables
│
└── templates/
    └── index.html       # 🖥️ Frontend UI and client-side JavaScript
```

## 🚀 How to Run Locally

### Prerequisites
Make sure you have Python 3.7+ installed. 🐍

### 1️⃣ Clone the repository
```bash
git clone https://github.com/yourusername/KeyType.git
cd KeyType/typing_speed_app
```

### 2️⃣ Install dependencies
Install Flask using pip:
```bash
pip install flask
```
*(Note: No external database servers are required, as it uses Python's built-in `sqlite3`)*

### 3️⃣ Run the application
```bash
python app.py
```

### 4️⃣ Play! 🎮
Open your web browser and navigate to:
```text
http://127.0.0.1:5000
```

## 🤝 Contributing
Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

