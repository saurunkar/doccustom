// Editor functionality
const fieldsEditor = document.getElementById('fields-editor');
const updatePreviewBtn = document.getElementById('update-preview-btn');

let editorState = {
    fieldsModified: false
};

// Render fields editor
function renderFieldsEditor(fields) {
    fieldsEditor.innerHTML = '';
    
    fields.forEach((field, index) => {
        const fieldGroup = document.createElement('div');
        fieldGroup.className = 'field-group';
        
        const label = document.createElement('label');
        label.textContent = field.label;
        label.setAttribute('for', `field-${field.id}`);
        
        const category = document.createElement('small');
        category.textContent = `Category: ${field.category}`;
        
        const input = document.createElement('input');
        input.type = 'text';
        input.id = `field-${field.id}`;
        input.value = field.value;
        input.dataset.fieldIndex = index;
        
        // Listen for changes
        input.addEventListener('input', (e) => {
            handleFieldChange(index, e.target.value);
        });
        
        fieldGroup.appendChild(label);
        fieldGroup.appendChild(category);
        fieldGroup.appendChild(input);
        
        fieldsEditor.appendChild(fieldGroup);
    });
    
    // Enable update button
    updatePreviewBtn.disabled = false;
}

// Handle field value changes
function handleFieldChange(fieldIndex, newValue) {
    appState.fields[fieldIndex].value = newValue;
    editorState.fieldsModified = true;
    
    // Visual feedback
    updatePreviewBtn.style.background = '#10b981';
    updatePreviewBtn.textContent = 'Update Preview *';
}

// Update preview button
updatePreviewBtn.addEventListener('click', async () => {
    try {
        updatePreviewBtn.disabled = true;
        updatePreviewBtn.textContent = 'Updating...';
        
        // Generate preview
        const result = await API.generatePreview(appState.sessionId, appState.fields);
        
        // Update preview image
        document.getElementById('preview-image').src = result.preview;
        
        // Enable download button
        document.getElementById('download-btn').disabled = false;
        
        // Reset button
        updatePreviewBtn.textContent = 'Update Preview';
        updatePreviewBtn.style.background = '';
        updatePreviewBtn.disabled = false;
        editorState.fieldsModified = false;
        
    } catch (error) {
        console.error('Preview update error:', error);
        alert('Error updating preview: ' + error.message);
        updatePreviewBtn.disabled = false;
        updatePreviewBtn.textContent = 'Update Preview';
    }
});

// Auto-save on input (debounced)
let autoUpdateTimeout;
fieldsEditor.addEventListener('input', () => {
    clearTimeout(autoUpdateTimeout);
    
    autoUpdateTimeout = setTimeout(() => {
        if (editorState.fieldsModified) {
            updatePreviewBtn.click();
        }
    }, 1500); // Auto-update after 1.5s of no typing
});
