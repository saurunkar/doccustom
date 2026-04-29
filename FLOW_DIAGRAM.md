# 📊 APPLICATION FLOW VISUALIZATION

## 🎬 User Journey

```
┌─────────────────────────────────────────────────────────────────┐
│                    CERTIFICATE CUSTOMIZER                        │
│                         User Flow                                │
└─────────────────────────────────────────────────────────────────┘

     USER                    FRONTEND                  BACKEND
      │                         │                         │
      │   1. Open Browser       │                         │
      ├────────────────────────>│                         │
      │                         │                         │
      │   2. Upload PDF         │                         │
      ├────────────────────────>│                         │
      │                         │   POST /api/upload      │
      │                         ├────────────────────────>│
      │                         │                         │ 3. Save PDF
      │                         │                         │ 4. Extract text
      │                         │                         │ 5. AI detect fields
      │                         │                         │
      │                         │<────────────────────────┤
      │                         │  {fields, preview}      │
      │                         │                         │
      │<────────────────────────┤                         │
      │   Show fields editor    │                         │
      │                         │                         │
      │   6. Edit field values  │                         │
      ├────────────────────────>│                         │
      │                         │  (auto-save debounce)   │
      │                         │                         │
      │   7. Click "Preview"    │                         │
      ├────────────────────────>│                         │
      │                         │   POST /api/preview     │
      │                         ├────────────────────────>│
      │                         │                         │ 8. Generate preview
      │                         │<────────────────────────┤
      │<────────────────────────┤   {preview image}       │
      │   Show preview          │                         │
      │                         │                         │
      │   9. Click "Download"   │                         │
      ├────────────────────────>│                         │
      │                         │   POST /api/generate    │
      │                         ├────────────────────────>│
      │                         │                         │ 10. Generate PDF
      │                         │<────────────────────────┤
      │                         │   {PDF blob}            │
      │<────────────────────────┤                         │
      │   Download PDF          │                         │
      │                         │                         │
      │                         │                         │ 11. Cleanup (5 min)
      │                         │                         │
```

---

## 🔄 Data Flow

```
                    ┌─────────────────┐
                    │   Upload PDF    │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │  PDF Analyzer   │
                    │  Extract Text   │
                    │  + Coordinates  │
                    └────────┬────────┘
                             │
            ┌────────────────┴────────────────┐
            │                                 │
     ┌──────▼──────┐                 ┌───────▼────────┐
     │ AI Detector │                 │ Pattern Match  │
     │ (Claude API)│                 │   (Fallback)   │
     └──────┬──────┘                 └───────┬────────┘
            │                                 │
            └────────────────┬────────────────┘
                             │
                    ┌────────▼────────┐
                    │ Field Schema    │
                    │ {id, label,     │
                    │  value, pos}    │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │ JSON Editor     │
                    │ (User Input)    │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │ PDF Generator   │
                    │ Overlay Text    │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │  Final PDF      │
                    │  Download       │
                    └─────────────────┘
```

---

## 🏗️ System Architecture

```
┌───────────────────────────────────────────────────────────┐
│                       FRONTEND LAYER                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │    Upload    │  │    Editor    │  │   Preview    │   │
│  │   Panel      │  │    Panel     │  │    Panel     │   │
│  │  (Right)     │  │   (Middle)   │  │    (Left)    │   │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘   │
│         │                 │                  │            │
│         └─────────────────┼──────────────────┘            │
│                           │                               │
│                    ┌──────▼──────┐                        │
│                    │  API Client │                        │
│                    │  (api.js)   │                        │
│                    └──────┬──────┘                        │
└───────────────────────────┼────────────────────────────────┘
                            │
                       HTTP/JSON
                            │
┌───────────────────────────▼────────────────────────────────┐
│                     BACKEND LAYER (Flask)                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │   /upload    │  │  /preview    │  │  /generate   │   │
│  │   endpoint   │  │  endpoint    │  │   endpoint   │   │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘   │
│         │                 │                  │            │
│         └─────────────────┼──────────────────┘            │
│                           │                               │
│                    ┌──────▼──────┐                        │
│                    │  Services   │                        │
│                    │  Layer      │                        │
│                    └──────┬──────┘                        │
│         ┌─────────────────┼─────────────────┐            │
│         │                 │                 │            │
│  ┌──────▼──────┐  ┌───────▼────┐  ┌────────▼───────┐   │
│  │     PDF     │  │    AI      │  │      PDF       │   │
│  │   Analyzer  │  │  Detector  │  │   Generator    │   │
│  └─────────────┘  └────────────┘  └────────────────┘   │
└────────────────────────────────────────────────────────────┘
                            │
┌───────────────────────────▼────────────────────────────────┐
│                    EXTERNAL SERVICES                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │   PyMuPDF    │  │  Claude API  │  │  Temp File   │   │
│  │  (PDF Ops)   │  │ (AI Detect)  │  │   System     │   │
│  └──────────────┘  └──────────────┘  └──────────────┘   │
└────────────────────────────────────────────────────────────┘
```

