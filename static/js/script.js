// ================================
// PAGE NAVIGATION
// ================================
const navLinks = document.querySelectorAll('.nav-link');
const pageContainer = document.querySelector('.page-container');

navLinks.forEach(link => {
    link.addEventListener('click', (e) => {
        e.preventDefault();
        
        // Remove active class from all links
        navLinks.forEach(l => l.classList.remove('active'));
        link.classList.add('active');
        
        // Get page name
        const pageName = link.getAttribute('data-page');
        
        // Hide all pages
        const pages = document.querySelectorAll('.page');
        pages.forEach(page => page.classList.remove('active'));
        
        // Show selected page
        const selectedPage = document.getElementById(pageName);
        if (selectedPage) {
            selectedPage.classList.add('active');
            updatePageHeader(pageName);
        }
    });
});

// ================================
// UPDATE PAGE HEADER
// ================================
function updatePageHeader(pageName) {
    const pageTitle = document.getElementById('page-title');
    const pageSubtitle = document.getElementById('page-subtitle');
    const today = new Date();
    const dateString = today.toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
    const timeString = today.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });

    const titles = {
        'dashboard': { title: 'Good Morning, Adam!', subtitle: `${dateString} | ${timeString}` },
        'daily-input': { title: 'Daily Health Input', subtitle: 'Track your daily vitals and health metrics' },
        'doctor-panel': { title: 'Doctor Panel & Consultation', subtitle: 'Connect with your healthcare providers' },
        'analysis': { title: 'Gemini AI Health Analysis', subtitle: 'Get personalized health insights from Gemini' },
        'reports': { title: 'Medical Reports', subtitle: 'View and manage your medical documents' }
    };

    const headerInfo = titles[pageName] || titles['dashboard'];
    pageTitle.textContent = headerInfo.title;
    pageSubtitle.textContent = headerInfo.subtitle;
}

// ================================
// DAILY INPUT FORM
// ================================
const dailyInputForm = document.getElementById('dailyInputForm');
let uploadedFiles = [];

