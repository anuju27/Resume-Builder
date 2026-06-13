/**
 * Resume Builder - Frontend JavaScript
 * Handles form interactions, API calls, and UI updates
 */

// =============================================
// State Management
// =============================================

const formState = {
    personal: {},
    education: [],
    experience: [],
    projects: [],
    skills: [],
    certifications: []
};

// =============================================
// Initialize
// =============================================

document.addEventListener('DOMContentLoaded', function() {
    setupTabNavigation();
    setupFormListeners();
    initializeEducation();
    initializeExperience();
    initializeProjects();
    initializeSkills();
    initializeCertifications();
});

// =============================================
// Tab Navigation
// =============================================

function setupTabNavigation() {
    const tabBtns = document.querySelectorAll('.tab-btn');
    tabBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            const tabName = this.getAttribute('data-tab');
            switchTab(tabName);
        });
    });
}

function switchTab(tabName) {
    // Save current form state
    saveCurrentFormState();

    // Hide all tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });

    // Remove active class from all buttons
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });

    // Show selected tab
    const selectedTab = document.getElementById(tabName);
    if (selectedTab) {
        selectedTab.classList.add('active');
    }

    // Activate corresponding button
    const activeBtn = document.querySelector(`[data-tab="${tabName}"]`);
    if (activeBtn) {
        activeBtn.classList.add('active');
    }

    // Scroll to top
    document.querySelector('.main-content').scrollTop = 0;
}

// =============================================
// Form State Management
// =============================================

function saveCurrentFormState() {
    const form = document.getElementById('resumeForm');
    
    // Save personal info
    formState.personal = {
        contact_info: {
            name: form.querySelector('[name="name"]').value,
            email: form.querySelector('[name="email"]').value,
            phone: form.querySelector('[name="phone"]').value,
            location: form.querySelector('[name="location"]').value,
            linkedin: form.querySelector('[name="linkedin"]').value,
            github: form.querySelector('[name="github"]').value,
            portfolio: form.querySelector('[name="portfolio"]').value
        },
        professional_level: form.querySelector('[name="professional_level"]').value
    };
}

function setupFormListeners() {
    const form = document.getElementById('resumeForm');
    const inputs = form.querySelectorAll('input, select, textarea');
    
    inputs.forEach(input => {
        input.addEventListener('change', function() {
            showNotification('Progress saved automatically', 'success', 2000);
        });
    });
}

// =============================================
// Education Functions
// =============================================

function initializeEducation() {
    addEducation();
}

function addEducation() {
    const list = document.getElementById('educationList');
    const index = list.children.length;
    
    const educationHTML = `
        <div class="form-section" data-education-index="${index}">
            <div class="form-section-header">
                <h4>Education #${index + 1}</h4>
                <button type="button" class="btn-remove" onclick="removeEducation(${index})">Remove</button>
            </div>
            
            <div class="form-row">
                <div class="form-group">
                    <label>Degree/Qualification *</label>
                    <input type="text" data-education-degree placeholder="e.g., B.Tech, MBA, B.Sc">
                </div>
                <div class="form-group">
                    <label>Field of Study *</label>
                    <input type="text" data-education-field placeholder="e.g., Computer Science, Finance">
                </div>
            </div>
            
            <div class="form-group">
                <label>Institution *</label>
                <input type="text" data-education-institution placeholder="e.g., IIT Delhi, Stanford University">
            </div>
            
            <div class="form-row">
                <div class="form-group">
                    <label>Graduation Year</label>
                    <input type="text" data-education-year placeholder="2024">
                </div>
                <div class="form-group">
                    <label>CGPA/Percentage</label>
                    <input type="text" data-education-cgpa placeholder="8.5/10 or 85%">
                </div>
            </div>
            
            <div class="form-group">
                <label>Achievements/Additional Info</label>
                <textarea data-education-achievements placeholder="Dean's list, scholarships, relevant coursework, etc."></textarea>
            </div>
        </div>
    `;
    
    list.insertAdjacentHTML('beforeend', educationHTML);
}

function removeEducation(index) {
    const element = document.querySelector(`[data-education-index="${index}"]`);
    if (element) {
        element.remove();
        renumberEducation();
    }
}

function renumberEducation() {
    const items = document.querySelectorAll('[data-education-index]');
    items.forEach((item, index) => {
        item.setAttribute('data-education-index', index);
        item.querySelector('h4').textContent = `Education #${index + 1}`;
        item.querySelector('button').onclick = () => removeEducation(index);
    });
}

// =============================================
// Experience Functions
// =============================================

