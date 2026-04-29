# 🚀 QUICK START GUIDE

## Get Up and Running in 2 Minutes!

### Step 1: Start the Backend (Terminal 1)

```bash
cd certificate-customizer/backend
python app.py
```

You should see:
```
============================================================
Certificate Customizer Backend
============================================================
Temp directory: ...
AI Detection: Disabled (using fallback)
============================================================
 * Running on http://0.0.0.0:5000
```

### Step 2: Open the Frontend

Open `certificate-customizer/frontend/index.html` in your browser

**OR** use a simple HTTP server (Terminal 2):
```bash
cd certificate-customizer/frontend
python -m http.server 8000
```
Then open: http://localhost:8000

### Step 3: Test It Out!

1. **Upload** the included `sample_certificate.pdf`
2. **Wait** for AI analysis (2-5 seconds)
3. **Edit** fields in the middle panel:
   - Change "John Smith" to your name
   - Update the course name
   - Modify the date
   - Change organization name
4. **Click** "Update Preview" to see changes
5. **Download** your customized certificate!

---

## 🎯 What to Expect

### Without Anthropic API Key (Default):
- Uses simple pattern-based field detection
- Detects common editable fields automatically
- Works perfectly for testing!

### With Anthropic API Key (Optional):
1. Get your key from: https://console.anthropic.com/
2. Create `.env` file:
   ```bash
   cd certificate-customizer
   cp .env.example .env
   # Edit .env and add: ANTHROPIC_API_KEY=your_key_here
   ```
3. Restart the backend
4. Get intelligent field detection!

---

## 📸 Expected Flow

```
1. Upload PDF
   ↓
2. Backend extracts text + positions
   ↓
3. AI/Pattern detection identifies editable fields
   ↓
4. Frontend shows fields in JSON editor
   ↓
5. You edit the values
   ↓
6. Click "Update Preview"
   ↓
7. See real-time preview on left
   ↓
8. Download customized PDF
```

---

## 🐛 Troubleshooting

**"Connection refused" error:**
- Make sure backend is running on port 5000
- Check: `curl http://localhost:5000/api/health`

**"CORS error" in browser:**
- Backend automatically enables CORS
- Make sure you're using Chrome/Firefox

**Preview not updating:**
- Check browser console (F12)
- Verify fields have valid values
- Make sure backend is running

**No fields detected:**
- The sample PDF should work out of the box
- Try with your own PDF that has clear text fields
- Enable AI detection with API key for better results

---

## 💡 Tips for Best Results

1. **PDF Quality**: Use PDFs with clear, selectable text (not scanned images)
2. **Field Detection**: PDFs with placeholder patterns like "{{NAME}}" work great
3. **Font Issues**: The app uses standard fonts for compatibility
4. **Testing**: Start with the sample certificate, then try your own

---

## 🎨 Customization Ideas

Once you've tested the basic flow, try:

- Creating your own certificate templates
- Adding more field types (dates, IDs, etc.)
- Styling the frontend with your brand colors
- Adding user authentication
- Supporting batch processing

---

## 📝 Next Steps

After experiencing the prototype:
1. We can enhance AI detection
2. Add support for images and DOCX
3. Build template management
4. Add batch processing
5. Deploy to production

**Enjoy your certificate customizer!** 🎉
