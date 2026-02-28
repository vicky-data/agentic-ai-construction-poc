# 🚀 Deployment Guide — Agentic AI POC (Permanent & Free)

To share this project with your clients with a **permanent link** for free (and kept open source), follow these steps to host your code on **Hugging Face Spaces** — the gold standard for AI POCs.

---

## 🏗️ Step 1: Initialize Git
Your project is already "Cloud Ready". The Backend now serves the Frontend automatically.

1.  Make sure you are in the root directory.
2.  `git add .`
3.  `git commit -m "Ready for permanent hosting"`

---

## 🧠 Step 2: Deploy to Hugging Face Spaces (FREE & PERMANENT)

**Hugging Face** will host your entire app for free 24/7.

1.  Create a free account on [Hugging Face](https://huggingface.co/join).
2.  Go to **New Space** → [huggingface.co/new-space](https://huggingface.co/new-space).
3.  **Space Name**: `agentic-ai-construction-poc`
4.  **SDK**: Select **Docker**.
5.  **Template**: Select **Blank**.
6.  **Visibility**: Public (to keep it open source).
7.  Click **Create Space**.

---

## 🚆 Step 3: Push your Code
Hugging Face will give you the commands to push. It's usually:

1.  `git remote add space https://huggingface.co/spaces/YOUR_USERNAME/agentic-ai-construction-poc`
2.  `git push --force space main`

---

## 🎨 Step 4: That's it!
Hugging Face will automatically:
- Build your Frontend.
- Install your Python Backend.
- Provide a Link like: `https://YOUR_USERNAME-agentic-ai-construction-poc.hf.space`

This link is **Permanent**, **Free**, and looks very professional for clients.