function initializeExperience() {
    // Optional: Add one empty by default
}

function addExperience() {
    const list = document.getElementById('experienceList');
    const index = list.children.length;
    
    const experienceHTML = `
        <div class="form-section" data-experience-index="${index}">
            <div class="form-section-header">
                <h4>Experience #${index + 1}</h4>
                <button type="button" class="btn-remove" onclick="removeExperience(${index})">Remove</button>
            </div>
            
            <div class="form-row">
                <div class="form-group">
                    <label>Job Title *</label>
                    <input type="text" data-experience-position placeholder="e.g., Software Engineer, Product Manager">
                </div>
                <div class="form-group">
                    <label>Company *</label>
                    <input type="text" data-experience-company placeholder="e.g., Google, Microsoft">
                </div>
            </div>
            
            <div class="form-row">
                <div class="form-group">
                    <label>Start Date</label>
                    <input type="text" data-experience-start placeholder="e.g., Jan 2022 or 01/2022">
                </div>
                <div class="form-group">
                    <label>End Date (or leave empty if current)</label>
                    <input type="text" data-experience-end placeholder="e.g., Dec 2023 or Present">
                </div>
            </div>
            
            <div class="form-group">
                <label>Location</label>
                <input type="text" data-experience-location placeholder="e.g., Bangalore, Remote">
            </div>
            
            <div class="form-group">
                <label>Responsibilities & Achievements</label>
                <textarea data-experience-responsibilities placeholder="List your key responsibilities and achievements (one per line)"></textarea>
            </div>
            
            <div class="form-group">
                <label>Technologies Used</label>
                <input type="text" data-experience-technologies placeholder="e.g., Python, React, AWS (comma-separated)">
            </div>
        </div>
    `;
    
    list.insertAdjacentHTML('beforeend', experienceHTML);
}

function removeExperience(index) {
    const element = document.querySelector(`[data-experience-index="${index}"]`);
    if (element) {
        element.remove();
        renumberExperience();
    }
}

function renumberExperience() {
    const items = document.querySelectorAll('[data-experience-index]');
    items.forEach((item, index) => {
        item.setAttribute('data-experience-index', index);
        item.querySelector('h4').textContent = `Experience #${index + 1}`;
        item.querySelector('button').onclick = () => removeExperience(index);
    });
}

// =============================================
// Projects Functions
// =============================================

function initializeProjects() {
    // Optional: Add one empty by default
}

function addProject() {
    const list = document.getElementById('projectsList');
    const index = list.children.length;
    
    const projectHTML = `
        <div class="form-section" data-project-index="${index}">
            <div class="form-section-header">
                <h4>Project #${index + 1}</h4>
                <button type="button" class="btn-remove" onclick="removeProject(${index})">Remove</button>
            </div>
            
            <div class="form-group">
                <label>Project Title *</label>
                <input type="text" data-project-title placeholder="e.g., E-commerce Platform, AI Chatbot">
            </div>
            
            <div class="form-group">
                <label>Description</label>
                <textarea data-project-description placeholder="Brief description of what the project does"></textarea>
            </div>
            
            <div class="form-row">
                <div class="form-group">
                    <label>Technologies Used</label>
                    <input type="text" data-project-technologies placeholder="e.g., React, Node.js, MongoDB (comma-separated)">
                </div>
                <div class="form-group">
                    <label>Duration</label>
                    <input type="text" data-project-duration placeholder="e.g., 3 months, Jan-Mar 2023">
                </div>
            </div>
            
            <div class="form-group">
                <label>Project Link</label>
                <input type="url" data-project-link placeholder="https://github.com/yourprofile/project">
            </div>
            
            <div class="form-group">
                <label>Key Features/Highlights</label>
                <textarea data-project-highlights placeholder="List key features or achievements (one per line)"></textarea>
            </div>
        </div>
    `;
    
    list.insertAdjacentHTML('beforeend', projectHTML);
}

function removeProject(index) {
    const element = document.querySelector(`[data-project-index="${index}"]`);
    if (element) {
        element.remove();
        renumberProjects();
    }
}

function renumberProjects() {
    const items = document.querySelectorAll('[data-project-index]');
    items.forEach((item, index) => {
        item.setAttribute('data-project-index', index);
        item.querySelector('h4').textContent = `Project #${index + 1}`;
        item.querySelector('button').onclick = () => removeProject(index);
    });
}

// =============================================
// Skills Functions
// =============================================

function initializeSkills() {
    addSkillCategory();
}

