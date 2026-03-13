# 🎓 Ruse Uni Manager (Pro)

A Python tool designed for students at the **University of "Angel Kanchev" in Ruse, Bulgaria**. This application helps manage and scrape emails and professor names for various university subjects.

## 🌟 Features
- **Subject Management:** Track professors, emails, and exam statuses for each semester.
- **Easy Communication:** Quickly compose and send emails to professors via `mailto` links.
- **Google Integration:** Search for professor information directly on the university's domain via Google.
- **Status Tracking:** Keep track of which exams are passed and which emails have already been sent.

## 🚀 How to Run
1.  **Clone the repository:**
    ```bash
    git clone https://github.com/YOUR_USERNAME/ruse-uni-manager.git
    cd ruse-uni-manager
    ```
2.  **Install requirements:**
    Ensure you have Python installed. The application uses standard libraries (`tkinter`, `json`, `webbrowser`, `urllib.parse`, `os`).
3.  **Launch the tool:**
    ```bash
    python main.py
    ```

## 🛠️ Data Storage
The application saves its data in `subjects_data.json` for persistence between sessions.
