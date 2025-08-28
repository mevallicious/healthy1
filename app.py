import os
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import google.generativeai as genai
from PIL import Image
import io
from fpdf import FPDF

# --- 1. SETUP ---
app = Flask(__name__)
CORS(app)

# --- IMPORTANT: Configure your Gemini API Key ---
# Get your key from https://aistudio.google.com/app/apikey
API_KEY = "AIzaSyAs0r9XdDBtXpRWUbIGRDe376C9m5HKmI0"
try:
    genai.configure(api_key=API_KEY)
    text_model = genai.GenerativeModel('gemini-1.5-flash')
    vision_model = genai.GenerativeModel('gemini-1.5-flash')
    print("✅ Gemini API configured successfully.")
except Exception as e:
    print(f"❌ Error configuring Gemini API: {e}. The API key might be invalid or missing.")
    text_model = None
    vision_model = None

# --- 2. AI CHATBOT ENDPOINT ---
@app.route('/chat', methods=['POST'])
def chat():
    if not text_model:a
        return jsonify({'error': 'Gemini API not configured.'}), 500
    try:
        data = request.get_json()
        user_query = data.get('query')
        language = data.get('language', 'English')
        
        if not user_query:
            return jsonify({'error': 'No query provided'}), 400

        prompt = f"""
        You are an AI Medical Assistant. Your goal is to provide helpful, general information.
        ALWAYS start your response with a clear disclaimer: "As an AI assistant, this is for informational purposes only and not medical advice. Please consult a healthcare professional."
        NEVER provide a diagnosis.
        The user is asking the following question. Please answer in simple, clear {language}.
        User's Question: "{user_query}"
        """
        response = text_model.generate_content(prompt)
        return jsonify({'reply': response.text})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# --- 3. IMAGE ANALYSIS ENDPOINT ---
@app.route('/analyze_image', methods=['POST'])
def analyze_image():
    if not vision_model:
        return jsonify({'error': 'Gemini API not configured.'}), 500
    if 'image' not in request.files:
        return jsonify({'error': 'No image file provided'}), 400
        
    image_file = request.files['image']
    prompt_text = request.form.get('prompt', 'Analyze this image from a health perspective. Describe what you see in simple terms. If it is a prescription, extract the medication, dosage, and frequency.')

    try:
        img = Image.open(image_file.stream)
        response = vision_model.generate_content([prompt_text, img])
        return jsonify({'analysis': response.text})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# --- 4. PDF HEALTH REPORT ENDPOINT ---
class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Your AI-Powered Health Report', 0, 1, 'C')
        self.ln(10)
    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

@app.route('/generate_report', methods=['POST'])
def generate_report():
    try:
        data = request.get_json()
        vitals = data.get('vitals', {})
        
        pdf = PDF()
        pdf.add_page()
        pdf.set_font('Arial', 'B', 12)
        
        pdf.cell(0, 10, 'Health Vitals Summary', 0, 1)
        pdf.set_font('Arial', '', 12)
        for key, value in vitals.items():
            pdf.cell(0, 10, f'{key.replace("_", " ").title()}: {value}', 0, 1)
        
        pdf.ln(10)
        pdf.set_font('Arial', 'I', 10)
        pdf.multi_cell(0, 10, 'Disclaimer: This is an AI-generated summary for informational purposes only and is not a substitute for professional medical advice. Please share this report with your doctor.')
        
        pdf_bytes = pdf.output(dest='S').encode('latin1')
        return send_file(io.BytesIO(pdf_bytes), as_attachment=True, download_name='health_report.pdf', mimetype='application/pdf')
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# --- 5. RUN THE SERVER ---
if __name__ == '__main__':
    print("🚀 Starting Python Flask server on http://localhost:5000")
    app.run(port=5000)