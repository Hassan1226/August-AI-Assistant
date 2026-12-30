# app.py: the Streamlit screen of August
# Run with:  streamlit run app.py

import threading
import streamlit as st
import main  # our logic from main.py

# Ideas shown under the input on a new chat
SUGGESTIONS = [
    (":material/school:", "Explain a concept with an example"),
    (":material/calculate:", "Help me solve a maths problem"),
    (":material/code:", "Write some Python code"),
]

# Simple icons used beside each message
AVATARS = {"user": ":material/person:", "assistant": ":material/auto_awesome:"}

# ---------- Page setup ----------
st.set_page_config(page_title="August", layout="centered", initial_sidebar_state="expanded")

# Only sizes and layout here. Colours come from your Streamlit theme.
st.markdown("""
<style>
/* Sidebar: thin icon strip that opens on mouse hover */
[data-testid="stSidebar"] {
    width: 64px !important; min-width: 64px !important; max-width: 64px !important;
    overflow: hidden; transition: all 0.2s;
}
[data-testid="stSidebar"]:hover {
    width: 280px !important; min-width: 280px !important; max-width: 280px !important;
}
[data-testid="stSidebarContent"] {overflow-x: hidden;}
[data-testid="stSidebarContent"] {padding: 0 !important;}
[data-testid="stSidebarHeader"] {display: none;}
[data-testid="stSidebarUserContent"] {
    width: 280px; box-sizing: border-box; padding: 16px 12px !important;
}
[data-testid="stSidebar"], [data-testid="stSidebar"] * {scrollbar-width: none;}
[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {gap: 0.4rem;}
[data-testid="stSidebar"] button p {
    max-width: 190px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.st-key-model {max-width: 232px;}
[data-testid="stSidebarCollapseButton"] {display: none;}
[data-testid="stSidebar"] button {justify-content: flex-start;}
[data-testid="stSidebar"] button > div {justify-content: flex-start;}

/* Hide text-only items while the sidebar is closed */
[data-testid="stSidebar"]:not(:hover) [data-testid="stHeading"],
[data-testid="stSidebar"]:not(:hover) .st-key-model,
[data-testid="stSidebar"]:not(:hover) .st-key-history,
[data-testid="stSidebar"]:not(:hover) button p {opacity: 0; pointer-events: none;}

/* Middle column and rounded input box */
[data-testid="stMainBlockContainer"] {max-width: 690px;}
[data-testid="stChatInput"] > div {border-radius: 28px;}
[data-testid="stChatInputSubmitButton"]:not(:disabled) {background: #5A5A5A !important;}
[data-testid="stChatInputSubmitButton"]:not(:disabled),
[data-testid="stChatInputSubmitButton"]:not(:disabled) * {color: #FFFFFF !important;}
[data-testid="stChatInputSubmitButton"]:not(:disabled) svg {fill: #FFFFFF !important;}
.greeting {text-align: center; font-size: 2.2rem; margin: 18vh 0 24px;}
</style>
""", unsafe_allow_html=True)

# Runs only the first time the page opens
if "chats" not in st.session_state:
    st.session_state.chats = main.load_chats()
    st.session_state.current = None  # None means a new chat
    st.session_state.queue = []      # questions waiting for an answer
    st.session_state.job = None      # question being answered now


def add_question(text):
    """Put a question in the queue."""
    if st.session_state.current is None:
        st.session_state.chats.append({"title": text[:30], "messages": []})
        st.session_state.current = len(st.session_state.chats) - 1
    chat = st.session_state.chats[st.session_state.current]
    st.session_state.queue.append(
        {"question": text, "chat": chat, "model": st.session_state.model}
    )


def send_typed():
    """Queue what was typed in the input box."""
    add_question(st.session_state.box)


def write_reply(job):
    """Runs in the background. No screen code here."""
    try:
        for piece in main.ask_august(job["model"], job["question"], job["chat"]["messages"]):
            job["answer"] += piece
    except Exception as error:
        job["error"] = str(error)
    job["done"] = True


# ---------- Sidebar ----------
with st.sidebar:
    st.subheader("August")

    if st.button("New chat", icon=":material/edit_square:", type="tertiary", width="stretch"):
        st.session_state.current = None

    # Remove models from memory to free RAM (not while August is replying)
    busy = st.session_state.job is not None or bool(st.session_state.queue)
    if st.button("Unload model", icon=":material/memory:", type="tertiary", width="stretch",
                 disabled=busy):
        try:
            main.unload_models()
            st.toast("Memory freed")
        except Exception as error:
            st.error(f"Could not unload: {error}")

    models = main.get_models()
    if not models:
        st.error("No models found. Is Ollama running?")
        st.stop()
    st.selectbox("Model", models, key="model")

    # List old chats, newest first
    with st.container(key="history"):
        st.caption("Chats")
        for number in reversed(range(len(st.session_state.chats))):
            title = st.session_state.chats[number]["title"]
            if len(title) > 24:
                title = title[:24].rstrip() + "…"
            if st.button(title, key=f"chat{number}", type="tertiary", width="stretch"):
                st.session_state.current = number

        if st.session_state.current is not None:
            if st.button("Delete this chat", icon=":material/delete:", type="tertiary", width="stretch"):
                removed = st.session_state.chats.pop(st.session_state.current)
                st.session_state.queue = [
                    q for q in st.session_state.queue if q["chat"] is not removed
                ]
                st.session_state.current = None
                main.save_chats(st.session_state.chats)
                st.rerun()

# ---------- Start the next question if August is free ----------
if st.session_state.job is None and st.session_state.queue:
    job = st.session_state.queue.pop(0)
    job.update(answer="", error=None, done=False)
    st.session_state.job = job
    threading.Thread(target=write_reply, args=(job,), daemon=True).start()

# ---------- Show the current chat ----------
current = st.session_state.current
chat = None if current is None else st.session_state.chats[current]


@st.fragment(run_every=0.3)  # refresh only this part while August writes
def show_reply():
    job = st.session_state.job
    if job is None:
        return

    if job["chat"] is chat:
        st.chat_message("user", avatar=AVATARS["user"]).write(job["question"])
        st.chat_message("assistant", avatar=AVATARS["assistant"]).write(
            job["answer"] or "Thinking..."
        )

    if job["done"]:
        if job["error"]:
            st.session_state.error = f"August could not reply: {job['error']}"
        else:
            job["chat"]["messages"].extend([
                {"role": "user", "content": job["question"]},
                {"role": "assistant", "content": job["answer"]},
            ])
            main.save_chats(st.session_state.chats)
        st.session_state.job = None
        st.rerun()  # show the saved answer and start the next question


if chat is None:
    # New chat: greeting, input in the middle, then suggestions
    st.markdown('<div class="greeting">Hello, I’m August</div>', unsafe_allow_html=True)
    with st.container():  # inside a container, the input is not stuck to the bottom
        st.chat_input("Ask August", key="box", on_submit=send_typed)
    for icon, text in SUGGESTIONS:
        st.button(text, icon=icon, type="tertiary", on_click=add_question, args=(text,))
else:
    # Chat started: input stays at the bottom
    st.chat_input("Ask August", key="box", on_submit=send_typed)
    for message in chat["messages"]:
        st.chat_message(message["role"], avatar=AVATARS[message["role"]]).write(message["content"])

if "error" in st.session_state:
    st.error(st.session_state.pop("error"))

if st.session_state.job is not None:
    show_reply()

# Questions still waiting
for item in st.session_state.queue:
    if item["chat"] is chat:
        st.chat_message("user", avatar=AVATARS["user"]).write(item["question"])
        st.caption("Waiting...")