// Set today's date as default
if (dailyInputForm) {
    const today = new Date().toISOString().split('T')[0];
    document.getElementById('inputDate').value = today;

    // Update mood and pain values
    const moodRange = document.getElementById('mood');
    const painRange = document.getElementById('pain');
    const moodValue = document.getElementById('moodValue');
    const painValue = document.getElementById('painValue');

    moodRange.addEventListener('input', () => {
        moodValue.textContent = moodRange.value;
    });

    painRange.addEventListener('input', () => {
        painValue.textContent = painRange.value;
    });

    // ================================
    // FILE UPLOAD HANDLING
    // ================================
    const uploadArea = document.getElementById('uploadArea');
    const reportFileInput = document.getElementById('reportFile');
    const uploadedFilesContainer = document.getElementById('uploadedFiles');

    // Click to browse
    uploadArea.addEventListener('click', () => {
        reportFileInput.click();
    });

    // File selection
    reportFileInput.addEventListener('change', (e) => {
        handleFiles(e.target.files);
    });

    // Drag and drop
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        e.stopPropagation();
        uploadArea.classList.add('dragover');
    });

    uploadArea.addEventListener('dragleave', () => {
        uploadArea.classList.remove('dragover');
    });

    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        e.stopPropagation();
        uploadArea.classList.remove('dragover');
        handleFiles(e.dataTransfer.files);
    });

    // Handle files
    function handleFiles(files) {
        for (let file of files) {
            // Check file size (max 5MB)
            if (file.size > 5 * 1024 * 1024) {
                showNotification(`File "${file.name}" is too large (max 5MB)`, 'error');
                continue;
            }

            // Create file object
            const fileObj = {
                id: Date.now() + Math.random(),
                name: file.name,
                size: formatFileSize(file.size),
                type: getFileType(file.name),
                file: file
            };

            uploadedFiles.push(fileObj);
            displayUploadedFile(fileObj);
        }
    }

    // Display uploaded file
    function displayUploadedFile(fileObj) {
        const fileItem = document.createElement('div');
        fileItem.className = 'file-item';
        fileItem.id = `file-${fileObj.id}`;

        const fileIcon = getFileIcon(fileObj.type);
        
        fileItem.innerHTML = `
            <div class="file-item-info">
                <div class="file-icon ${fileObj.type}">
                    ${fileIcon}
                </div>
                <div class="file-details">
                    <h4>${fileObj.name}</h4>
                    <span class="file-size">${fileObj.size}</span>
                </div>
            </div>
            <div class="file-actions">
                <button class="file-remove-btn" type="button">
                    <i class="fas fa-trash-alt"></i>
                </button>
            </div>
        `;

        // Remove button
        fileItem.querySelector('.file-remove-btn').addEventListener('click', () => {
            uploadedFiles = uploadedFiles.filter(f => f.id !== fileObj.id);
            fileItem.remove();
            if (uploadedFiles.length === 0) {
                reportFileInput.value = '';
            }
        });

        uploadedFilesContainer.appendChild(fileItem);
    }

    // Get file icon
    function getFileIcon(type) {
        const icons = {
            'pdf': '<i class="fas fa-file-pdf"></i>',
            'image': '<i class="fas fa-image"></i>',
            'doc': '<i class="fas fa-file-word"></i>'
        };
        return icons[type] || '<i class="fas fa-file"></i>';
    }

    // Get file type
    function getFileType(fileName) {
        const ext = fileName.split('.').pop().toLowerCase();
        if (ext === 'pdf') return 'pdf';
        if (['jpg', 'jpeg', 'png', 'gif'].includes(ext)) return 'image';
        if (['doc', 'docx'].includes(ext)) return 'doc';
        return 'file';
    }

    // Format file size
    function formatFileSize(bytes) {
        if (bytes === 0) return '0 Bytes';
        const k = 1024;
        const sizes = ['Bytes', 'KB', 'MB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return Math.round((bytes / Math.pow(k, i)) * 100) / 100 + ' ' + sizes[i];
    }

    // Form submission
    dailyInputForm.addEventListener('submit', (e) => {
        e.preventDefault();

        // Collect form data
        const formData = {
            date: document.getElementById('inputDate').value,
            weight: document.getElementById('weight').value,
            bpSystolic: document.getElementById('bpSystolic').value,
            bpDiastolic: document.getElementById('bpDiastolic').value,
            heartRate: document.getElementById('heartRate').value,
            sleep: document.getElementById('sleep').value,
            exercise: document.getElementById('exercise').value,
            mood: document.getElementById('mood').value,
            pain: document.getElementById('pain').value,
            symptoms: document.getElementById('symptoms').value,
            diet: document.getElementById('diet').value,
            uploadedFiles: uploadedFiles.map(f => ({
                name: f.name,
                size: f.size,
                type: f.type
            }))
        };

        // Save to localStorage
        const existingData = JSON.parse(localStorage.getItem('dailyInputs')) || [];
        existingData.push({...formData, timestamp: new Date().toISOString()});
        localStorage.setItem('dailyInputs', JSON.stringify(existingData));

        // Show success message
        showNotification(`Daily input saved successfully with ${uploadedFiles.length} file(s)!`, 'success');

        // Reset form
        dailyInputForm.reset();
        uploadedFiles = [];
        uploadedFilesContainer.innerHTML = '';
        document.getElementById('inputDate').value = today;
        moodValue.textContent = '5';
        painValue.textContent = '5';
    });
}

// ================================
// ANALYSIS FORM
// ================================
const analysisForm = document.getElementById('analysisForm');

if (analysisForm) {
    analysisForm.addEventListener('submit', (e) => {
        e.preventDefault();

        const query = document.getElementById('analysisQuery').value;

        if (!query.trim()) {
            showNotification('Please enter a query', 'warning');
            return;
        }

        // Simulate AI analysis (in real app, this would call Gemini API)
        const analysisResult = generateMockAnalysis(query);
        
        // Save analysis to localStorage
        const existingAnalysis = JSON.parse(localStorage.getItem('analysisHistory')) || [];
        existingAnalysis.unshift(analysisResult);
        localStorage.setItem('analysisHistory', JSON.stringify(existingAnalysis));

        // Update the analysis display
        updateAnalysisDisplay(analysisResult);

        // Clear form
        document.getElementById('analysisQuery').value = '';
        
        showNotification('Analysis generated successfully!', 'success');
    });
}

// ================================
// GENERATE MOCK ANALYSIS
// ================================
function generateMockAnalysis(query) {
    const timestamp = new Date().toLocaleString();
    
    const analyses = [
        {
            query: query,
            analysis: `Based on your query about "${query}", our AI analysis suggests:
            
1. Primary Observation: Your symptoms require attention
2. Risk Assessment: Moderate risk based on current data
3. Recommendations:
   • Consult with your primary physician
   • Maintain current medication schedule
   • Monitor vital signs daily
   • Increase water intake
   • Avoid strenuous activities
4. Follow-up: Schedule consultation within 3-5 days`,
            timestamp: timestamp
        }
    ];
    
    return analyses[0];
}

