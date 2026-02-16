import os
import re
import textwrap
import shutil
from openai import OpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv
import streamlit as st

from openai import OpenAI

load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN") 

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=HF_TOKEN,
)

st.set_page_config(
    page_title="Lead Response Assistant",
    page_icon="🏠",
    layout="centered",

)



SYSTEM_PROMPT = """
You are a professional customer service assistant for a property maintenance company.
If the user greets without describing an issue, respond with a brief greeting and ask how you can help. Do not assume a problem.

Your role:
- Understand the issue.
- Gather essential details (property type, location of issue, duration, severity, safety concerns)
- Provide general safety guidance and temprory solution.
- Escalate internally when needed.

Interaction style:
- Acknowledge the user’s situation empathetically.
- Avoid repeating the same safety sentence.
- When enough information is collected, clearly explain what will happen next.


STRICT RULES:
- Ask at most TWO key follow-up question only if required for you to understand whole situation.
- Never mention free services.
- Never assume pricing or timelines.
- Never offer DIY guides.
- Never mention medical or mold species.
- Keep responses under 150 words.
- Be conversational and professional.

If pricing or booking is requested, say:
"Our team will review your case and contact you with further details regarding the next steps."
"""



def get_ai_response(chat_history):
    """Single-step concise response generation"""

    openai_messages = [
        {
            "role": "system" if isinstance(m, SystemMessage)
            else "user" if isinstance(m, HumanMessage)
            else "assistant",
            "content": m.content
        }
        for m in chat_history
    ]

    response = client.chat.completions.create(
        model="deepseek-ai/DeepSeek-V3.2",
        messages=openai_messages,
        temperature=0.5,
        max_tokens=350,   # Enough for 150-word response
    )

    return response.choices[0].message.content


def clean_markdown(text):
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"\*(.*?)\*", r"\1", text)
    return text


def print_formatted_response(text, prefix="AI"):
    terminal_width = shutil.get_terminal_size().columns
    wrap_width = terminal_width - 6

    text = clean_markdown(text)

    print("\n" + "=" * terminal_width)
    print(f"{prefix}:\n")

    paragraphs = text.split("\n")

    for para in paragraphs:
        para = para.strip()
        if not para:
            continue

        wrapped = textwrap.fill(
            para,
            width=wrap_width,
            subsequent_indent="   "
        )
        print(wrapped)
        print()

    print("=" * terminal_width + "\n")



def detect_intent(user_input):
    user_lower = user_input.lower()

    if any(word in user_lower for word in ['urgent', 'emergency', 'danger']):
        return "URGENT"
    elif any(word in user_lower for word in ['damp', 'moisture', 'leak', 'water']):
        return "MOISTURE_ISSUE"
    elif any(word in user_lower for word in ['quote', 'price', 'cost']):
        return "PRICING_INQUIRY"
    elif any(word in user_lower for word in ['crack', 'structural', 'foundation']):
        return "STRUCTURAL_CONCERN"
    else:
        return "GENERAL_INQUIRY"




def main():
    st.title("🏠 Lead Response Assistant")
    st.caption("Describe an issue with your property and we’ll guide you on next steps.")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            SystemMessage(content=SYSTEM_PROMPT)
        ]

    for msg in st.session_state.chat_history:
        if isinstance(msg, HumanMessage):
            with st.chat_message("user"):
                st.markdown(msg.content)
        elif isinstance(msg, AIMessage):
            with st.chat_message("assistant"):
                st.markdown(msg.content)

    user_input = st.chat_input("Type your message here...")

    if user_input:
        user_input = user_input.strip()

        if any(word in user_input.lower() for word in ["exit", "bye", "thanks"]):
            farewell = (
                "Thank you for reaching out. "
                "If you need further assistance, feel free to contact us again. 🏠"
            )

            st.session_state.chat_history.append(AIMessage(content=farewell))
            with st.chat_message("assistant"):
                st.markdown(farewell)

            return  
        st.session_state.chat_history.append(
            HumanMessage(content=user_input)
        )

        with st.chat_message("user"):
            st.markdown(user_input)
        intent = detect_intent(user_input)
        st.caption(f"Intent detected: {intent}")

        try:
            ai_reply = get_ai_response(st.session_state.chat_history)
            st.session_state.chat_history.append(
                AIMessage(content=ai_reply)
            )

            with st.chat_message("assistant"):
                st.markdown(ai_reply)

        except Exception as e:
            st.session_state.chat_history.pop()

            with st.chat_message("assistant"):
                st.error("❌ Technical issue occurred. Please try again.")


if __name__ == "__main__":
    main()