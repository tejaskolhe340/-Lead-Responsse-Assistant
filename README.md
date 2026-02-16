# -Lead-Responsse-Assistant
Lead Response Assistant is a Streamlit-based conversational application designed for property maintenance and facility management use cases. The app acts as a professional first-response assistant, helping capture property-related issues, understand urgency, and guide users on next steps before internal escalation.
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![HuggingFace](https://img.shields.io/badge/Hugging%20Face-Inference-yellow)
![LangChain](https://img.shields.io/badge/LangChain-Messages-green)
![License](https://img.shields.io/badge/License-MIT-lightgrey)
![Status](https://img.shields.io/badge/Status-Active-success)

🏠 Lead Response Assistant

Lead Response Assistant is a Streamlit-based conversational application designed to handle first-level customer interactions for property maintenance and facility management services. The assistant helps capture issue details, identify urgency, and guide users on next steps before internal escalation.

Built using a Hugging Face–hosted large language model, the system follows a strict, safety-aware prompt to ensure professional, consistent, and customer-friendly responses suitable for real-world service workflows.

🎯 Project Goals

Provide a reliable first response for property-related issues

Capture essential information with minimal follow-up

Maintain a professional, empathetic customer experience

Avoid unsafe guidance, DIY instructions, or pricing assumptions

Prepare structured conversations for internal review

✨ Key Features

💬 Chat-based interface using Streamlit

🧠 Lightweight intent detection (urgent, moisture, structural, pricing, general)

📋 Guided information gathering without overwhelming the user

🛡️ Safety-aware responses aligned with service policies

🔁 Persistent conversation memory via Streamlit session state

🔐 Secure API access using environment variables

🧩 Architecture Overview

User submits an issue through the chat interface

Input is classified using rule-based intent detection

Conversation history is converted into a structured prompt

A Hugging Face LLM generates a compliant response

The assistant guides the user toward the next operational step

⚙️ Tech Stack

Python 3.10+

Streamlit

Hugging Face Inference API

LangChain message schema

python-dotenv
