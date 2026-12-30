 <div align="center">

# August – Personal AI Assistant

**A personal AI assistant that runs entirely on your computer.**

Powered by Python, Streamlit and Ollama.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Local%20AI-000000?logo=ollama&logoColor=white)
![License](https://img.shields.io/badge/AI-Local%20%26%20Private-success)

[Features](#-features) • [Screenshots](#-screenshots) • [Installation](#-getting-started) • [How it works](#-how-it-works)

</div>

---

## 📖 About

**August** is a personal AI chat assistant built with Python, Streamlit and Ollama.

Unlike cloud-based AI assistants, August runs its language models locally on your computer. This means you don't need an API key, subscription or paid AI service.

August is designed to provide a simple, clean and responsive chat experience while keeping AI processing on your own machine.

## 🎬 Demo

https://github.com/user-attachments/assets/150f628c-7083-4c72-b6c4-9f56e8e5dee1

## 📸 Screenshots

### Home screen and conversation

<img width="1362" height="674" alt="Image_1" src="https://github.com/user-attachments/assets/a25acd02-209e-4dc5-90ec-4d142d0ee9bf" />

August's clean, dark-themed chat interface.

### Chat with August

<img width="1359" height="671" alt="Image_2" src="https://github.com/user-attachments/assets/6a698e72-d299-4e47-bf02-7181958fa5f9" />

Ask questions and receive AI-generated responses.

### Model selection

<img width="1364" height="677" alt="Image_4" src="https://github.com/user-attachments/assets/17039668-cde3-47d8-a468-334a7781adda" />

Choose between two locally installed models directly from the sidebar:

- `llama3.2:1b`
- `llama3.2:3b`

### Sidebar and chat management

<img width="1361" height="672" alt="Image_3" src="https://github.com/user-attachments/assets/c1e3fd06-5dba-4cdd-bfb9-b0a98596bf0f" />

Start new conversations, manage saved chats and unload the active model.

## 🌟 Features

| Feature | Description |
|---|---|
| 🔒 Local AI | Runs models locally through Ollama |
| 💬 Interactive chat | Chat with August through a clean interface |
| ⚡ Live replies | Responses appear as they are generated |
| 📥 Question queue | Submit additional questions while August is responding |
| 💾 Saved chats | Reopen and delete previous conversations |
| 🔄 Model selection | Switch between installed Ollama models |
| 🧠 Multiple models | Supports lightweight and larger language models |
| 🧮 Maths assistance | Step-by-step answers to mathematical questions |
| 💡 Suggestions | Ready-made prompts to get started |
| 🧹 Memory management | Unload the model to free system resources |

## 🤖 Available AI Models

August currently supports two installed models:

| Model | Parameters | Best for |
|---|---:|---|
| `llama3.2:1b` | 1 billion | Faster responses and simple questions |
| `llama3.2:3b` | 3 billion | More detailed answers and complex questions |

You can switch between models directly from the sidebar without changing the application code.

**Which model should you use?**

- Choose **1B** when speed and lower resource usage are important.
- Choose **3B** when you want potentially better responses and have enough available RAM.

## 🚀 Getting started

### Requirements

- Python 3.x
- [Ollama](https://ollama.com/)
- At least one downloaded Ollama model
- Sufficient RAM to run your selected model

### 1. Install Ollama

Download and install Ollama:

[https://ollama.com/](https://ollama.com/)

### 2. Download the AI models

```bash
# Lightweight model
ollama pull llama3.2:1b

# Larger model
ollama pull llama3.2:3b
```

You can install either model or both.

### 3. Clone the repository

```bash
git clone https://github.com/Hassan1226/august-ai-assistant.git

cd august-ai-assistant
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run August

```bash
streamlit run app.py
```

Open your browser and visit:

```text
http://localhost:8501
```

August is now ready to use!

## 💬 How to use

1. Open August in your browser.
2. Select your preferred AI model from the sidebar.
3. Start a new conversation or use one of the suggested prompts.
4. Type your question in the chat input.
5. Receive responses from your locally running model.
6. Switch models whenever you want.
7. Reopen or delete saved conversations from the sidebar.
8. Click **Unload model** to free system memory when finished.

## 🧠 How it works

August uses a simple architecture connecting the Streamlit interface to Python application logic and Ollama.

```mermaid
flowchart LR
    You --> App["app.py<br/>User interface and queue"]
    App --> Logic["main.py<br/>Prompts and conversation logic"]
    Logic --> Ollama["Ollama<br/>Local AI models"]
    Ollama --> App
    App --> File[("chats.json<br/>Saved conversations")]
```

### Application workflow

- The user sends a question through the Streamlit interface.
- Questions are placed in a queue and processed one at a time.
- A background thread collects the model response.
- Ollama generates responses locally.
- August displays the generated response in the chat interface.
- Conversations are stored in `chats.json`.
- Only the most recent question and answer are sent as conversation memory.

## 📁 Project structure

```text
august-ai-assistant/
│
├── app.py
├── main.py
├── requirements.txt
├── chats.json
└── README.md
```

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface, sidebar, chat and question queue |
| `main.py` | AI logic, prompts, model management and saved chats |
| `requirements.txt` | Required Python packages |
| `chats.json` | Saved conversations, created automatically |
| `README.md` | Project documentation |

## ⚙️ Customisation

You can customise August by modifying settings in `main.py`.

| Setting | Default | Description |
|---|---|---|
| `SYSTEM_MESSAGE` | August's instructions | Controls personality, tone and behaviour |
| `messages[-2:]` | Last 2 messages | Controls conversation memory |
| `temperature` | `0.2` | Controls response creativity |
| `num_ctx` | `2048` | Sets context window size |
| `num_predict` | `500` | Maximum generated response tokens |
| `keep_alive` | `30m` | How long the model stays loaded |

You can also customise the suggested prompts by changing `SUGGESTIONS` in `app.py`.

## 🛠 Troubleshooting

| Problem | Possible solution |
|---|---|
| No models found | Start Ollama and download at least one model |
| Ollama connection error | Make sure Ollama is running |
| Slow responses | Try `llama3.2:1b` |
| Not enough memory | Switch to a smaller model or unload the current model |
| Streamlit width or fragment error | Update Streamlit using `pip install -U streamlit` |

## ⚠️ Limitations

- No built-in internet access or live web search.
- AI-generated answers can sometimes be incorrect.
- Performance depends on your computer's hardware.
- Larger models require more system resources.
- Refreshing the page during a response can interrupt the reply and lose waiting questions.
- Conversation memory is intentionally limited to recent messages.

## 🔮 Future improvements

Some ideas for future versions of August:

- 🎙️ Voice input and voice responses
- 🌐 Optional web search integration
- 📄 PDF and document uploads
- 🧠 Improved long-term conversation memory
- 🎨 More customisation options
- 🤖 Automatic model selection based on question complexity

---

<div align="center">

[GitHub Repository](https://github.com/Hassan1226/august-ai-assistant)

⭐ If you like this project, consider giving it a star!

**August – Your AI. Your Computer. Your Control.**

</div>
