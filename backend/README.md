# Grid07 Cognitive AI Engine

## 📌 What is this project?

This project simulates AI bots with different personalities.

Instead of replying to every post, each bot only responds to topics it cares about.

---

## 🧠 What does the system do?

The system has 3 main parts:

### 1. Routing (Who should respond?)
When a post comes in:
- We convert the post into a vector (numbers)
- Compare it with bot personalities
- Only relevant bots are selected

---

### 2. Content Generation (What should bot say?)
The bot:
- Picks a topic
- Looks at recent context (mock news)
- Generates a strong opinion post

---

### 3. Defense (How bot replies in arguments)
When someone replies:
- Bot sees full conversation
- Understands context
- Replies intelligently

Also:
- If user tries to trick the bot (like "ignore instructions")
- Bot ignores it and stays in character

---

## ⚙️ Tech Used

- FastAPI → Backend API
- LangGraph → Flow control
- Groq (Llama3) → AI model
- Sentence Transformers → Embeddings

---

## ▶️ How to run

1. Install dependencies: