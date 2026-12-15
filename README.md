# Gemini-AI-Chatbot
A modern, web-based conversational AI Chatbot built using Python and Streamlit, integrated with the Google Gemini 3.5 Flash-Lite API.
# 🤖 Gemini-powered AI Chatbot

A modern, responsive web-based conversational AI Chatbot built using **Python** and **Streamlit**, integrated with Google's latest **Gemini 3.5 Flash-Lite API**. 

This repository contains both the foundational terminal-based version and the fully realized web-driven architecture layout.

---

## ✨ Features
* 🧠 **Session Memory Retention:** Remembers older conversational inputs within the active session.
* 🎨 **Premium Dark Interface:** Styled with customized CSS for an optimized user experience.
* ⚡ **snappy Inference Backends:** Leverages the updated `gemini-3.5-flash-lite` inference layers.
* 🗺️ **Multi-language Support:** Comprehends and responds flawlessly in English and Gujarati.

---

## 📂 Repository Structure
* `bot.py` -> Foundational terminal-driven interface execution layer.
* `web_app.py` -> Production-ready Streamlit frontend UI component with unified conversational memory wrappers.

---

## 🛠️ Step-by-Step Installation

### 1. Clone the repository or download the files
```bash
git clone https://github.com
cd Gemini-AI-Chatbot
```

### 2. Install dependencies
Ensure you have Python installed on your machine, then run:
```bash
pip install google-genai streamlit
```

### 3. Setup your API Key
1. Generate a free API token from [Google AI Studio](https://google.com).
2. Open `web_app.py` and swap `"YOUR_ACTUAL_API_KEY_HERE"` with your real active token.

### 4. Run the Web Application
```bash
streamlit run web_app.py
```

---

## 💡 Tech Stack Covered
* **Language:** Python 3
* **Frontend Design:** Streamlit Component Libraries & Inline CSS Injection
* **Inference Pipeline:** Google Developer SDK & Gemini Inference Models
