# Resume Builder Agent - Complete Documentation

## Overview

The Resume Builder Agent is an intelligent system that generates professional resumes for both fresher and experienced IT professionals. It accepts structured data in JSON format and produces beautifully formatted resumes in multiple formats.

### Key Features

✓ **Dual-template System**: Optimized layouts for freshers vs experienced professionals
✓ **Multiple Output Formats**: HTML, Markdown, JSON, Plain Text
✓ **Smart Content Prioritization**: Automatically highlights relevant sections based on experience level
✓ **Validation System**: Ensures data quality before resume generation
✓ **Easy Integration**: Simple Python API and command-line interface
✓ **Production Ready**: Type-safe with comprehensive error handling

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                  Resume Builder Agent                   │
│                    (resume_agent.py)                    │
├─────────────────────────────────────────────────────────┤
│  • JSON Input Processing                                │
│  • Data Validation                                      │
│  • Resume Generation Pipeline                          │
│  • Multi-format Output Support                         │
└────────────────┬────────────────────────────────────────┘
                 │
        ┌────────┴────────┐
        ▼                 ▼
┌───────────────┐  ┌──────────────────┐
│Data Models    │  │Resume Generator  │
│(data_models)  │  │(resume_generator)│
└───────────────┘  └──────────────────┘
        │                 │
        └────────┬────────┘
                 ▼
        ┌──────────────────┐
        │ Output Templates │
        ├──────────────────┤
        │ • Fresher Layout │
        │ • Experienced    │
        │   Layout         │
        └──────────────────┘
```

---

## Components

### 1. **data_models.py** - Data Structure Definitions

Defines the schema for resume information:

- `ContactInfo`: Name, email, phone, location, social links
- `Education`: Degree, institution, CGPA, achievements
- `Experience`: Company, position, responsibilities, achievements
- `Project`: Title, description, technologies, highlights
- `Skill`: Categorized technical skills
- `Certification`: Certifications and courses
- `ResumerData`: Main data model combining all above
- `ProfessionLevel`: Enum for fresher/junior/mid/senior

### 2. **resume_generator.py** - Template Engine

Implements resume generation logic:

- `ResumeTemplate`: Base class for resume templates
- `FresherResumeTemplate`: Optimized for entry-level professionals
  - Emphasizes education, projects, and certifications
  - Less focus on work experience
  - Clean, modern design
  
- `ExperiencedResumeTemplate`: Optimized for experienced professionals
  - Emphasizes work experience and achievements
  - Technical skills prominently displayed
  - Professional, corporate design

- `ResumeBuilder`: Factory class that creates appropriate template
- `ResumeFormat`: Enum for output formats (HTML, Markdown, JSON, Text)

### 3. **resume_agent.py** - Main Orchestration

Handles the complete pipeline:

- `ResumeBuilderAgent`: Main agent class
  - `load_from_json_file()`: Load resume data from JSON
  - `build_from_json()`: Parse JSON to data models
  - `generate_resume()`: Create resume in specified formats
  - `build_complete_resume()`: End-to-end pipeline
  - `validate_json_input()`: Validate input data
  - CLI support for command-line usage

---

## JSON Input Schema

The agent accepts JSON files with the following structure:

```json
{
  "contact_info": {
    "name": "string (required)",
    "email": "string (required)",
    "phone": "string (required)",
    "location": "string (required)",
    "linkedin": "string (optional)",
    "github": "string (optional)",
    "portfolio": "string (optional)"
  },
  "professional_level": "fresher|junior|mid-level|senior (default: fresher)",
  "summary": "string (optional) - Professional/Career summary",
  "education": [
    {
      "degree": "string (e.g., B.Tech, M.Tech)",
      "institution": "string",
      "field": "string (e.g., Computer Science)",
      "graduation_year": "integer",
      "cgpa": "float (optional)",
      "achievements": ["array of strings (optional)"]
    }
  ],
  "experience": [
    {
      "company": "string",
      "position": "string",
      "location": "string",
      "start_date": "YYYY-MM or YYYY",
      "end_date": "YYYY-MM, YYYY, or 'Present'",
      "responsibilities": ["array of strings (required)"],
      "technologies_used": ["array of strings (optional)"],
      "achievements": ["array of strings (optional)"]
    }
  ],
  "projects": [
    {
      "title": "string",
      "description": "string",
      "technologies": ["array of strings"],
      "duration": "string (optional)",
      "link": "string (optional)",
      "highlights": ["array of strings (optional)"]
    }
  ],
  "skills": [
    {
      "category": "string (e.g., Programming Languages)",
      "skills": ["array of strings"]
    }
  ],
  "certifications": [
    {
      "name": "string",
      "issuing_organization": "string",
      "issue_date": "YYYY-MM",
      "expiration_date": "YYYY-MM (optional)",
      "credential_id": "string (optional)"
    }
  ],
  "languages": ["array of strings (optional)"],
  "additional_info": "string (optional)"
}
```

---

## Usage

### Method 1: Python API (Recommended for Integration)

```python
from resume_agent import ResumeBuilderAgent
from resume_generator import ResumeFormat

