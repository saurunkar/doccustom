// Global state
let appState = {
    sessionId: null,
    fields: [],
    pdfInfo: null,
    originalPreview: null
};

// DOM Elements
const uploadArea = document.getElementById('upload-area');
const fileInput = document.getElementById('file-input');
const browseBtn = document.getElementById('browse-btn');
const uploadStatus = document.getElementById('upload-status');
const templateInfo = document.getElementById('template-info');
const editorPlaceholder = document.getElementById('editor-placeholder');
const editorContainer = document.getElementById('editor-container');
const previewPlaceholder = document.getElementById('preview-placeholder');
const previewContainer = document.getElementById('preview-container');

// Upload Handlers
browseBtn.addEventListener('click', () => {
    fileInput.click();
});

fileInput.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (file) {
        handleFileUpload(file);
    }
});

// Drag and Drop
uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.style.borderColor = '#764ba2';
    uploadArea.style.background = '#f8f9ff';
});

uploadArea.addEventListener('dragleave', (e) => {
    e.preventDefault();
    uploadArea.style.borderColor = '#667eea';
    uploadArea.style.background = '';
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.style.borderColor = '#667eea';
    uploadArea.style.background = '';
    
    const file = e.dataTransfer.files[0];
    if (file && file.type === 'application/pdf') {
        handleFileUpload(file);
    } else {
        alert('Please upload a PDF file');
    }
});

uploadArea.addEventListener('click', () => {
    fileInput.click();
});

// File Upload Handler
async function handleFileUpload(file) {
    try {
        // Show loading state
        uploadArea.classList.add('hidden');
        uploadStatus.classList.remove('hidden');
        
        // Upload and analyze
        const result = await API.uploadTemplate(file);
        
        // Update state
        appState.sessionId = result.session_id;
        appState.fields = result.fields;
        appState.pdfInfo = result.pdf_info;
        appState.originalPreview = result.preview;
        
        // Show template info
        uploadStatus.classList.add('hidden');
        templateInfo.classList.remove('hidden');
        document.getElementById('page-count').textContent = result.pdf_info.page_count;
        document.getElementById('field-count').textContent = result.fields.length;
        
        // Show editor
        editorPlaceholder.classList.add('hidden');
        editorContainer.classList.remove('hidden');
        renderFieldsEditor(result.fields);
        
        // Show initial preview
        previewPlaceholder.classList.add('hidden');
        previewContainer.classList.remove('hidden');
        document.getElementById('preview-image').src = result.preview;
        
        console.log('Upload successful:', result);
        
    } catch (error) {
        console.error('Upload error:', error);
        alert('Error uploading file: ' + error.message);
        
        // Reset UI
        uploadStatus.classList.add('hidden');
        uploadArea.classList.remove('hidden');
    }
}
