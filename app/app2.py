import streamlit as st
from PyPDF2 import PdfReader, PdfWriter
from io import BytesIO

st.set_page_config(page_title="PDF Split & Merge", page_icon="📄")

st.title("📄 PDF Split & Merge App")
option = st.radio("Select an option:", ["Split PDF", "Merge PDFs"])

if option == "Split PDF":
    pdf_file = st.file_uploader("Upload a PDF file", type=["pdf"])
    start_page = st.number_input("Initial page (1-indexed)", min_value=1)
    end_page = st.number_input("Final page", min_value=1)
    if st.button("Split PDF"):
        if pdf_file:
            reader = PdfReader(pdf_file)
            writer = PdfWriter()
            for i in range(int(start_page), min(int(end_page), len(reader.pages))):
                writer.add_page(reader.pages[i-1])
            output = BytesIO()
            writer.write(output)
            output.seek(0)
            st.download_button(
                label="⬇️ Download the split PDF",
                data=output,
                file_name="split_output.pdf",
                mime="application/pdf"
            )
            st.success("PDF split successfully ✅")
        else:
            st.error("Please upload a PDF file first.")

elif option == "Merge PDFs":
    pdf_files = st.file_uploader("Upload multiple PDFs", type=["pdf"], accept_multiple_files=True)
    if st.button("Merge PDFs"):
        if pdf_files:
            writer = PdfWriter()
            for pdf in pdf_files:
                reader = PdfReader(pdf)
                for page in reader.pages:
                    writer.add_page(page)
            output = BytesIO()
            writer.write(output)
            output.seek(0)
            st.download_button(
                label="⬇️ Download the merged PDF",
                data=output,
                file_name="merged_output.pdf",
                mime="application/pdf"
            )
            st.success("PDFs merged successfully ✅")
        else:
            st.error("Please upload at least one PDF file.")