# Initialize agent
agent = ResumeBuilderAgent(output_dir="./output")

# Load resume data from JSON
resume_data = agent.load_from_json_file("resume_data.json")

# Generate in multiple formats
result = agent.generate_resume(
    resume_data,
    output_formats=[
        ResumeFormat.HTML,
        ResumeFormat.MARKDOWN,
        ResumeFormat.JSON
    ],
    filename_prefix="my_resume"
)

# Print results
for fmt, filepath in result.items():
    print(f"{fmt}: {filepath}")
```

### Method 2: Complete Pipeline

```python
from resume_agent import ResumeBuilderAgent

agent = ResumeBuilderAgent()

# Load, validate, and generate in one call
files = agent.build_complete_resume(
    json_filepath="resume_data.json",
    output_dir="./output",
    output_formats=["html", "markdown"],
    filename_prefix="resume"
)
```

### Method 3: Command Line

```bash
# Basic usage
python resume_agent.py resume_data.json

# With custom output directory
python resume_agent.py resume_data.json ./output

# With specific formats
python resume_agent.py resume_data.json ./output html,markdown,json

# Available formats: html, markdown, json, text
```

---

## Examples

### Example 1: Build Fresher Resume

```python
from resume_agent import ResumeBuilderAgent
from resume_generator import ResumeFormat

agent = ResumeBuilderAgent(output_dir="./output")

# Use provided sample
resume_data = agent.load_from_json_file("sample_fresher_resume.json")

# Generate HTML resume
result = agent.generate_resume(
    resume_data,
    output_formats=[ResumeFormat.HTML],
    filename_prefix="priya_sharma"
)

print(f"Resume generated: {result['html']}")
```

### Example 2: Build Experienced Professional Resume

```python
from resume_agent import ResumeBuilderAgent
from resume_generator import ResumeFormat

agent = ResumeBuilderAgent(output_dir="./output")

# Use provided sample
resume_data = agent.load_from_json_file("sample_experienced_resume.json")

# Generate all formats
result = agent.generate_resume(
    resume_data,
    output_formats=[
        ResumeFormat.HTML,
        ResumeFormat.MARKDOWN,
        ResumeFormat.JSON,
        ResumeFormat.TEXT
    ],
    filename_prefix="rajesh_singh"
)
```

### Example 3: Direct JSON to Resume

```python
import json
from resume_agent import ResumeBuilderAgent
from resume_generator import ResumeFormat

agent = ResumeBuilderAgent(output_dir="./output")

# Build from dictionary
with open("resume_data.json") as f:
    json_data = json.load(f)

