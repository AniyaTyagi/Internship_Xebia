// Global variables
let analysisData = null;

// File input handler
document.getElementById('resumeFile').addEventListener('change', function(e) {
    const fileName = e.target.files[0]?.name || 'Choose PDF File';
    document.getElementById('fileName').textContent = fileName;
});

// Form submission
document.getElementById('uploadForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const formData = new FormData(this);
    const fileInput = document.getElementById('resumeFile');
    
    if (!fileInput.files[0]) {
        alert('Please select a PDF file');
        return;
    }
    
    // Show loading
    document.getElementById('uploadSection').style.display = 'none';
    document.getElementById('loading').style.display = 'block';
    document.getElementById('resultsSection').style.display = 'none';
    
    try {
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.error) {
            throw new Error(data.error);
        }
        
        analysisData = data;
        displayResults(data);
        
    } catch (error) {
        alert('Error: ' + error.message);
        document.getElementById('uploadSection').style.display = 'block';
    } finally {
        document.getElementById('loading').style.display = 'none';
    }
});

// Display results
function displayResults(data) {
    // Show results section
    document.getElementById('resultsSection').style.display = 'block';
    
    // Scroll to results
    document.getElementById('resultsSection').scrollIntoView({ behavior: 'smooth' });
    
    // Display ATS Score
    displayScore(data.ats_score);
    
    // Display Skills
    displaySkills(data.skills);
    
    // Display Keywords
    displayKeywords(data.keyword_match);
    
    // Display Recommendations
    displayRecommendations(data.recommendations);
    
    // Display Contact Info
    displayContactInfo(data.contact);
}

// Display ATS Score
function displayScore(atsScore) {
    const score = atsScore.score;
    const grade = atsScore.grade;
    const feedback = atsScore.feedback;
    
    // Animate score
    animateScore(score);
    
    // Set grade
    document.getElementById('scoreGrade').textContent = grade;
    
    // Set feedback
    const feedbackHtml = feedback.map(item => `<p>${item}</p>`).join('');
    document.getElementById('scoreFeedback').innerHTML = feedbackHtml;
    
    // Animate circle
    const circle = document.getElementById('scoreCircle');
    const circumference = 2 * Math.PI * 90;
    const offset = circumference - (score / 100) * circumference;
    circle.style.strokeDashoffset = offset;
}

// Animate score number
function animateScore(targetScore) {
    const scoreElement = document.getElementById('scoreNumber');
    let currentScore = 0;
    const increment = targetScore / 50;
    
    const timer = setInterval(() => {
        currentScore += increment;
        if (currentScore >= targetScore) {
            currentScore = targetScore;
            clearInterval(timer);
        }
        scoreElement.textContent = Math.round(currentScore);
    }, 20);
}

// Display Skills
function displaySkills(skills) {
    const container = document.getElementById('skillsContainer');
    const categories = skills.by_category;
    
    let html = '';
    
    for (const [category, skillList] of Object.entries(categories)) {
        html += `
            <div class="skill-category">
                <h4>${formatCategory(category)}</h4>
                <div class="skill-tags">
                    ${skillList.map(skill => `<span class="skill-tag">${skill}</span>`).join('')}
                </div>
            </div>
        `;
    }
    
    container.innerHTML = html;
    
    // Update stats
    document.getElementById('totalSkills').textContent = skills.count;
    document.getElementById('categoryCount').textContent = Object.keys(categories).length;
}

// Format category name
function formatCategory(category) {
    return category.split('_').map(word => 
        word.charAt(0).toUpperCase() + word.slice(1)
    ).join(' ');
}

// Display Keywords
function displayKeywords(keywordMatch) {
    const percentage = keywordMatch.match_percentage;
    const missingKeywords = keywordMatch.missing_keywords;
    
    // Set percentage
    document.getElementById('matchPercentage').textContent = percentage + '%';
    
    // Display missing keywords
    const container = document.getElementById('missingKeywords');
    if (missingKeywords.length > 0) {
        const html = missingKeywords.map(keyword => 
            `<span class="keyword">${keyword}</span>`
        ).join('');
        container.innerHTML = html;
    } else {
        container.innerHTML = '<p style="color: var(--success);">Great! No critical keywords missing.</p>';
    }
}

// Display Recommendations
function displayRecommendations(recommendations) {
    const container = document.getElementById('recommendations');
    
    const html = recommendations.map(rec => `
        <div class="recommendation ${rec.type}">
            <h4>
                ${getRecommendationIcon(rec.type)}
                ${rec.title}
            </h4>
            <p>${rec.description}</p>
        </div>
    `).join('');
    
    container.innerHTML = html;
}

// Get recommendation icon
function getRecommendationIcon(type) {
    const icons = {
        'critical': '<i class="fas fa-exclamation-circle" style="color: var(--danger);"></i>',
        'warning': '<i class="fas fa-exclamation-triangle" style="color: var(--warning);"></i>',
        'info': '<i class="fas fa-info-circle" style="color: var(--info);"></i>',
        'success': '<i class="fas fa-check-circle" style="color: var(--success);"></i>'
    };
    return icons[type] || icons['info'];
}

// Display Contact Info
function displayContactInfo(contact) {
    const container = document.getElementById('contactInfo');
    
    let html = '';
    
    if (contact.email) {
        html += `
            <div class="contact-item">
                <i class="fas fa-envelope"></i>
                <span>${contact.email}</span>
            </div>
        `;
    }
    
    if (contact.phone) {
        html += `
            <div class="contact-item">
                <i class="fas fa-phone"></i>
                <span>${contact.phone}</span>
            </div>
        `;
    }
    
    if (!contact.email && !contact.phone) {
        html = '<p style="color: var(--gray);">No contact information found in resume.</p>';
    }
    
    container.innerHTML = html;
}

// Export report
function exportReport(format) {
    if (!analysisData) {
        alert('No data to export');
        return;
    }
    
    if (format === 'json') {
        const dataStr = JSON.stringify(analysisData, null, 2);
        const dataBlob = new Blob([dataStr], { type: 'application/json' });
        const url = URL.createObjectURL(dataBlob);
        const link = document.createElement('a');
        link.href = url;
        link.download = 'resume_analysis.json';
        link.click();
        URL.revokeObjectURL(url);
    }
}

// Reset analyzer
function resetAnalyzer() {
    document.getElementById('uploadSection').style.display = 'block';
    document.getElementById('resultsSection').style.display = 'none';
    document.getElementById('uploadForm').reset();
    document.getElementById('fileName').textContent = 'Choose PDF File';
    analysisData = null;
    
    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}
