from flask import Flask, render_template, request, send_file
from PyPDF2 import PdfReader, PdfWriter
import io

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/split", methods=["POST"])
def split_pdf():
    file = request.files["pdf"]
    start = int(request.form["start"])
    end = int(request.form["end"])
    reader = PdfReader(file)
    writer = PdfWriter()
    for i in range(start, end):
        writer.add_page(reader.pages[i])
    output = io.BytesIO()
    writer.write(output)
    output.seek(0)
    return send_file(output, as_attachment=True, download_name="split.pdf")

@app.route("/merge", methods=["POST"])
def merge_pdf():
    files = request.files.getlist("pdfs")
    writer = PdfWriter()
    for f in files:
        reader = PdfReader(f)
        for page in reader.pages:
            writer.add_page(page)
    output = io.BytesIO()
    writer.write(output)
    output.seek(0)
    return send_file(output, as_attachment=True, download_name="merged.pdf")

if __name__ == "__main__":
    app.run(debug=True)