function addSkillCategory() {
    const list = document.getElementById('skillsList');
    const index = list.children.length;
    
    const skillsHTML = `
        <div class="form-section" data-skills-index="${index}">
            <div class="form-section-header">
                <h4>Skill Category #${index + 1}</h4>
                <button type="button" class="btn-remove" onclick="removeSkillCategory(${index})">Remove</button>
            </div>
            
            <div class="form-group">
                <label>Category Name *</label>
                <input type="text" data-skills-category placeholder="e.g., Programming Languages, Frameworks, Tools">
            </div>
            
            <div class="form-group">
                <label>Skills (comma-separated) *</label>
                <input type="text" data-skills-list placeholder="e.g., Python, JavaScript, Java, C++">
            </div>
        </div>
    `;
    
    list.insertAdjacentHTML('beforeend', skillsHTML);
}

function removeSkillCategory(index) {
    const element = document.querySelector(`[data-skills-index="${index}"]`);
    if (element) {
        element.remove();
        renumberSkills();
    }
}

function renumberSkills() {
    const items = document.querySelectorAll('[data-skills-index]');
    items.forEach((item, index) => {
        item.setAttribute('data-skills-index', index);
        item.querySelector('h4').textContent = `Skill Category #${index + 1}`;
        item.querySelector('button').onclick = () => removeSkillCategory(index);
    });
}

// =============================================
// Certifications Functions
// =============================================

function initializeCertifications() {
    // Optional: Add one empty by default
}

function addCertification() {
    const list = document.getElementById('certificationsList');
    const index = list.children.length;
    
    const certHTML = `
        <div class="form-section" data-cert-index="${index}">
            <div class="form-section-header">
                <h4>Certification #${index + 1}</h4>
                <button type="button" class="btn-remove" onclick="removeCertification(${index})">Remove</button>
            </div>
            
            <div class="form-row">
                <div class="form-group">
                    <label>Certification Name *</label>
                    <input type="text" data-cert-name placeholder="e.g., AWS Solutions Architect, Google Cloud Professional">
                </div>
                <div class="form-group">
                    <label>Issuing Organization</label>
                    <input type="text" data-cert-organization placeholder="e.g., Amazon Web Services, Google">
                </div>
            </div>
            
            <div class="form-row">
                <div class="form-group">
                    <label>Issue Date</label>
                    <input type="text" data-cert-issue-date placeholder="e.g., Jan 2023">
                </div>
                <div class="form-group">
                    <label>Expiration Date (if applicable)</label>
                    <input type="text" data-cert-expiry-date placeholder="e.g., Jan 2025">
                </div>
            </div>
            
            <div class="form-group">
                <label>Credential ID/Link</label>
                <input type="url" data-cert-credential-id placeholder="https://credentials.example.com/...">
            </div>
        </div>
    `;
    
    list.insertAdjacentHTML('beforeend', certHTML);
}

function removeCertification(index) {
    const element = document.querySelector(`[data-cert-index="${index}"]`);
    if (element) {
        element.remove();
        renumberCertifications();
    }
}

function renumberCertifications() {
    const items = document.querySelectorAll('[data-cert-index]');
    items.forEach((item, index) => {
        item.setAttribute('data-cert-index', index);
        item.querySelector('h4').textContent = `Certification #${index + 1}`;
        item.querySelector('button').onclick = () => removeCertification(index);
    });
}

// =============================================
// API Functions
// =============================================

async function generatePreview() {
    const resumeData = collectFormData();
    
    if (!resumeData.contact_info.name || !resumeData.contact_info.email) {
        showNotification('Please fill in at least Name and Email', 'error');
        switchTab('personal');
        return;
    }

    showNotification('Generating preview...', 'warning');

    try {
        const response = await fetch('/api/preview', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(resumeData)
        });

        const result = await response.json();

        if (result.success) {
            document.getElementById('previewContent').innerHTML = result.html;
            document.getElementById('previewContainer').style.display = 'block';
            document.getElementById('downloadOptions').style.display = 'block';
            showNotification('Preview generated successfully!', 'success');
        } else {
            showNotification(`Error: ${result.errors.join(', ')}`, 'error');
        }
    } catch (error) {
        showNotification(`Error: ${error.message}`, 'error');
    }
}

