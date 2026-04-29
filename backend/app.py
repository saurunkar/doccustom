from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
from pathlib import Path
import base64

# Import our services
from services.pdf_analyzer import PDFAnalyzer
from services.ai_detector import AIDetector
from services.pdf_generator import PDFGenerator
from utils.file_manager import FileManager
import config

app = Flask(__name__)
CORS(app)
app.config['MAX_CONTENT_LENGTH'] = config.MAX_CONTENT_LENGTH

# Initialize services
file_manager = FileManager(config.TEMP_DIR)
pdf_analyzer = PDFAnalyzer()
ai_detector = AIDetector(config.ANTHROPIC_API_KEY) if config.ANTHROPIC_API_KEY else None
pdf_generator = PDFGenerator()

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "ai_enabled": bool(config.ANTHROPIC_API_KEY)
    })

@app.route('/api/upload', methods=['POST'])
def upload_template():
    """
    Upload PDF template and analyze for editable fields
    """
    if 'file' not in request.files:
        return jsonify({"error": "No file provided"}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
    
    if not config.allowed_file(file.filename):
        return jsonify({"error": "Only PDF files are allowed"}), 400
    
    try:
        # Create session and save file
        session_id, session_dir = file_manager.create_session_dir()
        template_path = file_manager.save_upload(file, session_id)
        
        # Analyze PDF
        text_data = pdf_analyzer.extract_text_with_positions(template_path)
        pdf_info = pdf_analyzer.get_pdf_info(template_path)
        
        # Detect editable fields using AI
        if ai_detector:
            fields = ai_detector.detect_editable_fields(text_data, pdf_info)
        else:
            # Fallback: simple detection
            fields = simple_field_detection(text_data)
        
        # Generate preview image of original
        preview_img = pdf_analyzer.render_page_image(template_path, page_num=0, zoom=2.0)
        preview_base64 = base64.b64encode(preview_img).decode('utf-8')
        
        return jsonify({
            "success": True,
            "session_id": session_id,
            "pdf_info": pdf_info,
            "fields": fields,
            "preview": f"data:image/png;base64,{preview_base64}"
        })
    
    except Exception as e:
        print(f"Upload error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/preview', methods=['POST'])
def generate_preview():
    """
    Generate preview with updated field values
    """
    data = request.json
    session_id = data.get('session_id')
    fields = data.get('fields', [])
    
    if not session_id:
        return jsonify({"error": "No session_id provided"}), 400
    
    try:
        template_path = file_manager.get_file_path(session_id, "template.pdf")
        
        if not template_path.exists():
            return jsonify({"error": "Template not found"}), 404
        
        # Generate preview image
        preview_path = file_manager.get_file_path(session_id, "preview")
        preview_img_path = pdf_generator.generate_preview(
            template_path, 
            fields, 
            preview_path
        )
        
        # Read and encode image
        with open(preview_img_path, 'rb') as f:
            img_data = f.read()
        
        preview_base64 = base64.b64encode(img_data).decode('utf-8')
        
        return jsonify({
            "success": True,
            "preview": f"data:image/png;base64,{preview_base64}"
        })
    
    except Exception as e:
        print(f"Preview error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/generate', methods=['POST'])
def generate_pdf():
    """
    Generate final customized PDF for download
    """
    data = request.json
    session_id = data.get('session_id')
    fields = data.get('fields', [])
    
    if not session_id:
        return jsonify({"error": "No session_id provided"}), 400
    
    try:
        template_path = file_manager.get_file_path(session_id, "template.pdf")
        
        if not template_path.exists():
            return jsonify({"error": "Template not found"}), 404
        
        # Generate final PDF
        output_path = file_manager.get_file_path(session_id, "customized.pdf")
        pdf_generator.generate_custom_pdf(template_path, fields, output_path)
        
        # Schedule cleanup after 5 minutes
        file_manager.cleanup_session(session_id, delay=config.CLEANUP_DELAY_SECONDS)
        
        # Return PDF file
        return send_file(
            output_path,
            mimetype='application/pdf',
            as_attachment=True,
            download_name='customized_certificate.pdf'
        )
    
    except Exception as e:
        print(f"Generate error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/cleanup', methods=['POST'])
def cleanup():
    """
    Manual cleanup endpoint
    """
    data = request.json
    session_id = data.get('session_id')
    
    if session_id:
        file_manager.cleanup_session(session_id)
        return jsonify({"success": True, "message": "Session cleaned up"})
    
    return jsonify({"error": "No session_id provided"}), 400

def simple_field_detection(text_data):
    """
    Fallback simple field detection when AI is not available
    """
    fields = []
    field_counter = 1
    
    for item in text_data:
        text = item["text"].strip()
        
        # Skip very short or very long text
        if len(text) < 3 or len(text) > 100:
            continue
        
        # Detect potential fields (simple heuristic)
        # Look for capitalized words, dates, numbers
        if (text[0].isupper() and ' ' in text) or \
           any(char.isdigit() for char in text):
            
            fields.append({
                "id": f"field_{field_counter}",
                "label": f"Field {field_counter}: {text[:30]}...",
                "value": text,
                "type": "text",
                "category": "auto_detected",
                "position": {
                    "page": item["page"],
                    "bbox": item["bbox"],
                    "font": item["font"],
                    "size": item["size"],
                    "color": item["color"]
                }
            })
            field_counter += 1
    
    return fields[:10]  # Limit to 10 fields for simplicity

if __name__ == '__main__':
    print("=" * 60)
    print("Certificate Customizer Backend")
    print("=" * 60)
    print(f"Temp directory: {config.TEMP_DIR}")
    print(f"AI Detection: {'Enabled' if config.ANTHROPIC_API_KEY else 'Disabled (using fallback)'}")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)
