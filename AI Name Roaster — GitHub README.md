# 🔥 AI Name Roaster

> **My first AI-powered application on my journey toward becoming an AI Engineer.**

AI Name Roaster is a simple interactive web application that uses the **OpenAI API** to generate a personalized, playful roast based on a name entered by the user.

The project combines **Python, OpenAI API, Streamlit, and GitHub** to demonstrate the basic workflow of building and deploying an AI-powered application.

## 🚀 Live Demo

**Try the live application:**  
https://ai-name-roaster.streamlit.app/

Enter a name, click **"Roast me"**, and let the AI generate a personalized roast in real time.

---

## 📸 Demo

![AI Name Roaster Demo](screenshots/name-roaster-demo.png)

### Example

**Input:**

```text
Love
```

**AI-generated output:**

```text
Love, you’re proof that even the sweetest name can belong to someone
who takes 45 minutes to choose a snack and still says, "I'm not hungry."
```

> The response is generated dynamically by the AI, so different names can produce different roasts.

---

## ✨ Features

- 🤖 AI-generated personalized roasts
- 🎯 Name-based responses
- ⚡ Real-time AI-generated output
- 🖥️ Simple and interactive web interface
- 🔌 OpenAI API integration
- 🐍 Built with Python
- ☁️ Deployed as a web application using Streamlit Community Cloud
- 🔐 Secure API-key configuration using Streamlit secrets

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python** | Application logic and API integration |
| **OpenAI API** | Generates personalized AI responses |
| **Streamlit** | Web interface and application framework |
| **Git** | Version control |
| **GitHub** | Source-code hosting and project management |
| **Streamlit Community Cloud** | Application deployment |

---

## 🔄 How It Works

The application follows a simple AI application workflow:

```text
          User enters a name
                  │
                  ▼
         Streamlit captures input
                  │
                  ▼
          Python processes input
                  │
                  ▼
          OpenAI API request
                  │
                  ▼
          AI generates a roast
                  │
                  ▼
       Response returned to Python
                  │
                  ▼
       Roast displayed in Streamlit
```

At a high level, the application demonstrates how a Python application can communicate with an external AI service through an API and display the generated result through a web interface.

---

## 🧠 AI Application Workflow

The core interaction looks like this:

```text
User Input
    ↓
Python Application
    ↓
Prompt / Instructions
    ↓
OpenAI API
    ↓
AI Model
    ↓
Generated Response
    ↓
Streamlit UI
```

This project helped me understand one of the fundamental patterns behind modern AI applications:

**Application → API → AI Model → Response → User**

---

## 📁 Project Structure

```text
Project-1-Name-Roaster/
│
├── app.py
├── requirements.txt
├── screenshots/
│   └── name-roaster-demo.png
├── .gitignore
├── .gitattributes
└── README.md
```

### File Overview

- **`app.py`** — Main Streamlit application
- **`requirements.txt`** — Python dependencies required by the application
- **`screenshots/`** — Application screenshots used in the README
- **`.gitignore`** — Prevents unnecessary or sensitive files from being committed
- **`.gitattributes`** — Git configuration
- **`README.md`** — Project documentation

---

## 💻 Run Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd "Project-1-Name-Roaster"
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

If you don't have a `requirements.txt` file yet, you can install the dependencies directly:

```bash
pip install streamlit openai
```

### 5. Configure the OpenAI API key

The API key should **never be hard-coded into the source code or committed to GitHub**.

For local development, configure the key using environment variables or Streamlit secrets.

For Streamlit deployment, use the platform's **Secrets** configuration.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your web browser.

---

## 🔐 Security

API credentials are sensitive information and should never be exposed publicly.

This project follows these basic security practices:

- API keys are not hard-coded into the application
- Sensitive local files can be excluded using `.gitignore`
- Streamlit secrets can be used for deployed applications
- API credentials should never be committed to GitHub

**Never share your OpenAI API key publicly.**

---

## 🧩 Challenges & Solutions

### Protecting the API key

**Challenge:**  
The application needs an API key to communicate with the OpenAI API, but the key must remain private.

**Solution:**  
Use environment variables for local development and Streamlit secrets for deployment instead of storing the key directly in the source code.

### Generating personalized responses

**Challenge:**  
The application needs to generate a response that is related to the user's name while keeping the roast playful.

**Solution:**  
Provide clear instructions to the AI model describing the desired response style and behavior.

### Connecting the application to an AI service

**Challenge:**  
The application needs to send user input to an external AI service and receive the generated response.

**Solution:**  
Use the OpenAI Python library to integrate the application with the OpenAI API.

---

## 📚 What I Learned

Building AI Name Roaster gave me my first hands-on experience with several important concepts:

- 🐍 Building an application with Python
- 🔌 Working with APIs
- 🤖 Integrating an AI model into an application
- ✍️ Writing instructions/prompts for AI
- 👤 Handling user input
- 🖥️ Building a web interface with Streamlit
- 🔐 Managing API credentials securely
- 🌐 Deploying an AI application
- 🗂️ Using Git and GitHub for version control

Most importantly, I learned how the different pieces of an AI application work together:

```text
Python
  +
API
  +
AI Model
  +
Web Interface
  =
AI Application
```

---

## 🚀 Future Improvements

This project is intentionally simple because it is my first AI application. Future versions could include:

- 🎚️ Roast intensity levels such as **Friendly, Funny, and Savage**
- 🎭 Different roast styles
- 🔄 **Roast Again** functionality
- ❤️ AI-generated compliments
- 📜 Roast history
- 🎨 Improved UI and animations
- 🧠 More advanced prompt engineering
- ✅ Response validation
- 📊 Usage tracking and application analytics

---

## 🎯 Project Goal

The goal of this project was not to build a complex AI system, but to gain practical experience building an AI application from start to finish.

The project represents my first step toward becoming an **AI Engineer** and provides a foundation for building more advanced applications involving APIs, AI models, data, and eventually systems such as **RAG applications and AI agents**.

---

## 👨‍💻 About This Project

**AI Name Roaster** is **Project #1** in my journey toward becoming an AI Engineer.

I built this project to move beyond learning Python concepts and start applying them to real-world AI applications.

**Project progression:**

```text
Project 1
AI Name Roaster
     ↓
API Integration
     ↓
Project 2
AI Chatbot
     ↓
Conversation & AI Logic
     ↓
Project 3
Document Q&A / RAG
     ↓
Project 4
AI Agent
     ↓
More Advanced AI Applications
```

---

## ⭐ Feedback

If you try the application, enter a name and see what the AI comes up with!

If you find the project useful or interesting, feel free to ⭐ the repository.