async function downloadResume() {
    const resumeData = collectFormData();
    const selectedFormats = Array.from(document.querySelectorAll('[name="format"]:checked'))
        .map(cb => cb.value);

    if (selectedFormats.length === 0) {
        showNotification('Please select at least one format', 'error');
        return;
    }

    showNotification('Generating download...', 'warning');

    try {
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                resume: resumeData,
                formats: selectedFormats,
                filename: `${resumeData.contact_info.name.replace(/\s+/g, '_')}_Resume`
            })
        });

        const result = await response.json();

        if (result.success) {
            showNotification(`Resume generated! Files: ${result.files.join(', ')}`, 'success', 5000);
            
            // Auto-download first file
            if (result.files.length > 0) {
                setTimeout(() => {
                    window.location.href = `/api/download/${result.files[0]}`;
                }, 500);
            }
        } else {
            showNotification(`Error: ${result.errors.join(', ')}`, 'error');
        }
    } catch (error) {
        showNotification(`Error: ${error.message}`, 'error');
    }
}

async function loadSample(level) {
    showNotification(`Loading ${level} sample...`, 'warning');

    try {
        const response = await fetch(`/api/sample/${level}`);
        const result = await response.json();

        if (result.success) {
            populateFormWithData(result.data);
            switchTab('personal');
            showNotification(`${level.charAt(0).toUpperCase() + level.slice(1)} sample loaded!`, 'success');
        } else {
            showNotification(`Error: ${result.error}`, 'error');
        }
    } catch (error) {
        showNotification(`Error: ${error.message}`, 'error');
    }
}

// =============================================
// Form Data Collection
// =============================================

function collectFormData() {
    const form = document.getElementById('resumeForm');
    
    const education = Array.from(document.querySelectorAll('[data-education-index]')).map(el => ({
        degree: el.querySelector('[data-education-degree]').value,
        institution: el.querySelector('[data-education-institution]').value,
        field: el.querySelector('[data-education-field]').value,
        graduation_year: el.querySelector('[data-education-year]').value,
        cgpa: el.querySelector('[data-education-cgpa]').value,
        achievements: el.querySelector('[data-education-achievements]').value.split('\n').filter(a => a.trim())
    })).filter(e => e.degree || e.institution);

    const experience = Array.from(document.querySelectorAll('[data-experience-index]')).map(el => ({
        company: el.querySelector('[data-experience-company]').value,
        position: el.querySelector('[data-experience-position]').value,
        location: el.querySelector('[data-experience-location]').value,
        start_date: el.querySelector('[data-experience-start]').value,
        end_date: el.querySelector('[data-experience-end]').value,
        responsibilities: el.querySelector('[data-experience-responsibilities]').value.split('\n').filter(r => r.trim()),
        technologies_used: el.querySelector('[data-experience-technologies]').value.split(',').map(t => t.trim()).filter(t => t),
        achievements: []
    })).filter(e => e.company || e.position);

    const projects = Array.from(document.querySelectorAll('[data-project-index]')).map(el => ({
        title: el.querySelector('[data-project-title]').value,
        description: el.querySelector('[data-project-description]').value,
        technologies: el.querySelector('[data-project-technologies]').value.split(',').map(t => t.trim()).filter(t => t),
        duration: el.querySelector('[data-project-duration]').value,
        link: el.querySelector('[data-project-link]').value,
        highlights: el.querySelector('[data-project-highlights]').value.split('\n').filter(h => h.trim())
    })).filter(p => p.title);

    const skills = Array.from(document.querySelectorAll('[data-skills-index]')).map(el => ({
        category: el.querySelector('[data-skills-category]').value,
        skills: el.querySelector('[data-skills-list]').value.split(',').map(s => s.trim()).filter(s => s)
    })).filter(s => s.category && s.skills.length > 0);

    const certifications = Array.from(document.querySelectorAll('[data-cert-index]')).map(el => ({
        name: el.querySelector('[data-cert-name]').value,
        issuing_organization: el.querySelector('[data-cert-organization]').value,
        issue_date: el.querySelector('[data-cert-issue-date]').value,
        expiration_date: el.querySelector('[data-cert-expiry-date]').value,
        credential_id: el.querySelector('[data-cert-credential-id]').value
    })).filter(c => c.name);

    return {
        contact_info: {
            name: form.querySelector('[name="name"]').value,
            email: form.querySelector('[name="email"]').value,
            phone: form.querySelector('[name="phone"]').value,
            location: form.querySelector('[name="location"]').value,
            linkedin: form.querySelector('[name="linkedin"]').value,
            github: form.querySelector('[name="github"]').value,
            portfolio: form.querySelector('[name="portfolio"]').value
        },
        professional_level: form.querySelector('[name="professional_level"]').value,
        education: education,
        experience: experience,
        projects: projects,
        skills: skills,
        certifications: certifications
    };
}

// =============================================
// Form Population
// =============================================

