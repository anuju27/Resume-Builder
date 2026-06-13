# API Reference - Resume Builder Agent

Complete API documentation for the Resume Builder Agent system.

---

## Table of Contents

1. [Data Models](#data-models)
2. [Resume Generator](#resume-generator)
3. [Resume Agent](#resume-agent)
4. [Enums](#enums)
5. [Examples](#examples)

---

## Data Models

Module: `data_models.py`

### ContactInfo

Represents contact information.

```python
@dataclass
class ContactInfo:
    name: str                          # Person's full name (required)
    email: str                         # Email address (required)
    phone: str                         # Phone number (required)
    location: str                      # Location (city, country) (required)
    linkedin: Optional[str] = None     # LinkedIn URL (optional)
    github: Optional[str] = None       # GitHub URL (optional)
    portfolio: Optional[str] = None    # Portfolio website URL (optional)
```

**Example:**
```python
contact = ContactInfo(
    name="John Doe",
    email="john@example.com",
    phone="+91-9876543210",
    location="Bangalore, India",
    linkedin="https://linkedin.com/in/johndoe",
    github="https://github.com/johndoe"
)
```

---

### Education

Represents an educational qualification.

```python
@dataclass
class Education:
    degree: str                           # Degree name (e.g., B.Tech, M.Tech)
    institution: str                      # University/College name
    field: str                            # Field of study (e.g., Computer Science)
    graduation_year: int                  # Year of graduation (YYYY format)
    cgpa: Optional[float] = None          # GPA/CGPA (0-10 scale)
    achievements: Optional[List[str]] = None  # List of achievements
```

**Example:**
```python
education = Education(
    degree="B.Tech",
    institution="Indian Institute of Technology",
    field="Computer Science",
    graduation_year=2024,
    cgpa=8.5,
    achievements=[
        "Merit scholarship",
        "Programming club lead"
    ]
)
```

---

### Experience

Represents work experience.

```python
@dataclass
class Experience:
    company: str                               # Company name
    position: str                             # Job title
    location: str                             # Company location
    start_date: str                           # Start date (YYYY-MM or YYYY format)
    end_date: str                             # End date (YYYY-MM, YYYY, or "Present")
    responsibilities: List[str]               # List of responsibilities
    technologies_used: Optional[List[str]] = None  # Technologies used
    achievements: Optional[List[str]] = None  # Key achievements
```

**Example:**
```python
experience = Experience(
    company="Tech Corp",
    position="Full Stack Developer",
    location="Bangalore",
    start_date="2022-01",
    end_date="Present",
    responsibilities=[
        "Developed RESTful APIs",
        "Implemented authentication system",
        "Optimized database queries"
    ],
    technologies_used=["Node.js", "React", "MongoDB"],
    achievements=[
        "Reduced API response time by 40%",
        "Handled 10M+ daily requests"
    ]
)
```

---

### Project

Represents a project.

```python
@dataclass
class Project:
    title: str                           # Project name
    description: str                     # Project description
    technologies: List[str]              # Technologies used
    duration: Optional[str] = None       # Project duration (optional)
    link: Optional[str] = None           # Project URL/GitHub link (optional)
    highlights: Optional[List[str]] = None  # Key highlights/outcomes
```

**Example:**
```python
project = Project(
    title="E-commerce Platform",
    description="Full-stack e-commerce application with payment integration",
    technologies=["React", "Node.js", "MongoDB", "Stripe"],
    duration="4 months",
    link="https://github.com/user/ecommerce",
    highlights=[
        "Served 500+ daily active users",
        "99.9% uptime",
        "Integrated Stripe payment gateway"
    ]
)
```

---

### Skill

Represents a skill category.

```python
@dataclass
class Skill:
    category: str           # Skill category (e.g., "Programming Languages")
    skills: List[str]       # List of skills in this category
```

**Example:**
```python
skill = Skill(
    category="Programming Languages",
    skills=["JavaScript", "Python", "Java", "SQL"]
)
```

---

### Certification

Represents a certification or course.

```python
@dataclass
class Certification:
    name: str                            # Certification name
    issuing_organization: str            # Issuing organization
    issue_date: str                      # Issue date (YYYY-MM format)
    expiration_date: Optional[str] = None    # Expiration date (optional)
    credential_id: Optional[str] = None     # Credential ID (optional)
```

**Example:**
```python
cert = Certification(
    name="AWS Certified Solutions Architect",
    issuing_organization="Amazon Web Services",
    issue_date="2023-05",
    expiration_date="2025-05",
    credential_id="ABC123XYZ"
)
```

---

### ResumerData

Main composite data model containing all resume information.

```python
@dataclass
class ResumerData:
    contact_info: ContactInfo                      # Contact information (required)
    professional_level: ProfessionLevel            # Experience level
    summary: Optional[str] = None                  # Professional summary
    education: List[Education] = field(default_factory=list)
    experience: List[Experience] = field(default_factory=list)
    projects: List[Project] = field(default_factory=list)
    skills: List[Skill] = field(default_factory=list)
    certifications: List[Certification] = field(default_factory=list)
    languages: Optional[List[str]] = None          # Languages spoken
    additional_info: Optional[str] = None          # Additional info

    def is_fresher(self) -> bool:
        """Check if profile is for a fresher"""
        return self.professional_level == ProfessionLevel.FRESHER
    
    def years_of_experience(self) -> int:
        """Calculate total years of experience"""
        return len(self.experience)
```

---

## Resume Generator

Module: `resume_generator.py`

### ResumeTemplate (Abstract Base Class)

Base class for resume templates.

```python
class ResumeTemplate:
    def __init__(self, data: ResumerData)
    
    def generate(self, format: ResumeFormat = ResumeFormat.HTML) -> str
        """Generate resume in specified format"""
    
    def _generate_html(self) -> str
        """Generate HTML resume (abstract)"""
    
    def _generate_markdown(self) -> str
        """Generate Markdown resume (abstract)"""
    
    def _generate_json(self) -> str
        """Generate JSON resume (abstract)"""
    
    def _generate_text(self) -> str
        """Generate plain text resume (abstract)"""
```

---

### FresherResumeTemplate

Optimized template for freshers/entry-level professionals.

```python
class FresherResumeTemplate(ResumeTemplate):
    def _generate_html(self) -> str
        """Generate HTML with fresher-focused layout"""
    
    def _generate_markdown(self) -> str
        """Generate Markdown format"""
    
    def _generate_json(self) -> str
        """Generate JSON format"""
    
    def _generate_text(self) -> str
        """Generate plain text format"""
```

**Features:**
- Emphasizes education and projects
- Clean, modern design
- Skill categories highlighted
- Certifications included

---

### ExperiencedResumeTemplate

Optimized template for experienced professionals (3+ years).

```python
class ExperiencedResumeTemplate(ResumeTemplate):
    def _generate_html(self) -> str
        """Generate HTML with experience-focused layout"""
    
    def _generate_markdown(self) -> str
        """Generate Markdown format"""
    
    def _generate_json(self) -> str
        """Generate JSON format"""
    
    def _generate_text(self) -> str
        """Generate plain text format"""
```

**Features:**
- Emphasizes work experience and achievements
- Professional corporate design
- Technical skills categorized
- Projects section for notable work

---

### ResumeBuilder

Factory class for creating appropriate resume templates.

```python
class ResumeBuilder:
    @staticmethod
    def build(
        data: ResumerData,
        output_format: ResumeFormat = ResumeFormat.HTML
    ) -> str:
        """
        Build resume based on professional level
        
        Args:
            data: ResumerData object
            output_format: Output format (default: HTML)
        
        Returns:
            Generated resume string
        
        Example:
            >>> resume = ResumeBuilder.build(data, ResumeFormat.HTML)
        """
```

---

## Resume Agent

Module: `resume_agent.py`

### ResumeBuilderAgent

Main orchestration class for resume generation.

```python
class ResumeBuilderAgent:
    def __init__(self, output_dir: str = "output"):
        """
        Initialize the agent
        
        Args:
            output_dir: Directory to save generated resumes (default: "output")
        """
```

#### Methods

##### load_from_json_file()

Load resume data from a JSON file.

```python
def load_from_json_file(self, filepath: str) -> ResumerData:
    """
    Load resume data from JSON file
    
    Args:
        filepath: Path to JSON file
    
    Returns:
        ResumerData object
    
    Raises:
        FileNotFoundError: If file doesn't exist
        JSONDecodeError: If JSON is invalid
    
    Example:
        >>> agent = ResumeBuilderAgent()
        >>> data = agent.load_from_json_file("resume.json")
    """
```

---

##### build_from_json()

Build ResumerData from a dictionary.

```python
def build_from_json(self, json_data: Dict[str, Any]) -> ResumerData:
    """
    Build ResumerData object from JSON dictionary
    
    Args:
        json_data: Dictionary containing resume information
    
    Returns:
        ResumerData object
    
    Example:
        >>> data = agent.build_from_json({
        ...     "contact_info": {...},
        ...     "professional_level": "fresher",
        ...     ...
        ... })
    """
```

---

##### generate_resume()

Generate resume in specified formats.

```python
def generate_resume(
    self,
    resume_data: ResumerData,
    output_formats: list = None,
    filename_prefix: str = "resume"
) -> Dict[str, str]:
    """
    Generate resume in specified formats
    
    Args:
        resume_data: ResumerData object
        output_formats: List of ResumeFormat (default: [HTML, MARKDOWN])
        filename_prefix: Prefix for output files (default: "resume")
    
    Returns:
        Dictionary mapping format to file path
    
    Example:
        >>> result = agent.generate_resume(
        ...     data,
        ...     output_formats=[ResumeFormat.HTML, ResumeFormat.MARKDOWN],
        ...     filename_prefix="my_resume"
        ... )
        >>> print(result)
        {'html': './output/my_resume.html', 'markdown': './output/my_resume.md'}
    """
```

---

##### build_complete_resume()

Complete pipeline: Load → Parse → Generate.

```python
def build_complete_resume(
    self,
    json_filepath: str,
    output_dir: str = None,
    output_formats: list = None,
    filename_prefix: str = "resume"
) -> Dict[str, str]:
    """
    Complete pipeline: Load JSON → Parse → Generate Resume
    
    Args:
        json_filepath: Path to input JSON file
        output_dir: Directory to save resumes (optional)
        output_formats: List of formats to generate (optional)
        filename_prefix: Prefix for output files (default: "resume")
    
    Returns:
        Dictionary with generated file paths
    
    Example:
        >>> agent = ResumeBuilderAgent()
        >>> files = agent.build_complete_resume(
        ...     "resume.json",
        ...     output_dir="./output",
        ...     output_formats=["html", "markdown"]
        ... )
    """
```

---

##### validate_json_input()

Validate JSON input for required fields.

```python
def validate_json_input(
    self,
    json_data: Dict[str, Any]
) -> Tuple[bool, List[str]]:
    """
    Validate JSON input for required fields
    
    Args:
        json_data: Dictionary to validate
    
    Returns:
        (is_valid, error_messages)
    
    Validation Rules:
        - contact_info.name (required)
        - contact_info.email (required)
        - contact_info.phone (required)
        - contact_info.location (required)
        - At least one education OR experience entry
    
    Example:
        >>> is_valid, errors = agent.validate_json_input(json_data)
        >>> if not is_valid:
        ...     for error in errors:
        ...         print(f"Error: {error}")
    """
```

---

## Enums

### ProfessionLevel

Professional experience level enumeration.

```python
class ProfessionLevel(Enum):
    FRESHER = "fresher"         # Recent graduate, 0 years experience
    JUNIOR = "junior"           # 1-3 years experience
    MID = "mid-level"           # 3-7 years experience
    SENIOR = "senior"           # 7+ years experience
```

---

### ResumeFormat

Resume output format enumeration.

```python
class ResumeFormat(Enum):
    HTML = "html"               # HTML format with CSS styling
    MARKDOWN = "markdown"       # Markdown format (portable)
    JSON = "json"               # JSON format (machine-readable)
    TEXT = "text"               # Plain text format
```

---

## Examples

### Example 1: Basic Usage

```python
from resume_agent import ResumeBuilderAgent

# Initialize agent
agent = ResumeBuilderAgent(output_dir="./output")

# Load resume data from JSON file
resume_data = agent.load_from_json_file("resume_data.json")

# Generate resume
result = agent.generate_resume(resume_data)

# Generated files
for fmt, filepath in result.items():
    print(f"{fmt}: {filepath}")
```

### Example 2: Complete Pipeline

```python
from resume_agent import ResumeBuilderAgent

agent = ResumeBuilderAgent()

# Single call for complete process
files = agent.build_complete_resume(
    json_filepath="resume_data.json",
    output_dir="./output",
    output_formats=["html", "markdown", "json"],
    filename_prefix="my_resume"
)
```

### Example 3: With Validation

```python
from resume_agent import ResumeBuilderAgent
import json

agent = ResumeBuilderAgent()

# Load and validate
with open("resume_data.json") as f:
    json_data = json.load(f)

is_valid, errors = agent.validate_json_input(json_data)

if is_valid:
    resume_data = agent.build_from_json(json_data)
    result = agent.generate_resume(resume_data)
    print("✓ Resume generated successfully")
else:
    print("✗ Validation errors:")
    for error in errors:
        print(f"  - {error}")
```

### Example 4: Batch Processing

```python
from pathlib import Path
from resume_agent import ResumeBuilderAgent

agent = ResumeBuilderAgent(output_dir="./batch_output")

# Process all JSON files in directory
for json_file in Path("./resumes_input").glob("*.json"):
    try:
        result = agent.build_complete_resume(
            str(json_file),
            output_formats=["html", "markdown"]
        )
        print(f"✓ {json_file.name}")
    except Exception as e:
        print(f"✗ {json_file.name}: {str(e)}")
```

### Example 5: Custom Format Selection

```python
from resume_agent import ResumeBuilderAgent
from resume_generator import ResumeFormat

agent = ResumeBuilderAgent()
resume_data = agent.load_from_json_file("resume.json")

# Generate only HTML
result = agent.generate_resume(
    resume_data,
    output_formats=[ResumeFormat.HTML],
    filename_prefix="resume"
)

html_file = result[ResumeFormat.HTML.value]
print(f"Generated: {html_file}")
```

---

## CLI Usage

Run from command line:

```bash
# Basic usage (generates HTML and Markdown by default)
python resume_agent.py resume_data.json

# With custom output directory
python resume_agent.py resume_data.json ./my_output

# With specific formats
python resume_agent.py resume_data.json ./output html,markdown,json

# Available formats: html, markdown, json, text
```

---

## Error Handling

### Common Errors and Solutions

**FileNotFoundError**
```python
try:
    data = agent.load_from_json_file("resume.json")
except FileNotFoundError:
    print("Resume file not found")
```

**JSONDecodeError**
```python
import json

try:
    with open("resume.json") as f:
        data = json.load(f)
except json.JSONDecodeError:
    print("Invalid JSON format")
```

**Validation Errors**
```python
is_valid, errors = agent.validate_json_input(json_data)
if not is_valid:
    for error in errors:
        print(f"Error: {error}")
```

---

**API Reference Version**: 1.0
**Last Updated**: January 2024
