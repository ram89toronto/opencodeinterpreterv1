
import streamlit as st
from interpreter import interpreter
from prompts import SYSTEM_PROMPT
import os
import base64
from PIL import Image
from io import BytesIO

# --- Helper Function for Streaming Response ---
def stream_interpreter_response(prompt):
    """Handles the streaming output from the interpreter and displays it."""
    # Add user prompt to history and display it
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Prepare for assistant's response
    with st.chat_message("assistant"):
        with st.spinner("Processing..."):
            # Use a container for all parts of the response
            response_container = st.container()

            text_response = ""

            interpreter_instance = st.session_state.interpreter_instance

        try:
            for chunk in interpreter_instance.chat(prompt, stream=True, display=False):
                # Message chunks for text explanations
                if chunk.get('type') == 'message' and 'content' in chunk:
                    text_response += chunk['content']
                    response_container.markdown(text_response + "▌")

                # Code chunks for generated code
                elif chunk.get('type') == 'code' and 'content' in chunk:
                    code_content = chunk['content']
                    response_container.code(code_content, language='python')
                    text_response += f"\n```python\n{code_content}\n```\n"

                # Console output chunks
                elif chunk.get('type') == 'output' and 'content' in chunk:
                    output_content = chunk['content']
                    response_container.text("Output:")
                    response_container.code(output_content, language='bash')
                    text_response += f"\n**Output:**\n```\n{output_content}\n```\n"

                # Image chunks for visualizations
                elif chunk.get('type') == 'image' and chunk.get('format') == 'base64.png':
                    image_b64 = chunk['content']
                    try:
                        image_bytes = base64.b64decode(image_b64)
                        image = Image.open(BytesIO(image_bytes))
                        response_container.image(image, caption="Generated Visualization", use_column_width=True)
                        # We don't add the image to the text history, as it's displayed visually
                    except Exception as e:
                        response_container.error(f"Error displaying image: {e}")

        except Exception as e:
            text_response = f"An error occurred: {e}"
            response_container.error(text_response)

        # Final update to remove the cursor
        response_container.markdown(text_response)

    # Add the final text response to the message history
    st.session_state.messages.append({"role": "assistant", "content": text_response})

# --- Page Configuration ---
st.set_page_config(page_title="AI Data Analyst Assistant", layout="wide")
st.title("AI Data Analyst Assistant")

# --- Session State Initialization ---
if "messages" not in st.session_state:
    st.session_state.messages = []
if "api_configured" not in st.session_state:
    st.session_state.api_configured = False
if "interpreter_instance" not in st.session_state:
    # Initialize the interpreter once and store it
    interpreter.auto_run = True
    interpreter.system_message = SYSTEM_PROMPT
    # Enable image output
    interpreter.computer.emit_images = True
    st.session_state.interpreter_instance = interpreter

# --- Sidebar for API Configuration ---
with st.sidebar:
    st.header("Configuration")
    api_provider = st.selectbox("Choose your AI provider", ["OpenAI", "Gemini"])
    api_key = st.text_input("Enter your API Key", type="password", key="api_key_input")

    if st.button("Configure API"):
        if not api_key:
            st.error("Please enter a valid API key.")
        else:
            try:
                if api_provider == "OpenAI":
                    st.session_state.interpreter_instance.llm.model = "gpt-4-turbo"
                    st.session_state.interpreter_instance.llm.api_key = api_key
                elif api_provider == "Gemini":
                    st.session_state.interpreter_instance.llm.model = "gemini/gemini-pro"
                    st.session_state.interpreter_instance.llm.api_key = api_key

                st.session_state.api_configured = True
                st.success(f"{api_provider} API configured successfully!", icon="✅")
                st.rerun() # Rerun to update the main view
            except Exception as e:
                st.error(f"Failed to configure API. Error: {e}")
                st.session_state.api_configured = False

# --- Main Application ---
if not st.session_state.api_configured:
    st.info("👋 Welcome! Please configure your API key in the sidebar to begin.")
else:
    # Display chat history first
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # File uploader section
    if 'analysis_started' not in st.session_state:
        st.markdown("### Welcome, Analyst!")
        st.markdown("Let's begin with **Step 1: Data Preparation**. Please upload your dataset.")

        uploaded_file = st.file_uploader("Upload a CSV or XLSX file", type=["csv", "xlsx"])

        if uploaded_file:
            workspace_dir = "workspace"
            if not os.path.exists(workspace_dir):
                os.makedirs(workspace_dir)

            file_path = os.path.join(workspace_dir, uploaded_file.name)
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            st.session_state.analysis_started = True

            initial_prompt = (
                f"The user has uploaded '{uploaded_file.name}' to the `workspace/` directory. "
                "You are a Senior Data Analyst Assistant. Your task is to start the **Data Preparation** step. "
                "Begin with step 1.1: analyze the file to determine if it's TIDY or TRANSACTIONAL and then proceed as instructed."
            )

            # Immediately stream the response for the initial analysis
            stream_interpreter_response(initial_prompt)
            st.rerun() # Rerun to clear the uploader and show the chat

    # Chat input for subsequent interactions
    elif prompt := st.chat_input("Your response..."):
        stream_interpreter_response(prompt)