function populateFormWithData(data) {
    const form = document.getElementById('resumeForm');
    
    // Personal info
    if (data.contact_info) {
        form.querySelector('[name="name"]').value = data.contact_info.name || '';
        form.querySelector('[name="email"]').value = data.contact_info.email || '';
        form.querySelector('[name="phone"]').value = data.contact_info.phone || '';
        form.querySelector('[name="location"]').value = data.contact_info.location || '';
        form.querySelector('[name="linkedin"]').value = data.contact_info.linkedin || '';
        form.querySelector('[name="github"]').value = data.contact_info.github || '';
        form.querySelector('[name="portfolio"]').value = data.contact_info.portfolio || '';
    }
    
    if (data.professional_level) {
        form.querySelector('[name="professional_level"]').value = data.professional_level;
    }

    // Clear and populate education
    document.getElementById('educationList').innerHTML = '';
    if (data.education && Array.isArray(data.education)) {
        data.education.forEach((edu, index) => {
            addEducation();
            const section = document.querySelector(`[data-education-index="${index}"]`);
            section.querySelector('[data-education-degree]').value = edu.degree || '';
            section.querySelector('[data-education-institution]').value = edu.institution || '';
            section.querySelector('[data-education-field]').value = edu.field || '';
            section.querySelector('[data-education-year]').value = edu.graduation_year || '';
            section.querySelector('[data-education-cgpa]').value = edu.cgpa || '';
            section.querySelector('[data-education-achievements]').value = (edu.achievements || []).join('\n');
        });
    }

    // Clear and populate experience
    document.getElementById('experienceList').innerHTML = '';
    if (data.experience && Array.isArray(data.experience)) {
        data.experience.forEach((exp, index) => {
            addExperience();
            const section = document.querySelector(`[data-experience-index="${index}"]`);
            section.querySelector('[data-experience-company]').value = exp.company || '';
            section.querySelector('[data-experience-position]').value = exp.position || '';
            section.querySelector('[data-experience-location]').value = exp.location || '';
            section.querySelector('[data-experience-start]').value = exp.start_date || '';
            section.querySelector('[data-experience-end]').value = exp.end_date || '';
            section.querySelector('[data-experience-responsibilities]').value = (exp.responsibilities || []).join('\n');
            section.querySelector('[data-experience-technologies]').value = (exp.technologies_used || []).join(', ');
        });
    }

    // Clear and populate projects
    document.getElementById('projectsList').innerHTML = '';
    if (data.projects && Array.isArray(data.projects)) {
        data.projects.forEach((proj, index) => {
            addProject();
            const section = document.querySelector(`[data-project-index="${index}"]`);
            section.querySelector('[data-project-title]').value = proj.title || '';
            section.querySelector('[data-project-description]').value = proj.description || '';
            section.querySelector('[data-project-technologies]').value = (proj.technologies || []).join(', ');
            section.querySelector('[data-project-duration]').value = proj.duration || '';
            section.querySelector('[data-project-link]').value = proj.link || '';
            section.querySelector('[data-project-highlights]').value = (proj.highlights || []).join('\n');
        });
    }

    // Clear and populate skills
    document.getElementById('skillsList').innerHTML = '';
    if (data.skills && Array.isArray(data.skills)) {
        data.skills.forEach((skill, index) => {
            addSkillCategory();
            const section = document.querySelector(`[data-skills-index="${index}"]`);
            section.querySelector('[data-skills-category]').value = skill.category || '';
            section.querySelector('[data-skills-list]').value = (skill.skills || []).join(', ');
        });
    }

    // Clear and populate certifications
    document.getElementById('certificationsList').innerHTML = '';
    if (data.certifications && Array.isArray(data.certifications)) {
        data.certifications.forEach((cert, index) => {
            addCertification();
            const section = document.querySelector(`[data-cert-index="${index}"]`);
            section.querySelector('[data-cert-name]').value = cert.name || '';
            section.querySelector('[data-cert-organization]').value = cert.issuing_organization || '';
            section.querySelector('[data-cert-issue-date]').value = cert.issue_date || '';
            section.querySelector('[data-cert-expiry-date]').value = cert.expiration_date || '';
            section.querySelector('[data-cert-credential-id]').value = cert.credential_id || '';
        });
    }
}

// =============================================
// Notifications
// =============================================

function showNotification(message, type = 'info', duration = 3000) {
    const notification = document.getElementById('notification');
    notification.textContent = message;
    notification.className = `notification show ${type}`;

    if (duration > 0) {
        setTimeout(() => {
            notification.classList.remove('show');
        }, duration);
    }
}

// =============================================
// Utility Functions
// =============================================

function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}
