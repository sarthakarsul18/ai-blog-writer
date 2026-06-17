# 🤖 AI Blog Writer using CrewAI & Groq

An AI-powered multi-agent blog writing system built using **CrewAI**, **Groq LLMs**, and **Python**. This project automates the complete blog creation process by assigning different responsibilities to specialized AI agents such as Researcher, Writer, and Editor.

---

## 🚀 Features

* Multi-Agent AI Workflow using CrewAI
* Automated Topic Research
* Blog Content Generation
* Grammar & Readability Enhancement
* Markdown File Export
* Powered by Groq LLMs
* Modular and Easy-to-Extend Architecture

---

## 🛠️ Tech Stack

* Python
* CrewAI
* Groq API
* LiteLLM
* Python Dotenv

---

## 📂 Project Structure

```text
ai-blog-writer/
│
├── agents.py          # AI agents configuration
├── task.py            # Task definitions
├── main.py            # Main application entry point
├── blog.md            # Generated blog output
├── .env               # API keys and environment variables
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/ai-blog-writer.git
cd ai-blog-writer
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com

---

## ▶️ Usage

Run the application:

```bash
python main.py
```

Enter a topic:

```text
Enter Blog Topic: What is Machine Learning?
```

The system will:

1. Research the topic
2. Generate a detailed article
3. Review and improve the content
4. Save the final output as `blog.md`

---

## 🤖 AI Agents

### Research Specialist

Responsible for:

* Topic research
* Information gathering
* Concept identification
* Trend analysis

### Content Writer

Responsible for:

* Blog writing
* Content structuring
* Examples and explanations
* Reader-friendly formatting

### Senior Editor

Responsible for:

* Grammar correction
* Readability improvement
* Content polishing
* Publication-ready output

---

## 📋 Workflow

```text
User Topic
     │
     ▼
Research Agent
     │
     ▼
Writer Agent
     │
     ▼
Editor Agent
     │
     ▼
Final Blog (blog.md)
```

---

## 📸 Sample Output

```text
Enter Blog Topic: What is Data Science?

✔ Research Completed
✔ Blog Generated
✔ Article Edited

Blog saved as blog.md
```

---

## 🎯 Future Improvements

* Web Search Integration
* SEO Optimization
* Blog Publishing Support
* Image Generation
* Multiple Blog Formats
* Streamlit Web Interface
* PDF Export Support

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to GitHub
5. Create a Pull Request

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Sarthak Arsul**

