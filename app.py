
import streamlit as st
import uuid

from masker import PIIMasker
from interceptor import LLMInterceptor

# Page configuration
st.set_page_config(
    page_title="PII Security System",
    page_icon="🔒",
    layout="wide"
)

# Initialize components
if "masker" not in st.session_state:
    st.session_state.masker = PIIMasker()

if "interceptor" not in st.session_state:
    st.session_state.interceptor = LLMInterceptor()

st.title("🔒 PII Masking & Security Service")

st.write(
    "A privacy protection system that detects "
    "and anonymizes sensitive information."
)

st.divider()

# Document input
st.subheader("Upload or Paste Document")

uploaded_file = st.file_uploader(
    "Upload a TXT file",
    type=["txt"]
)

if uploaded_file:
    document_text = uploaded_file.read().decode(
        "utf-8",
        errors="replace"
    )
else:
    document_text = st.text_area(
        "Enter document text",
        height=200,
        placeholder="Paste your document here..."
    )

# Mask button
if st.button("🔍 Detect & Mask PII", type="primary"):

    if document_text.strip():

        document_id = str(uuid.uuid4())

        masked_text = st.session_state.masker.mask_text(
            document_id,
            document_text
        )

        st.session_state.document_id = document_id
        st.session_state.masked_text = masked_text
        st.session_state.original_text = document_text
        st.session_state.restored_text = None

        # Clear previous payloads
        st.session_state.pop("completion_payload", None)
        st.session_state.pop("embedding_payload", None)

    else:
        st.warning("Please upload or enter document text.")

# Display results
if "masked_text" in st.session_state:

    st.divider()
    st.subheader("Document Analysis Results")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Original Document")
        st.text_area(
            "Original",
            st.session_state.original_text,
            height=250,
            disabled=True,
            key="original_display"
        )

    with col2:
        st.markdown("### Anonymized Document")
        st.text_area(
            "Masked",
            st.session_state.masked_text,
            height=250,
            disabled=True,
            key="masked_display"
        )

    st.success("PII masking completed successfully!")

    # Development-only payload viewer
    st.divider()
    st.subheader("Development-Only Payload Viewer")

    st.warning(
        "For development and testing only. "
        "This viewer displays masked outbound payloads, "
        "not the original document."
    )

    enable_viewer = st.checkbox(
        "Enable development-only payload viewer",
        value=False
    )

    if enable_viewer:

        if st.button("Prepare Masked Outbound Payloads"):

            document_id = st.session_state.document_id
            masked_text = st.session_state.masked_text

            # Prepare payloads using already-masked text.
            # Do not send the original document to the interceptor here.
            completion_payload = {
                "model": "test-model",
                "messages": [
                    {
                        "role": "user",
                        "content": masked_text
                    }
                ]
            }

            embedding_payload = {
                "model": "test-embedding-model",
                "input": masked_text
            }

            st.session_state.completion_payload = completion_payload
            st.session_state.embedding_payload = embedding_payload

        if "completion_payload" in st.session_state:

            st.markdown("#### Masked Completion Request")
            st.json(st.session_state.completion_payload)

            st.markdown("#### Masked Embedding Request")
            st.json(st.session_state.embedding_payload)

    # Restore original information
    if st.button("🔓 Restore Original Information"):

        st.session_state.restored_text = (
            st.session_state.masker.unmask_text(
                st.session_state.document_id,
                st.session_state.masked_text
            )
        )

    # Show restored information
    if st.session_state.get("restored_text") is not None:

        st.divider()
        st.subheader("🔓 Restored Document")

        st.text_area(
            "Rehydrated Document",
            st.session_state.restored_text,
            height=200,
            key="restored_display"
        )

        st.success("Original information restored successfully!")
