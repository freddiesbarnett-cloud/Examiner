import streamlit as st
import fitz
from PIL import Image
from io import BytesIO

st.set_page_config(
    page_title="Examiner AI",
    page_icon="📝",
    layout="wide"
)

st.title("📝 Examiner AI")
st.subheader("Your personal A-level exam marker")

st.write(
    "Upload your completed past papers "
    "and let AI help you mark them."
)

st.divider()

subject = st.selectbox(
    "Choose your subject",
    [
        "AQA A-level Maths",
        "AQA A-level Physics",
        "OCR A-level PE"
    ]
)

st.header("Upload your past paper")

uploaded_file = st.file_uploader(
    "Upload a scanned PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    try:
        document = fitz.open(
            stream=uploaded_file.getvalue(),
            filetype="pdf"
        )

        total_pages = len(document)

        st.success("Paper uploaded successfully!")

        st.write(f"Subject: {subject}")
        st.write(f"Number of pages: {total_pages}")

        if total_pages > 0:

            page_number = st.selectbox(
                "Select page",
                range(total_pages),
                format_func=lambda x: f"Page {x + 1}"
            )

            page = document.load_page(page_number)

            pix = page.get_pixmap(
                matrix=fitz.Matrix(1.5, 1.5),
                alpha=False
            )

            image = Image.open(
                BytesIO(pix.tobytes("png"))
            )

            st.subheader("Paper preview")

            st.image(
                image,
                use_container_width=True
            )

        document.close()

    except Exception as error:
        st.error(f"Error reading PDF: {error}")

else:
    st.info("Upload a PDF to get started.")

st.divider()

st.subheader("Coming soon")

st.write("🔍 Handwriting recognition")
st.write("🧠 AI marking against official mark schemes")
st.write("📊 Personal performance tracking")