resume_data = agent.build_from_json(json_data)
result = agent.generate_resume(resume_data)
```

---

## Template Differences

### Fresher Template Characteristics

```
┌─────────────────────────────┐
│  HEADER (Contact Info)      │
├─────────────────────────────┤
│  Professional Summary       │ ← Brief intro
├─────────────────────────────┤
│  EDUCATION (Primary Focus)  │ ← Emphasized
│  - Degree, Institution      │
│  - CGPA                     │
│  - Achievements             │
├─────────────────────────────┤
│  PROJECTS (Secondary Focus) │ ← Class/personal projects
│  - Title                    │
│  - Technologies             │
│  - Highlights               │
├─────────────────────────────┤
│  SKILLS (Important)         │ ← Organized by category
├─────────────────────────────┤
│  CERTIFICATIONS             │ ← Courses and certs
└─────────────────────────────┘
```

### Experienced Template Characteristics

```
┌─────────────────────────────┐
│  HEADER (Contact Info)      │
├─────────────────────────────┤
│  Professional Summary       │ ← Detailed overview
├─────────────────────────────┤
│  EXPERIENCE (Primary Focus) │ ← Emphasized with details
│  - Company, Position        │
│  - Duration                 │
│  - Responsibilities         │
│  - Achievements             │
│  - Technologies             │
├─────────────────────────────┤
│  TECHNICAL SKILLS           │ ← Categorized, detailed
├─────────────────────────────┤
│  PROJECTS (Notable Only)    │ ← Key projects only
├─────────────────────────────┤
│  EDUCATION (Brief)          │ ← Listed briefly
├─────────────────────────────┤
│  CERTIFICATIONS             │
└─────────────────────────────┘
```

---

## Validation Rules

The agent validates input data with the following rules:

1. **Contact Information** (Required):
   - name, email, phone, location must all be provided

2. **Professional History** (At least one required):
   - At least one education OR experience entry must exist

3. **Data Types**:
   - Dates should be in YYYY-MM or YYYY format
   - CGPA should be float
   - Graduation year should be integer

4. **Professional Level**:
   - Valid values: "fresher", "junior", "mid-level", "senior"
   - Defaults to "fresher" if invalid

---

## Output Formats

### HTML Format
- Responsive, mobile-friendly design
- Professional styling with CSS
- Ready to print or share digitally
- Optimized for ATS (Applicant Tracking Systems)

### Markdown Format
- Simple, portable format
- Easy to version control with Git
- Can be converted to PDF using tools like Pandoc
- Good for GitHub profiles

### JSON Format
- Machine-readable format
- Ideal for data interchange
- Can be further processed or transformed
- Used for API integrations

### Text Format
- Plain text, universal compatibility
- Easy to copy-paste
- Good for emails and forms
- No formatting overhead

---

## Best Practices

### For Freshers

1. **Emphasize Education**
   - Include CGPA if 7.5 or above
   - List relevant achievements
   - Mention scholarships or honors

2. **Showcase Projects**
   - Include class projects and personal projects
   - Describe technical stack
   - Add GitHub links where applicable

3. **Include Certifications**
   - Online courses and certifications
   - Relevant workshops
   - Technical certifications

4. **Keep it Concise**
   - 1 page resume is ideal
   - Avoid irrelevant information

### For Experienced Professionals

1. **Focus on Impact**
   - Use metrics (reduced cost by 40%, served 1M users)
   - Highlight business value
   - Show career progression

2. **Technical Depth**
   - List specific technologies used
   - Mention architecture and design patterns
   - Include performance improvements

3. **Leadership & Mentoring**
   - Team management experience
   - Mentoring and training
   - Process improvements

4. **Keep it Relevant**
   - 1-2 pages (max 2)
   - Focus on last 10 years
   - Include most recent experiences first

---

## Advanced Usage

### Custom Professional Level Detection

The agent automatically detects experience level based on provided data, but you can manually set it:

```python
json_data["professional_level"] = "senior"  # Force specific level
```

### Batch Processing

```python
from pathlib import Path
from resume_agent import ResumeBuilderAgent

agent = ResumeBuilderAgent(output_dir="./resumes")

# Process multiple resume files
resume_files = Path("./resumes_input").glob("*.json")

for resume_file in resume_files:
    files = agent.build_complete_resume(
        str(resume_file),
        output_formats=["html", "markdown"]
    )
    print(f"Processed: {resume_file.name}")
```

### Custom Validation

```python
from resume_agent import ResumeBuilderAgent

agent = ResumeBuilderAgent()

# Validate before generating
with open("resume_data.json") as f:
    json_data = json.load(f)

is_valid, errors = agent.validate_json_input(json_data)

if not is_valid:
    for error in errors:
        print(f"❌ {error}")
else:
    print("✓ Resume data is valid")
    resume_data = agent.build_from_json(json_data)
```

---

## Troubleshooting

### Issue: "FileNotFoundError"
**Solution**: Ensure the input JSON file path is correct and file exists.

```bash
ls -la resume_data.json  # Check file exists
```

### Issue: "Invalid JSON"
**Solution**: Validate JSON syntax using a JSON validator.

```bash
python -m json.tool resume_data.json  # Validate JSON
```

### Issue: "Invalid professional_level"
**Solution**: Use valid level: "fresher", "junior", "mid-level", or "senior"

### Issue: Empty resume sections
**Solution**: Ensure you have populated the corresponding JSON array. Sections are only shown if they have data.

---

## File Structure

```
Resume Agent/
├── data_models.py                 # Data model definitions
├── resume_generator.py             # Template engine
├── resume_agent.py                 # Main agent & CLI
├── sample_fresher_resume.json      # Fresher example
├── sample_experienced_resume.json  # Experienced example
├── README.md                       # This documentation
└── output/                         # Generated resumes
    ├── resume.html
    ├── resume.md
    ├── resume.json
    └── resume.txt
```

---

## Future Enhancements

Potential features for future versions:

- [ ] PDF export support
- [ ] ATS optimization checker
- [ ] Resume scoring and recommendations
- [ ] Multiple resume variants (different versions for different roles)
- [ ] Cover letter generation
- [ ] Integration with LinkedIn API
- [ ] Web UI for easy input
- [ ] Template customization
- [ ] Multilingual support

---

## Support & Contributing

For issues, questions, or contributions, please refer to the project documentation.

**Last Updated**: January 2024
**Version**: 1.0.0
