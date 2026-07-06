with **Streamlit** that communicates dynamically over local/network HTTP channels with a robust **Flask** Core NLP Backend API Engine powered by the **Google GenAI SDK** (`gemini-2.5-flash`).

---

## 🚀 Live Demonstration
![Chatbot Demo](YOUR_GIF_OR_IMAGE_LINK_HERE)
> *Tip: Record a quick 10-second screen recording or GIF of your chatbot answering a dynamic question and link it here to showcase its live capabilities to recruiters!*

---

## 🏛️ System Architecture

Unlike standard monolithic web applications, this project is engineered using a **Decoupled (Client-Server) Architecture** to mirror production-grade software workflows:

```text
    ┌────────────────────────┐                ┌────────────────────────┐
    │   Streamlit Frontend   │   ───POST───>  |    Flask Backend       │
    │  (Client App - Port    │                |   (API Engine - Port   │
    │         8501)          │  <──JSON───    |     5000)              │
    └────────────────────────┘                └────────────────────────┘
                │                                       │
     Renders Chat UI Components             Invokes Gemini LLM Models via
     & Maps User Session History            Secure Environment Variables  
