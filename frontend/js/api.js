// API Configuration
const API_BASE_URL = 'http://localhost:5000/api';

// API Client
const API = {
    async uploadTemplate(file) {
        const formData = new FormData();
        formData.append('file', file);
        
        const response = await fetch(`${API_BASE_URL}/upload`, {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Upload failed');
        }
        
        return await response.json();
    },
    
    async generatePreview(sessionId, fields) {
        const response = await fetch(`${API_BASE_URL}/preview`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_id: sessionId,
                fields: fields
            })
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Preview generation failed');
        }
        
        return await response.json();
    },
    
    async generatePDF(sessionId, fields) {
        const response = await fetch(`${API_BASE_URL}/generate`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_id: sessionId,
                fields: fields
            })
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'PDF generation failed');
        }
        
        // Return blob for download
        return await response.blob();
    },
    
    async cleanup(sessionId) {
        await fetch(`${API_BASE_URL}/cleanup`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_id: sessionId
            })
        });
    }
};
