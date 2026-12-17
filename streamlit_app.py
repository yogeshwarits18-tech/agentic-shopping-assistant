import requests
import streamlit as st

st.set_page_config(page_title="Agentic Shopping Assistant", page_icon="🛍️")
st.title("🛍️ Agentic Shopping Assistant")
st.caption("Ask for products, comparisons, stock availability or product details.")

api_url = st.sidebar.text_input("Backend URL", "http://127.0.0.1:8000")
st.sidebar.info("Start the FastAPI server before using this interface.")

if "history" not in st.session_state:
    st.session_state.history = []

for item in st.session_state.history:
    with st.chat_message(item["role"]):
        st.markdown(item["content"])

prompt = st.chat_input("Example: Find a laptop under 60000 for programming")
if prompt:
    st.session_state.history.append({"role":"user","content":prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        try:
            response = requests.post(f"{api_url}/chat", json={"message":prompt}, timeout=60)
            response.raise_for_status()
            data = response.json()
            answer = data.get("answer", "No answer returned.")
            st.markdown(answer)
            if data.get("tools_used"):
                st.caption("Tools used: " + ", ".join(data["tools_used"]))
            if data.get("notice"):
                st.warning(data["notice"])
        except requests.RequestException as exc:
            answer = f"Could not reach the backend: {exc}"
            st.error(answer)
    st.session_state.history.append({"role":"assistant","content":answer})
