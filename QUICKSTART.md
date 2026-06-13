# Resume Builder Agent - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Prepare Your Data

Create a JSON file with your resume information. Use `sample_fresher_resume.json` or `sample_experienced_resume.json` as a template.

```json
{
  "contact_info": {
    "name": "Your Name",
    "email": "your.email@example.com",
    "phone": "+91-XXXXXXXXXX",
    "location": "City, Country",
    "linkedin": "https://linkedin.com/in/yourprofile",
    "github": "https://github.com/yourprofile"
  },
  "professional_level": "fresher",
  "education": [
    {
      "degree": "B.Tech",
      "institution": "Your University",
      "field": "Computer Science",
      "graduation_year": 2024,
      "cgpa": 8.5
    }
  ],
  "skills": [
    {
      "category": "Programming Languages",
      "skills": ["JavaScript", "Python", "Java"]
    }
  ]
}
```

### Step 2: Run the Agent

**Option A: Using Command Line**

```bash
python resume_agent.py your_resume.json ./output html,markdown
```

**Option B: Using Python Script**

```python
from resume_agent import ResumeBuilderAgent
from resume_generator import ResumeFormat

agent = ResumeBuilderAgent(output_dir="./output")
result = agent.build_complete_resume(
    "your_resume.json",
    output_formats=["html", "markdown"]
)

print("Generated files:")
for fmt, path in result.items():
    print(f"  {fmt}: {path}")
```

### Step 3: View Your Resume

Open the generated files in your output directory:
- `resume.html` - View in web browser
- `resume.md` - View in text editor
- `resume.json` - For data processing
- `resume.txt` - Plain text version

---

## 📋 Quick Reference

### Professional Levels

| Level | Use For | Focus Areas |
|-------|---------|------------|
| **fresher** | Recent graduates, entry-level | Education, Projects, Skills |
| **junior** | 1-3 years experience | Projects, Skills, Some experience |
| **mid-level** | 3-7 years experience | Experience, Skills, Certifications |
| **senior** | 7+ years experience | Experience, Leadership, Achievements |

### Supported Formats

- `html` - Professional, printable, ATS-friendly
- `markdown` - Portable, version-control friendly  
- `json` - Machine-readable, API integration
- `text` - Universal plain text format

### Important Fields

**Always required:**
- `contact_info.name`
- `contact_info.email`
- `contact_info.phone`
- `contact_info.location`
- At least one `education` or `experience` entry

**Highly recommended:**
- `professional_level` (helps optimize layout)
- `summary` (1-2 line professional overview)
- `skills` (organized by category)

### Tips for Best Results

#### For Freshers
```json
{
  "professional_level": "fresher",
  "summary": "Recent graduate passionate about...",
  "education": [
    {
      "cgpa": 8.5,
      "achievements": ["Merit scholarship", "Coding club lead"]
    }
  ],
  "projects": [
    {
      "highlights": ["Handled 500+ concurrent users", "99.9% uptime"]
    }
  ]
}
```

#### For Experienced
```json
{
  "professional_level": "senior",
  "summary": "Senior engineer with 8+ years...",
  "experience": [
    {
      "achievements": ["Led team of 8", "Reduced costs by 40%"]
    }
  ],
  "skills": [
    {
      "category": "Architecture & Design",
      "skills": ["Microservices", "System Design"]
    }
  ]
}
```

---

## ✅ Validation Checklist

Before generating, ensure:

- [ ] Contact information is complete
- [ ] Professional level matches your experience
- [ ] Education or experience section is populated
- [ ] Skills are organized by category
- [ ] Dates are in YYYY-MM or YYYY format
- [ ] No special characters in JSON strings (except allowed ones)
- [ ] JSON syntax is valid

### Validate Your JSON

```bash
python -m json.tool your_resume.json > /dev/null && echo "✓ Valid JSON"
```

---

## 🎨 Customization

### Modify the Agent Behavior

```python
from resume_agent import ResumeBuilderAgent
from resume_generator import ResumeFormat
import json

agent = ResumeBuilderAgent(output_dir="./custom_output")

# Load and customize
with open("resume_data.json") as f:
    json_data = json.load(f)

# Force a specific layout
json_data["professional_level"] = "senior"

# Generate
resume_data = agent.build_from_json(json_data)
result = agent.generate_resume(
    resume_data,
    output_formats=[ResumeFormat.HTML, ResumeFormat.MARKDOWN],
    filename_prefix="custom_resume"
)
```

---

## 🔧 Python API Examples

### Example 1: Generate Single Format

```python
from resume_agent import ResumeBuilderAgent
from resume_generator import ResumeFormat

agent = ResumeBuilderAgent(output_dir="./output")
resume_data = agent.load_from_json_file("resume.json")

# Generate only HTML
result = agent.generate_resume(
    resume_data,
    output_formats=[ResumeFormat.HTML],
    filename_prefix="my_resume"
)
```

### Example 2: Batch Process Multiple Resumes

