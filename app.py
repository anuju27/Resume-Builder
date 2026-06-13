"""
Resume Builder Web Application
Flask backend for Resume Builder Agent with REST API
"""

from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import json
import os
from datetime import datetime
from io import BytesIO
from pathlib import Path

from resume_agent import ResumeBuilderAgent
from data_models import ResumerData, ProfessionLevel

app = Flask(__name__)
CORS(app)

# Configuration
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

# Initialize Resume Agent
agent = ResumeBuilderAgent(output_dir=str(OUTPUT_DIR))


@app.route('/')
def index():
    """Serve the main resume builder page"""
    return render_template('index.html')


@app.route('/api/validate', methods=['POST'])
def validate_resume():
    """Validate resume data"""
    try:
        data = request.json
        is_valid, errors = agent.validate_json_input(data)
        
        return jsonify({
            'valid': is_valid,
            'errors': errors if not is_valid else [],
            'message': 'Resume data is valid!' if is_valid else 'Please fix the errors below'
        })
    except Exception as e:
        return jsonify({
            'valid': False,
            'errors': [str(e)],
            'message': 'Validation failed'
        }), 400


@app.route('/api/preview', methods=['POST'])
def preview_resume():
    """Generate and return resume preview in HTML"""
    try:
        data = request.json
        
        # Validate first
        is_valid, errors = agent.validate_json_input(data)
        if not is_valid:
            return jsonify({
                'success': False,
                'errors': errors,
                'message': 'Invalid resume data'
            }), 400
        
        # Generate resume
        resume_data = agent.build_from_json(data)
        from resume_generator import ResumeBuilder
        
        builder = ResumeBuilder()
        html_content = builder.build(resume_data, 'HTML')
        
        return jsonify({
            'success': True,
            'html': html_content,
            'message': 'Preview generated successfully'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'errors': [str(e)],
            'message': 'Failed to generate preview'
        }), 400


@app.route('/api/generate', methods=['POST'])
def generate_resume():
    """Generate and download resume in specified formats"""
    try:
        data = request.json
        formats = data.get('formats', ['html'])
        filename = data.get('filename', f'resume_{datetime.now().strftime("%Y%m%d_%H%M%S")}')
        
        # Validate
        is_valid, errors = agent.validate_json_input(data.get('resume', {}))
        if not is_valid:
            return jsonify({
                'success': False,
                'errors': errors,
                'message': 'Invalid resume data'
            }), 400
        
        # Generate
        resume_data = agent.build_from_json(data.get('resume', {}))
        generated_files = agent.generate_resume(
            resume_data,
            formats,
            filename
        )
        
        return jsonify({
            'success': True,
            'files': generated_files,
            'message': f'Resume generated in {len(generated_files)} format(s)',
            'download_path': f'/api/download/{filename}'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'errors': [str(e)],
            'message': 'Failed to generate resume'
        }), 400


@app.route('/api/download/<filename>')
def download_resume(filename):
    """Download generated resume file"""
    try:
        file_path = OUTPUT_DIR / filename
        
        # Security check - ensure file is in output directory
        if not str(file_path).startswith(str(OUTPUT_DIR)):
            return jsonify({'error': 'Invalid file path'}), 403
        
        if not file_path.exists():
            return jsonify({'error': 'File not found'}), 404
        
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/sample/<level>')
def get_sample_data(level):
    """Get sample resume data for fresher or experienced"""
    try:
        level = level.lower()
        
        if level == 'fresher':
            sample_file = Path('sample_fresher_resume.json')
        elif level == 'experienced':
            sample_file = Path('sample_experienced_resume.json')
        else:
            return jsonify({'error': 'Invalid level. Use "fresher" or "experienced"'}), 400
        
        if not sample_file.exists():
            return jsonify({'error': 'Sample file not found'}), 404
        
        with open(sample_file, 'r') as f:
            sample_data = json.load(f)
        
        return jsonify({
            'success': True,
            'data': sample_data,
            'message': f'{level.capitalize()} sample resume loaded'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/health')
def health_check():
    """API health check"""
    return jsonify({
        'status': 'healthy',
        'version': '1.0.0',
        'timestamp': datetime.now().isoformat()
    })


if __name__ == '__main__':
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║     Resume Builder Web Application - Flask Server      ║
    ║                                                        ║
    ║  🌐 Starting server at: http://localhost:5000         ║
    ║  📝 Open your browser and navigate to the URL         ║
    ║  🔄 Auto-reload enabled - save files to refresh      ║
    ║                                                        ║
    ║  Press CTRL+C to stop the server                      ║
    ╚════════════════════════════════════════════════════════╝
    """)
    app.run(debug=True, host='localhost', port=5000)
