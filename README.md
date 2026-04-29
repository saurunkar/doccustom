# 📜 Certificate Customizer

A web application to customize PDF certificates by auto-detecting editable fields using AI and allowing users to personalize them.

## Features

- 🤖 **AI-Powered Field Detection** - Automatically identifies customizable fields
- 📝 **Easy Editing** - Simple JSON-like editor for field values
- 👁️ **Live Preview** - See changes in real-time
- ⬇️ **Instant Download** - Generate and download customized PDFs
- 🧹 **Auto Cleanup** - Temporary files are automatically deleted

## Tech Stack

**Backend:**
- Flask (Python)
- PyMuPDF (PDF processing)
- Anthropic Claude API (AI field detection)

**Frontend:**
- Vanilla JavaScript
- HTML5 & CSS3
- No frameworks required

## Setup Instructions

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt --break-system-packages
```

### 2. Configure Environment

```bash
# Copy example env file
cp .env.example .env

# Edit .env and add your Anthropic API key (optional)
# ANTHROPIC_API_KEY=your_key_here
```

**Note:** The app works without an API key using fallback field detection, but AI detection provides better results.

### 3. Run Backend

```bash
cd backend
python app.py
```

Backend will start on `http://localhost:5000`

### 4. Run Frontend

Open `frontend/index.html` in your browser or use a simple HTTP server:

```bash
cd frontend
python -m http.server 8000
```

Then visit `http://localhost:8000`

## Usage

1. **Upload PDF Template** - Drag and drop or browse for a PDF certificate template
2. **Edit Fields** - Modify detected fields in the middle panel
3. **Preview** - Click "Update Preview" to see your changes
4. **Download** - Click "Download PDF" to get your customized certificate

## Architecture

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│  Frontend   │─────▶│   Flask API  │─────▶│  PyMuPDF    │
│  (Vanilla)  │      │              │      │  + Claude   │
└─────────────┘      └──────────────┘      └─────────────┘
```

## API Endpoints

- `POST /api/upload` - Upload and analyze PDF
- `POST /api/preview` - Generate preview with custom values
- `POST /api/generate` - Generate final PDF for download
- `POST /api/cleanup` - Manual cleanup (automatic after 5 min)

## Project Structure

```
certificate-customizer/
├── backend/
│   ├── app.py              # Flask application
│   ├── config.py           # Configuration
│   ├── requirements.txt    # Python dependencies
│   ├── services/
│   │   ├── pdf_analyzer.py # PDF text extraction
│   │   ├── ai_detector.py  # AI field detection
│   │   └── pdf_generator.py# PDF generation
│   └── utils/
│       └── file_manager.py # File management
├── frontend/
│   ├── index.html
│   ├── css/
│   │   └── styles.css
│   └── js/
│       ├── api.js          # API client
│       ├── upload.js       # Upload handler
│       ├── editor.js       # Field editor
│       └── preview.js      # Preview & download
└── temp/                   # Temporary files (auto-created)
```

## Development Roadmap

- [x] PDF upload and analysis
- [x] AI-powered field detection
- [x] JSON editor
- [x] Live preview
- [x] PDF generation and download
- [ ] Support for images (PNG, JPG)
- [ ] Support for DOCX templates
- [ ] Batch processing
- [ ] Template library
- [ ] User authentication

## Troubleshooting

**Issue:** Upload fails
- Check if backend is running on port 5000
- Verify PDF file is valid and under 16MB

**Issue:** AI detection not working
- Add `ANTHROPIC_API_KEY` to `.env` file
- App falls back to simple detection without API key

**Issue:** Preview not updating
- Check browser console for errors
- Ensure fields have valid values

## License

MIT License - feel free to use and modify!

## Contributing

Pull requests welcome! Please follow the existing code style.