```python
from pathlib import Path
from resume_agent import ResumeBuilderAgent
from resume_generator import ResumeFormat

agent = ResumeBuilderAgent(output_dir="./batch_output")

# Process all JSON files in directory
input_dir = Path("./resumes_input")
for json_file in input_dir.glob("*.json"):
    try:
        result = agent.build_complete_resume(
            str(json_file),
            output_formats=[ResumeFormat.HTML, ResumeFormat.MARKDOWN]
        )
        print(f"✓ {json_file.name}")
    except Exception as e:
        print(f"✗ {json_file.name}: {str(e)}")
```

### Example 3: Validate Before Generating

```python
from resume_agent import ResumeBuilderAgent
import json

agent = ResumeBuilderAgent()

with open("resume.json") as f:
    json_data = json.load(f)

# Validate
is_valid, errors = agent.validate_json_input(json_data)

if is_valid:
    resume_data = agent.build_from_json(json_data)
    result = agent.generate_resume(resume_data)
    print("✓ Resume generated successfully")
else:
    print("❌ Validation errors:")
    for error in errors:
        print(f"  - {error}")
```

### Example 4: All Formats at Once

```python
from resume_agent import ResumeBuilderAgent
from resume_generator import ResumeFormat

agent = ResumeBuilderAgent(output_dir="./output")
resume_data = agent.load_from_json_file("resume.json")

# Generate all formats
result = agent.generate_resume(
    resume_data,
    output_formats=[
        ResumeFormat.HTML,
        ResumeFormat.MARKDOWN,
        ResumeFormat.JSON,
        ResumeFormat.TEXT
    ],
    filename_prefix="resume_complete"
)

print("Generated files:")
for format_type, filepath in result.items():
    print(f"  {format_type.upper()}: {filepath}")
```

---

## 📝 JSON Template Reference

### Minimal Resume (Fresher)

```json
{
  "contact_info": {
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+91-9876543210",
    "location": "Bangalore"
  },
  "professional_level": "fresher",
  "education": [
    {
      "degree": "B.Tech",
      "institution": "IIT Delhi",
      "field": "Computer Science",
      "graduation_year": 2024
    }
  ],
  "skills": [
    {
      "category": "Programming Languages",
      "skills": ["JavaScript", "Python"]
    }
  ]
}
```

### Complete Resume (Experienced)

```json
{
  "contact_info": {
    "name": "Jane Smith",
    "email": "jane@example.com",
    "phone": "+91-9876543210",
    "location": "Bangalore",
    "linkedin": "https://linkedin.com/in/janesmith",
    "github": "https://github.com/janesmith",
    "portfolio": "https://janesmith.dev"
  },
  "professional_level": "senior",
  "summary": "Senior Software Engineer with 8+ years of experience...",
  "experience": [
    {
      "company": "Tech Corp",
      "position": "Senior Engineer",
      "location": "Bangalore",
      "start_date": "2022-01",
      "end_date": "Present",
      "responsibilities": [
        "Led team of 5 engineers",
        "Architected microservices"
      ],
      "technologies_used": ["Node.js", "Kubernetes"],
      "achievements": [
        "Reduced deployment time by 60%"
      ]
    }
  ],
  "skills": [
    {
      "category": "Programming Languages",
      "skills": ["JavaScript", "Python", "Go"]
    },
    {
      "category": "Architecture",
      "skills": ["Microservices", "System Design"]
    }
  ]
}
```

---

## 🎯 Common Scenarios

### Scenario 1: Fresher with Projects

A recent graduate should emphasize:
```json
{
  "professional_level": "fresher",
  "summary": "Brief overview",
  "education": [{...}],
  "projects": [
    {
      "title": "E-commerce Platform",
      "description": "Built full-stack app",
      "technologies": ["React", "Node.js"],
      "highlights": ["1000 daily users", "99.9% uptime"]
    }
  ],
  "certifications": [{...}]
}
```

### Scenario 2: Switching Roles

An experienced professional changing fields:
```json
{
  "professional_level": "mid-level",
  "summary": "Transitioning to...",
  "experience": [
    {
      "achievements": ["Relevant to new role"]
    }
  ],
  "skills": [
    {
      "category": "New Tech Stack",
      "skills": ["..."]
    }
  ]
}
```

### Scenario 3: Freelancer/Consultant

```json
{
  "professional_level": "senior",
  "projects": [
    {
      "title": "Project 1",
      "link": "https://github.com/...",
      "highlights": ["Metrics and impact"]
    }
  ],
  "portfolio": "https://yourportfolio.com"
}
```

---

## 📞 Getting Help

**Check documentation:**
- See [README.md](README.md) for complete documentation
- Review sample JSON files: `sample_fresher_resume.json`, `sample_experienced_resume.json`

**Common issues:**
1. JSON parsing error → Validate JSON syntax
2. Missing output → Check output directory exists
3. Empty sections → Ensure data is populated in JSON

---

## 🎉 Next Steps

1. ✅ Create your resume JSON file
2. ✅ Run the agent
3. ✅ View generated HTML resume
4. ✅ Customize as needed
5. ✅ Use in job applications

---

**Happy Resume Building! 🚀**