---

## 🎨 Frontend Components

```
index.html
    │
    ├── Header
    │   └── Title + Description
    │
    └── Main Panels (Grid)
        │
        ├── RIGHT PANEL (Upload)
        │   ├── Upload Area (Drag & Drop)
        │   ├── Browse Button
        │   ├── Upload Status (Spinner)
        │   └── Template Info (After upload)
        │
        ├── MIDDLE PANEL (Editor)
        │   ├── Editor Placeholder (Initial)
        │   ├── Fields Editor (After upload)
        │   │   └── Field Groups (Dynamic)
        │   │       ├── Label
        │   │       ├── Category Badge
        │   │       └── Input Field
        │   └── Update Preview Button
        │
        └── LEFT PANEL (Preview)
            ├── Preview Placeholder (Initial)
            ├── Preview Image (After processing)
            └── Download Button
```

---

## 🔐 API Endpoints

```
┌─────────────────────────────────────────────────────────┐
│                    API SPECIFICATION                     │
└─────────────────────────────────────────────────────────┘

POST /api/upload
├── Input: multipart/form-data (PDF file)
├── Process:
│   ├── Save to temp directory
│   ├── Extract text with PyMuPDF
│   ├── Detect fields (AI or pattern)
│   └── Generate preview image
└── Output:
    {
      "session_id": "uuid",
      "fields": [{id, label, value, type, position}],
      "pdf_info": {page_count, pages},
      "preview": "base64_image"
    }

POST /api/preview
├── Input:
│   {
│     "session_id": "uuid",
│     "fields": [{...updated values...}]
│   }
├── Process:
│   ├── Load template PDF
│   ├── Generate preview with new values
│   └── Convert to image
└── Output:
    {
      "preview": "base64_image"
    }

POST /api/generate
├── Input:
│   {
│     "session_id": "uuid",
│     "fields": [{...final values...}]
│   }
├── Process:
│   ├── Load template PDF
│   ├── Overlay custom text
│   ├── Generate final PDF
│   └── Schedule cleanup
└── Output: PDF file (blob)

POST /api/cleanup
├── Input: {"session_id": "uuid"}
├── Process: Delete session directory
└── Output: {"success": true}
```

---

## 📦 File Structure Details

```
Backend Files:
├── app.py (341 lines)
│   ├── Flask setup
│   ├── CORS configuration
│   ├── Route handlers
│   └── Error handling
│
├── config.py (23 lines)
│   ├── Environment variables
│   ├── Path configuration
│   └── Constants
│
├── services/
│   ├── pdf_analyzer.py (68 lines)
│   │   ├── Text extraction
│   │   ├── Coordinate tracking
│   │   └── Image rendering
│   │
│   ├── ai_detector.py (136 lines)
│   │   ├── Claude API integration
│   │   ├── Field detection logic
│   │   └── Pattern fallback
│   │
│   └── pdf_generator.py (76 lines)
│       ├── PDF overlay
│       ├── Text positioning
│       └── Preview generation
│
└── utils/
    └── file_manager.py (61 lines)
        ├── Session management
        ├── File operations
        └── Cleanup scheduling

Frontend Files:
├── index.html (110 lines)
│   └── 3-panel layout
│
├── css/styles.css (302 lines)
│   ├── Gradient theme
│   ├── Responsive design
│   └── Animations
│
└── js/
    ├── api.js (60 lines)
    │   └── HTTP client
    │
    ├── upload.js (72 lines)
    │   ├── File handling
    │   └── Drag & drop
    │
    ├── editor.js (82 lines)
    │   ├── Field rendering
    │   ├── Input handling
    │   └── Auto-save
    │
    └── preview.js (75 lines)
        ├── Preview updates
        └── Download logic

Total: ~1,406 lines of code
```

---

## 🧪 Test Scenarios

1. **Happy Path**
   - Upload sample PDF → Fields detected → Edit values → Preview updates → Download works

2. **Edge Cases**
   - Large PDF (10+ pages)
   - PDF with no text
   - Invalid PDF file
   - Network timeout
   - Concurrent uploads

3. **Error Handling**
   - Backend offline
   - API key missing
   - File too large
   - Session expired

---

**This is your complete working prototype!** 🎉

Test it out and let me know what to build next!
