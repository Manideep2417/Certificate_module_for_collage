from flask import Flask, render_template, request, send_file
import io
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate_certificate', methods=['POST'])
def generate_certificate():
    name = request.form.get('name', 'Student')
    course = request.form.get('course', 'Python Web Development')
    
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    p.setFont("Helvetica-Bold", 24)
    p.drawString(100, 720, "Certificate of Completion")
    p.setFont("Helvetica", 18)
    p.drawString(100, 680, f"This is to certify that")
    p.drawString(100, 640, f"{name}")
    p.drawString(100, 600, f"has successfully completed")
    p.drawString(100, 560, f"{course}")
    p.save()
    
    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name=f"{name}_certificate.pdf", mimetype='application/pdf')

if __name__ == '__main__':
    app.run(debug=True)