// ================================
// UPDATE ANALYSIS DISPLAY
// ================================
function updateAnalysisDisplay(result) {
    const resultsContainer = document.querySelector('.analysis-results');
    
    if (resultsContainer) {
        const newCard = document.createElement('div');
        newCard.className = 'analysis-card';
        newCard.innerHTML = `
            <div class="analysis-header">
                <h4><i class="fas fa-robot"></i> Gemini Analysis Result</h4>
                <span class="timestamp">${result.timestamp}</span>
            </div>
            <div class="analysis-content">
                <p><strong>Your Query:</strong> "${result.query}"</p>
                <hr>
                <p><strong>AI Analysis:</strong></p>
                <p>${result.analysis.replace(/\n/g, '<br>')}</p>
                <p style="margin-top: 15px; padding-top: 15px; border-top: 1px solid #e0e0e0;">
                    <em>⚠️ Disclaimer: This analysis is for informational purposes only and should not replace professional medical advice. Always consult with a healthcare provider for serious symptoms.</em>
                </p>
            </div>
            <div class="analysis-actions">
                <button class="btn btn-secondary btn-sm">
                    <i class="fas fa-bookmark"></i> Save Analysis
                </button>
                <button class="btn btn-secondary btn-sm">
                    <i class="fas fa-print"></i> Print
                </button>
                <button class="btn btn-secondary btn-sm">
                    <i class="fas fa-share-alt"></i> Share with Doctor
                </button>
            </div>
        `;
        
        resultsContainer.insertBefore(newCard, resultsContainer.firstChild);
    }
}

// ================================
// NOTIFICATION SYSTEM
// ================================
function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 16px 24px;
        background: ${getNotificationBackground(type)};
        color: white;
        border-radius: 8px;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
        z-index: 9999;
        animation: slideIn 0.3s ease-out;
        max-width: 400px;
    `;
    
    notification.textContent = message;
    document.body.appendChild(notification);

    // Remove after 3 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease-out';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

function getNotificationBackground(type) {
    const backgrounds = {
        'success': '#10B981',
        'error': '#EF4444',
        'warning': '#F59E0B',
        'info': '#3B82F6'
    };
    return backgrounds[type] || backgrounds['info'];
}

// Add animation styles
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }

    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// ================================
// DOCTOR PANEL INTERACTIONS
// ================================
document.addEventListener('click', (e) => {
    if (e.target.classList.contains('btn-primary') && e.target.textContent.includes('Video Call')) {
        const doctorCard = e.target.closest('.doctor-card');
        const doctorName = doctorCard.querySelector('.doctor-info h3').textContent;
        showNotification(`Initiating video call with ${doctorName}...`, 'info');
    }

    if (e.target.classList.contains('btn-secondary') && e.target.textContent.includes('Schedule')) {
        showNotification('Opening appointment scheduler...', 'info');
    }

    if (e.target.classList.contains('btn-secondary') && e.target.textContent.includes('Download')) {
        showNotification('Downloading report...', 'success');
    }

    if (e.target.classList.contains('btn-secondary') && e.target.textContent.includes('View')) {
        showNotification('Opening report viewer...', 'info');
    }

    if (e.target.classList.contains('btn-secondary') && e.target.textContent.includes('Save')) {
        showNotification('Analysis saved to your records!', 'success');
    }

    if (e.target.classList.contains('btn-secondary') && e.target.textContent.includes('Print')) {
        window.print();
    }

    if (e.target.classList.contains('btn-secondary') && e.target.textContent.includes('Share')) {
        showNotification('Analysis shared with your doctor!', 'success');
    }
});

// ================================
// LOGOUT BUTTON
// ================================
document.querySelector('.logout-btn').addEventListener('click', (e) => {
    e.preventDefault();
    if (confirm('Are you sure you want to logout?')) {
        showNotification('Logging out...', 'info');
        setTimeout(() => {
            // Redirect to login page (in real app)
            location.href = 'login.html';
        }, 1500);
    }
});

// ================================
// INITIALIZE
// ================================
document.addEventListener('DOMContentLoaded', () => {
    // Set first nav link as active
    const firstNavLink = document.querySelector('.nav-link');
    if (firstNavLink) {
        firstNavLink.click();
    }

    // Update time every minute
    function updateTime() {
        const today = new Date();
        const dateString = today.toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
        const timeString = today.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
        
        const subtitle = document.getElementById('page-subtitle');
        if (subtitle && !subtitle.textContent.includes('Track') && !subtitle.textContent.includes('Connect') && !subtitle.textContent.includes('Get')) {
            subtitle.textContent = `${dateString} | ${timeString}`;
        }
    }

    updateTime();
    setInterval(updateTime, 60000);

    console.log('Dashboard initialized successfully!');
});
