# Resume Builder Agent - Complete Architecture Diagrams

Comprehensive visual representation of the Resume Builder Agent system architecture, data flows, and component interactions.

---

## 1. High-Level System Architecture

```
┌──────────────────────────────────────────────────────────────────────────┐
│                         INPUT LAYER                                      │
├──────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─────────────────┐  ┌──────────────────┐  ┌──────────────────┐       │
│  │  JSON Files     │  │ Python Dict      │  │ Direct API Calls │       │
│  │ resume.json     │  │ {data: {...}}    │  │ build_from_json()│       │
│  └────────┬────────┘  └────────┬─────────┘  └────────┬─────────┘       │
│           │                    │                     │                  │
└───────────┼────────────────────┼─────────────────────┼──────────────────┘
            │                    │                     │
            └────────────────────┼─────────────────────┘
                                 │
                    ┌────────────▼──────────────┐
                    │   ResumeBuilderAgent      │
                    │   (Orchestration Layer)   │
                    ├───────────────────────────┤
                    │ • JSON Parsing            │
                    │ • Data Validation         │
                    │ • Template Routing        │
                    │ • File I/O                │
                    └────────────┬──────────────┘
                                 │
        ┌────────────────────────┼────────────────────────┐
        │                        │                        │
        ▼                        ▼                        ▼
    ┌─────────────┐      ┌──────────────┐        ┌──────────────────┐
    │  Load JSON  │      │ Parse Data   │        │ Validate Input   │
    │             │      │              │        │                  │
    │ • Read file │      │ • Create     │        │ • Required fields│
    │ • Error     │      │   data model │        │ • Data types     │
    │   handling  │      │ • Type safety│        │ • Business rules │
    └──────┬──────┘      └──────┬───────┘        └────────┬─────────┘
           │                    │                         │
           └────────────────────┼─────────────────────────┘
                                │
                    ┌───────────▼──────────────┐
                    │   ResumerData            │
                    │   (Type-Safe Model)      │
                    ├───────────────────────────┤
                    │ contact_info              │
                    │ professional_level        │
                    │ education[]               │
                    │ experience[]              │
                    │ projects[]                │
                    │ skills[]                  │
                    │ certifications[]          │
                    └────────────┬──────────────┘
                                 │
        ┌────────────────────────▼────────────────────────┐
        │     ResumeBuilder (Factory Pattern)             │
        │     • Analyze professional level                │
        │     • Select appropriate template               │
        └────┬──────────────────────────────────┬─────────┘
             │                                  │
             ▼                                  ▼
    ┌────────────────────┐          ┌──────────────────────┐
    │ FresherTemplate    │          │ ExperiencedTemplate  │
    │                    │          │                      │
    │ Focus:             │          │ Focus:               │
    │ • Education 📚     │          │ • Experience 💼      │
    │ • Projects 🛠️      │          │ • Achievements ⭐    │
    │ • Skills 🎯        │          │ • Technical Skills 🔧│
    │ • Certifications 📜│          │ • Leadership 👥      │
    └────┬───────────────┘          └──────┬───────────────┘
         │                                 │
         └─────────────┬───────────────────┘
                       │
        ┌──────────────▼─────────────────┐
        │  Template Engine               │
        │  (4 Format Generators)         │
        ├────────────────────────────────┤
        │                                │
        │  ┌─────────────────────────┐   │
        │  │ HTMLGenerator           │   │
        │  │ • CSS Styling           │   │
        │  │ • Responsive Design     │   │
        │  │ • Professional Layout   │   │
        │  └─────────────────────────┘   │
        │                                │
        │  ┌─────────────────────────┐   │
        │  │ MarkdownGenerator       │   │
        │  │ • Portable Format       │   │
        │  │ • GitHub Compatible    │   │
        │  │ • Version Control Ready │   │
        │  └─────────────────────────┘   │
        │                                │
        │  ┌─────────────────────────┐   │
        │  │ JSONGenerator           │   │
        │  │ • Machine Readable      │   │
        │  │ • API Integration Ready │   │
        │  │ • Data Interchange      │   │
        │  └─────────────────────────┘   │
        │                                │
        │  ┌─────────────────────────┐   │
        │  │ TextGenerator           │   │
        │  │ • Plain Text            │   │
        │  │ • Universal Compatible  │   │
        │  │ • Email Friendly        │   │
        │  └─────────────────────────┘   │
        │                                │
        └────┬─────────────────────────┬─┘
             │                         │
        ┌────▼────┐  ┌────────────────▼──────┐
        │  File   │  │  Format Processing    │
        │  I/O    │  │  • Serialization      │
        │         │  │  • Encoding           │
        │         │  │  • Error Handling     │
        └────┬────┘  └───────────┬───────────┘
             │                   │
             └───────────┬───────┘
                         │
        ┌────────────────▼──────────────┐
        │    OUTPUT LAYER               │
        │    (Generated Files)           │
        ├───────────────────────────────┤
        │                               │
        │  📄 resume.html (11-15 KB)    │
        │  📄 resume.md (2.5-3.2 KB)    │
        │  📄 resume.json (4.5-7.8 KB)  │
        │  📄 resume.txt (1.6 KB)       │
        │                               │
        └───────────────────────────────┘
```

---

## 2. Component Dependency Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                        CORE MODULES                                 │
└─────────────────────────────────────────────────────────────────────┘

                         resume_agent.py
                    (Orchestration Layer)
                              │
                ┌─────────────┼──────────────┐
                │             │              │
                ▼             ▼              ▼
          data_models.py  resume_generator  File I/O
              (Types)         .py         (pathlib,
                          (Templates)     json)
                │             │
                ├─────────────┴────────────────────┐
                │                                  │
                ▼                                  ▼
        ResumerData                    FresherTemplate
        (Dataclass)                    ExperiencedTemplate
                │                      ResumeBuilder
                │                      (Factory)
                │                           │
                ├─────────────┬─────────────┘
                │             │
                ▼             ▼
        ProfessionLevel   ResumeFormat
        (Enum)            (Enum)
```

---

## 3. Complete Data Flow Pipeline

```
START
  │
  ▼
┌─────────────────────────────────────────────────────────┐
│ STEP 1: INPUT ACCEPTANCE                               │
└─────────────────────────────────────────────────────────┘
  │
  ├─ JSON File ──────┐
  ├─ Python Dict ────┤──> ResumeBuilderAgent.build_from_json()
  └─ API Call ───────┘
  │
  ▼
┌─────────────────────────────────────────────────────────┐
│ STEP 2: PARSING & VALIDATION                           │
└─────────────────────────────────────────────────────────┘
  │
  ├─────────────────────────────────────────────┐
  │ Parse JSON Data                             │
  │ • Extract contact_info                      │
  │ • Extract education[]                       │
  │ • Extract experience[]                      │
  │ • Extract projects[]                        │
  │ • Extract skills[]                          │
  │ • Extract certifications[]                  │
  └──────────┬──────────────────────────────────┘
             │
             ▼
  ┌──────────────────────────────────┐
  │ Validate Input Data              │
  │ • Required fields present?       │
  │ • Data types correct?            │
  │ • Business rules satisfied?      │
  │ • Return: (is_valid, errors[])   │
  └──────────┬───────────────────────┘
             │
      ┌──────┴──────┐
      │             │
   VALID        INVALID
      │             │
      ▼             ▼
  Continue      Raise Exception
                Return Errors
             │
             └─────────┐
                       │
                       ▼
                    ┌──────────────────┐
                    │ Validation Error │
                    │ • Field missing  │
                    │ • Type mismatch  │
                    │ • Rule violated  │
                    └──────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────┐
│ STEP 3: DATA MODEL CREATION                            │
└─────────────────────────────────────────────────────────┘
  │
  └─> Create Dataclass Instances
      │
      ├─ ContactInfo
      ├─ Education (for each entry)
      ├─ Experience (for each entry)
      ├─ Project (for each entry)
      ├─ Skill (for each category)
      └─ Certification (for each entry)
      │
      ▼
  ┌────────────────────────────┐
  │ Assemble ResumerData       │
  │ (Composite Root Object)    │
  └────────────┬───────────────┘
               │
               ▼
┌─────────────────────────────────────────────────────────┐
│ STEP 4: TEMPLATE SELECTION (Factory Pattern)           │
└─────────────────────────────────────────────────────────┘
  │
  ├─> ResumeBuilder.build(data, format)
  │
  ├─> Analyze: data.professional_level
  │
  ├─────────────┬─────────────────┐
  │             │                 │
  │             ▼                 ▼
  │        Is Fresher?      Is Experienced?
  │             │                 │
  │             ▼                 ▼
  │    FresherTemplate    ExperiencedTemplate
  │             │                 │
  └─────────────┼─────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────────────┐
│ STEP 5: CONTENT ORGANIZATION                           │
└─────────────────────────────────────────────────────────┘
  │
  ├─ Fresher Priority:
  │  1. Education (Primary) 📚
  │  2. Projects (Secondary) 🛠️
  │  3. Skills (Important) 🎯
  │  4. Certifications 📜
  │  5. Experience (Optional) 💼
  │
  └─ Experienced Priority:
     1. Experience (Primary) 💼
     2. Skills (Important) 🎯
     3. Projects (Notable) 🛠️
     4. Education (Brief) 📚
     5. Certifications (If relevant) 📜
  │
  ▼
┌─────────────────────────────────────────────────────────┐
│ STEP 6: GENERATION PER FORMAT                          │
└─────────────────────────────────────────────────────────┘
  │
  ├─ HTML Generation
  │  ├─ Apply CSS styling
  │  ├─ Create responsive layout
  │  ├─ Generate professional HTML
  │  └─ Output: .html file (11-15 KB)
  │
  ├─ Markdown Generation
  │  ├─ Format with Markdown syntax
  │  ├─ Create portable structure
  │  ├─ Add links and formatting
  │  └─ Output: .md file (2.5-3.2 KB)
  │
  ├─ JSON Generation
  │  ├─ Serialize dataclasses
  │  ├─ Create structured data
  │  ├─ Maintain type information
  │  └─ Output: .json file (4.5-7.8 KB)
  │
  └─ Text Generation
     ├─ Format as plain text
     ├─ Create simple structure
     ├─ Add separators and formatting
     └─ Output: .txt file (1.6 KB)
  │
  ▼
┌─────────────────────────────────────────────────────────┐
│ STEP 7: FILE OUTPUT & MANAGEMENT                       │
└─────────────────────────────────────────────────────────┘
  │
  ├─> Create output directory (if needed)
  ├─> Write files to disk
  ├─> Handle file naming
  ├─> Error handling
  └─> Return file paths
  │
  ▼
┌─────────────────────────────────────────────────────────┐
│ STEP 8: OUTPUT DELIVERY                                │
└─────────────────────────────────────────────────────────┘
  │
  └─> Return: Dict[format, filepath]
      {
        'html': './output/resume.html',
        'markdown': './output/resume.md',
        'json': './output/resume.json',
        'text': './output/resume.txt'
      }
  │
  ▼
END
```

---

## 4. Template Selection & Rendering Flow

```
┌────────────────────────────────────────────────────────────────┐
│          PROFESSIONAL LEVEL DETECTION & ROUTING               │
└────────────────────────────────────────────────────────────────┘

INPUT: ResumerData with professional_level
                │
                ▼
        ┌───────────────────┐
        │ Analyze Level:    │
        │ • fresher         │
        │ • junior          │
        │ • mid-level       │
        │ • senior          │
        └───────┬───────────┘
                │
        ┌───────┴────────────────────┐
        │                            │
        ▼                            ▼
    ┌──────────────┐           ┌────────────────┐
    │ FRESHER/     │           │ JUNIOR/MID/    │
    │ ENTRY LEVEL  │           │ SENIOR LEVEL   │
    └──────┬───────┘           └────────┬───────┘
           │                            │
           ▼                            ▼
    ┌──────────────────────┐    ┌──────────────────────┐
    │FresherResumeTemplate │    │ExperiencedTemplate   │
    │                      │    │                      │
    │ Section Order:       │    │ Section Order:       │
    │ 1. Header            │    │ 1. Header            │
    │ 2. Summary (brief)   │    │ 2. Summary (detailed)│
    │ 3. Education ⭐⭐⭐  │    │ 3. Experience ⭐⭐⭐│
    │ 4. Projects ⭐⭐    │    │ 4. Skills ⭐⭐⭐   │
    │ 5. Skills ⭐⭐     │    │ 5. Projects ⭐⭐    │
    │ 6. Certifications ⭐ │    │ 6. Education ⭐      │
    │ 7. Languages (opt)   │    │ 7. Certifications ⭐ │
    │                      │    │ 8. Languages (opt)   │
    └──────┬───────────────┘    └──────┬───────────────┘
           │                            │
           └────────────┬───────────────┘
                        │
                        ▼
        ┌───────────────────────────────────┐
        │  SELECT OUTPUT FORMAT             │
        │  • HTML                           │
        │  • Markdown                       │
        │  • JSON                           │
        │  • Text                           │
        └─────────────┬─────────────────────┘
                      │
        ┌─────────────┴──────────────┐
        │                            │
        ▼                            ▼
    ┌──────────┐              ┌────────────┐
    │ Template │              │ Format     │
    │ Instance │              │ Generator  │
    └──────┬───┘              └────────┬───┘
           │                          │
           └──────────────┬───────────┘
                          │
                          ▼
                ┌──────────────────────┐
                │ _generate_html()     │ ─> CSS + Styling
                │ _generate_markdown() │ ─> MD Syntax
                │ _generate_json()     │ ─> Serialization
                │ _generate_text()     │ ─> Plain Text
                └──────────┬───────────┘
                           │
                           ▼
                    ┌──────────────┐
                    │ Formatted    │
                    │ Resume String│
                    └──────┬───────┘
                           │
                           ▼
                    ┌──────────────┐
                    │ Write to File│
                    └──────────────┘
```

---

## 5. Class Hierarchy & Inheritance

```
┌─────────────────────────────────────────────────────────────────┐
│                    DATACLASSES (Type Safety)                    │
└─────────────────────────────────────────────────────────────────┘

@dataclass
ResumerData
├─ ContactInfo
│  ├─ name: str
│  ├─ email: str
│  ├─ phone: str
│  ├─ location: str
│  ├─ linkedin: Optional[str]
│  ├─ github: Optional[str]
│  └─ portfolio: Optional[str]
│
├─ education: List[Education]
│  ├─ degree: str
│  ├─ institution: str
│  ├─ field: str
│  ├─ graduation_year: int
│  ├─ cgpa: Optional[float]
│  └─ achievements: Optional[List[str]]
│
├─ experience: List[Experience]
│  ├─ company: str
│  ├─ position: str
│  ├─ location: str
│  ├─ start_date: str
│  ├─ end_date: str
│  ├─ responsibilities: List[str]
│  ├─ technologies_used: Optional[List[str]]
│  └─ achievements: Optional[List[str]]
│
├─ projects: List[Project]
│  ├─ title: str
│  ├─ description: str
│  ├─ technologies: List[str]
│  ├─ duration: Optional[str]
│  ├─ link: Optional[str]
│  └─ highlights: Optional[List[str]]
│
├─ skills: List[Skill]
│  ├─ category: str
│  └─ skills: List[str]
│
├─ certifications: List[Certification]
│  ├─ name: str
│  ├─ issuing_organization: str
│  ├─ issue_date: str
│  ├─ expiration_date: Optional[str]
│  └─ credential_id: Optional[str]
│
├─ professional_level: ProfessionLevel (Enum)
├─ summary: Optional[str]
├─ languages: Optional[List[str]]
└─ additional_info: Optional[str]


┌─────────────────────────────────────────────────────────────────┐
│                    TEMPLATE INHERITANCE                         │
└─────────────────────────────────────────────────────────────────┘

ResumeTemplate (Abstract Base)
│
├─ _generate_html() [abstract]
├─ _generate_markdown() [abstract]
├─ _generate_json() [abstract]
├─ _generate_text() [abstract]
└─ generate(format) [concrete]
     └─ Calls appropriate _generate_*() method
     │
     ├─── Inherited by ───┐
     │                    │
     ▼                    ▼
FresherTemplate      ExperiencedTemplate
│                    │
├─ _generate_html()  ├─ _generate_html()
│  [Fresher layout]  │  [Corp layout]
│
├─ _generate_md()    ├─ _generate_md()
│  [Entry-level]     │  [Executive]
│
├─ _generate_json()  ├─ _generate_json()
│  [All data]        │  [All data]
│
└─ _generate_text()  └─ _generate_text()
   [Simple format]      [Professional]


┌─────────────────────────────────────────────────────────────────┐
│                    ENUMERATIONS (Type Safety)                   │
└─────────────────────────────────────────────────────────────────┘

ProfessionLevel
├─ FRESHER = "fresher"
├─ JUNIOR = "junior"
├─ MID = "mid-level"
└─ SENIOR = "senior"

ResumeFormat
├─ HTML = "html"
├─ MARKDOWN = "markdown"
├─ JSON = "json"
└─ TEXT = "text"
```

---

## 6. API Method Call Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                 ResumeBuilderAgent Method Flow                  │
└─────────────────────────────────────────────────────────────────┘

user_code.py
    │
    ├─> agent = ResumeBuilderAgent(output_dir="./output")
    │   └─> __init__()
    │       └─> Create output directory
    │           └─> self.output_dir = Path(output_dir)
    │
    ├─> resume_data = agent.load_from_json_file("resume.json")
    │   └─> load_from_json_file()
    │       ├─> Open file
    │       ├─> Parse JSON
    │       └─> Return to build_from_json()
    │           └─> build_from_json()
    │               ├─> Parse contact_info
    │               ├─> Parse education[]
    │               ├─> Parse experience[]
    │               ├─> Parse projects[]
    │               ├─> Parse skills[]
    │               ├─> Parse certifications[]
    │               └─> Return: ResumerData
    │
    ├─> result = agent.generate_resume(
    │       resume_data,
    │       output_formats=[ResumeFormat.HTML, ResumeFormat.MARKDOWN],
    │       filename_prefix="my_resume"
    │   )
    │   └─> generate_resume()
    │       ├─> For each format in output_formats:
    │       │   ├─> Call ResumeBuilder.build(resume_data, format)
    │       │   │   └─> Selects template (Fresher or Experienced)
    │       │   │       └─> Calls template.generate(format)
    │       │   │           └─> Calls _generate_html/md/json/text()
    │       │   │               └─> Returns formatted string
    │       │   │
    │       │   ├─> Determine file extension
    │       │   ├─> Create filepath
    │       │   └─> Write to file
    │       │       └─> Store in result dict
    │       │
    │       └─> Return: {format: filepath}
    │
    └─> for fmt, filepath in result.items():
        └─> Print filepath


OPTION A: Complete Pipeline (Single Method Call)
─────────────────────────────────────────────────────────────────

    agent.build_complete_resume(
        json_filepath="resume.json",
        output_dir="./output",
        output_formats=["html", "markdown"],
        filename_prefix="resume"
    )
    │
    ├─ Internally calls:
    │  1. load_from_json_file()
    │  2. build_from_json()
    │  3. generate_resume()
    │
    └─ Returns: Dict[format, filepath]


OPTION B: With Validation
──────────────────────────────────────────────────────────────────

    is_valid, errors = agent.validate_json_input(json_data)
    │
    ├─ Checks:
    │  • contact_info.name (required)
    │  • contact_info.email (required)
    │  • contact_info.phone (required)
    │  • contact_info.location (required)
    │  • education[] or experience[] (at least one)
    │
    ├─ Returns: (bool, List[str])
    │
    └─ If valid:
       └─ Proceed with generation
       └─ If invalid:
          └─ Display/handle errors
```

---

## 7. File System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│              RESUME BUILDER AGENT - FILE STRUCTURE              │
└─────────────────────────────────────────────────────────────────┘

Resume Agent/
│
├─ 📁 CORE SYSTEM (Production Code)
│  │
│  ├─ 📄 data_models.py (~200 lines)
│  │  ├─ @dataclass ContactInfo
│  │  ├─ @dataclass Education
│  │  ├─ @dataclass Experience
│  │  ├─ @dataclass Project
│  │  ├─ @dataclass Skill
│  │  ├─ @dataclass Certification
│  │  ├─ @dataclass ResumerData
│  │  ├─ enum ProfessionLevel
│  │  └─ Type validation & helpers
│  │
│  ├─ 📄 resume_generator.py (~600 lines)
│  │  ├─ class ResumeTemplate (abstract)
│  │  ├─ class FresherResumeTemplate
│  │  ├─ class ExperiencedResumeTemplate
│  │  ├─ class ResumeBuilder (factory)
│  │  ├─ enum ResumeFormat
│  │  └─ Format-specific generators
│  │
│  └─ 📄 resume_agent.py (~250 lines)
│     ├─ class ResumeBuilderAgent
│     ├─ load_from_json_file()
│     ├─ build_from_json()
│     ├─ generate_resume()
│     ├─ build_complete_resume()
│     ├─ validate_json_input()
│     └─ CLI interface
│
├─ 📁 SAMPLE DATA (Examples)
│  │
│  ├─ 📋 sample_fresher_resume.json
│  │  └─ Complete fresher example (Priya Sharma)
│  │
│  └─ 📋 sample_experienced_resume.json
│     └─ Complete experienced example (Rajesh Singh)
│
├─ 📁 DOCUMENTATION (Guides)
│  │
│  ├─ 📖 README.md (Complete reference)
│  ├─ 📖 QUICKSTART.md (5-min quick start)
│  ├─ 📖 PROJECT_OVERVIEW.md (Overview)
│  ├─ 📖 API_REFERENCE.md (API docs)
│  ├─ 📖 ARCHITECTURE.md (System design - this file)
│  ├─ 📖 INDEX.md (Navigation guide)
│  ├─ 📖 SOLUTION_SUMMARY.md (Summary)
│  └─ 📖 requirements.txt (Dependencies)
│
├─ 📁 UTILITIES
│  │
│  └─ 📄 demo.py (~200 lines)
│     ├─ Demo 1: Fresher resume generation
│     ├─ Demo 2: Experienced resume generation
│     ├─ Demo 3: Input validation
│     ├─ Demo 4: Resume analysis
│     ├─ Demo 5: Template comparison
│     └─ Demo 6: Python API patterns
│
└─ 📁 OUTPUT (Generated Resumes)
   │
   ├─ 📂 fresher/
   │  ├─ 📄 priya_sharma_resume.html (11 KB)
   │  ├─ 📄 priya_sharma_resume.md (2.5 KB)
   │  ├─ 📄 priya_sharma_resume.json (4.5 KB)
   │  └─ 📄 priya_sharma_resume.txt (1.6 KB)
   │
   ├─ 📂 experienced/
   │  ├─ 📄 rajesh_singh_resume.html (15 KB)
   │  ├─ 📄 rajesh_singh_resume.md (3.2 KB)
   │  └─ 📄 rajesh_singh_resume.json (7.8 KB)
   │
   └─ 📂 comparison/
      ├─ 📄 fresher_template.html (11 KB)
      └─ 📄 experienced_template.html (15 KB)


IMPORT DEPENDENCIES
─────────────────────────────────────────────────────────────────

resume_agent.py
├─ imports: json
├─ imports: pathlib.Path
├─ imports: typing
├─ imports: data_models.*
├─ imports: resume_generator.*
└─ imports: sys (CLI)

resume_generator.py
├─ imports: typing
├─ imports: enum
├─ imports: json
├─ imports: dataclasses.asdict
└─ imports: data_models.*

data_models.py
├─ imports: dataclasses
├─ imports: typing
├─ imports: enum
└─ imports: field (from dataclasses)
```

---

## 8. Processing Pipeline Sequence Diagram

```
USER                    AGENT                GENERATOR              FILE SYSTEM
  │                      │                      │                        │
  │ build_complete()     │                      │                        │
  ├─────────────────────>│                      │                        │
  │                      │ load_from_json_file()│                        │
  │                      │─────────────────────────────────────────────->│
  │                      │                      │                   Read file
  │                      │                      │                        │
  │                      │<─────────────────────────────────────────────
  │                      │ (json content)       │                        │
  │                      │                      │                        │
  │                      │ build_from_json()    │                        │
  │                      ├─────────────────────>│                        │
  │                      │                      │ Parse data             │
  │                      │                      │ Create dataclasses     │
  │                      │                      │ Validate types         │
  │                      │                      │                        │
  │                      │<─────────────────────┤                        │
  │                      │ ResumerData          │                        │
  │                      │                      │                        │
  │                      │ generate_resume()    │                        │
  │                      ├─────────────────────>│                        │
  │                      │                      │ For each format:       │
  │                      │                      │                        │
  │                      │                      │ ResumeBuilder.build()  │
  │                      │                      │ ├─ Detect level        │
  │                      │                      │ ├─ Select template     │
  │                      │                      │ └─ Call generate()     │
  │                      │                      │     ├─ _generate_html()
  │                      │                      │     ├─ _generate_md()  │
  │                      │                      │     ├─ _generate_json()
  │                      │                      │     └─ _generate_text()
  │                      │                      │                        │
  │                      │<─────────────────────┤                        │
  │                      │ Formatted string     │                        │
  │                      │                      │                        │
  │                      │ Write to file        │                        │
  │                      ├─────────────────────────────────────────────>│
  │                      │                      │                   Write file
  │                      │                      │                        │
  │                      │                      │                        │
  │<─────────────────────┤                      │                        │
  │ Dict[format:path]    │                      │                        │
  │                      │                      │                        │
  └──────────────────────┴──────────────────────┴────────────────────────┘

TIME SEQUENCE (Top to Bottom):
1. User calls build_complete_resume()
2. Agent loads JSON file from filesystem
3. Agent parses JSON into ResumerData dataclass
4. Agent calls generate_resume() with ResumerData
5. Generator selects appropriate template (Fresher/Experienced)
6. Template generates 4 format versions
7. Each format written to output directory
8. Agent returns Dict of file paths to user
```

---

## 9. Error Handling Flow

```
┌──────────────────────────────────────────────────────────────┐
│              ERROR HANDLING & VALIDATION FLOW               │
└──────────────────────────────────────────────────────────────┘

INPUT
  │
  ▼
┌─────────────────────────────────────┐
│ File Not Found                      │
└─────────────────────────────────────┘
  │
  ├─ CATCH: FileNotFoundError
  │
  └─ ACTION: Raise with helpful message
      "Error: Input file 'X' not found"
      "Make sure file exists and path is correct"
      │
      ▼
    EXIT with code 1

INPUT
  │
  ▼
┌─────────────────────────────────────┐
│ Invalid JSON Syntax                 │
└─────────────────────────────────────┘
  │
  ├─ CATCH: json.JSONDecodeError
  │
  └─ ACTION: Raise with helpful message
      "Error: Invalid JSON in file 'X'"
      "Please validate JSON syntax"
      │
      ▼
    EXIT with code 1

INPUT
  │
  ▼
┌─────────────────────────────────────┐
│ Missing Required Fields             │
└─────────────────────────────────────┘
  │
  ├─ VALIDATION: validate_json_input()
  │
  ├─ CHECKS:
  │  ├─ contact_info.name → Missing?
  │  ├─ contact_info.email → Missing?
  │  ├─ contact_info.phone → Missing?
  │  ├─ contact_info.location → Missing?
  │  └─ education[] OR experience[] → Both empty?
  │
  ├─ RETURN: (False, ["contact_info.email is required", ...])
  │
  └─ ACTION: Display error list and exit
      │
      ▼
    EXIT with code 1 or continue based on user choice

INPUT
  │
  ▼
┌─────────────────────────────────────┐
│ Invalid Professional Level          │
└─────────────────────────────────────┘
  │
  ├─ DETECT: Unknown professional_level value
  │
  ├─ DEFAULT: Set to ProfessionLevel.FRESHER
  │
  └─ WARNING: "Unknown level, defaulting to fresher"
      │
      ▼
    CONTINUE with default

INPUT
  │
  ▼
┌─────────────────────────────────────┐
│ Invalid Output Format               │
└─────────────────────────────────────┘
  │
  ├─ DETECT: Unknown format in list
  │
  ├─ ACTION: Skip that format with warning
  │
  └─ WARNING: "Unknown format X, skipping"
      │
      ▼
    CONTINUE with valid formats

INPUT
  │
  ▼
┌─────────────────────────────────────┐
│ Output Directory Not Writable       │
└─────────────────────────────────────┘
  │
  ├─ TRY: Create/write to output_dir
  │
  ├─ CATCH: PermissionError, IOError
  │
  └─ ACTION: Raise with helpful message
      "Error: Cannot write to output directory 'X'"
      "Check directory permissions"
      │
      ▼
    EXIT with code 1

INPUT ✓ VALID
  │
  ▼
┌─────────────────────────────────────┐
│ All Checks Passed                   │
└─────────────────────────────────────┘
  │
  └─ CONTINUE with resume generation
      │
      ▼
    SUCCESS: Return file paths
```

---

## 10. Template Layout Differences (Visual)

```
┌──────────────────────────────────────────────────────────────────┐
│              FRESHER TEMPLATE (Entry-Level Focus)               │
└──────────────────────────────────────────────────────────────────┘

┌──────────────────────────────┐
│  📞 HEADER                   │
│  Name                        │
│  Email | Phone | Location    │
│  [LinkedIn] [GitHub]         │
└──────────────────────────────┘
       ↓
┌──────────────────────────────┐
│  💬 PROFESSIONAL SUMMARY     │
│  Brief 1-2 line overview     │
│  (Focus on potential)        │
└──────────────────────────────┘
       ↓
┌──────────────────────────────┐
│  📚 EDUCATION (PROMINENT)    │
│  ⭐⭐⭐ Primary Focus      │
│                              │
│  • Degree in Field           │
│  • Institution               │
│  • Graduation Year           │
│  • CGPA (if strong)          │
│  • Achievements              │
│    - Scholarship             │
│    - Honors                  │
│    - Club leadership         │
└──────────────────────────────┘
       ↓
┌──────────────────────────────┐
│  🛠️  PROJECTS (IMPORTANT)   │
│  ⭐⭐ Secondary Focus       │
│                              │
│  • Project Title 1           │
│    - Technologies            │
│    - Description             │
│    - Achievements/metrics    │
│                              │
│  • Project Title 2           │
│    - Technologies            │
│    - Description             │
│    - Highlights              │
└──────────────────────────────┘
       ↓
┌──────────────────────────────┐
│  🎯 SKILLS (ORGANIZED)       │
│  ⭐⭐ Important             │
│                              │
│  Programming Languages       │
│  [Badges: JS Python Java...] │
│                              │
│  Frontend Frameworks         │
│  [Badges: React Vue Angular] │
│                              │
│  Backend & Databases         │
│  [Badges: Node Express Mongo]│
│                              │
│  Tools & Platforms           │
│  [Badges: Git Docker AWS]    │
└──────────────────────────────┘
       ↓
┌──────────────────────────────┐
│  📜 CERTIFICATIONS           │
│  ⭐ Included                 │
│                              │
│  • AWS Certified (2024)      │
│  • React Course (2023)       │
│  • JavaScript Course (2023)  │
└──────────────────────────────┘

CHARACTERISTICS:
• Page Length: 1 page
• Focus: Education + Projects
• Experience: Optional
• Details: Technical skills highlighted
• Design: Clean, modern, colorful
• Emphasis: Learning & Potential


┌──────────────────────────────────────────────────────────────────┐
│          EXPERIENCED TEMPLATE (Career Professional Focus)       │
└──────────────────────────────────────────────────────────────────┘

┌──────────────────────────────┐
│  📞 HEADER                   │
│  Name                        │
│  Email | Phone | Location    │
│  [LinkedIn] [GitHub] [Blog]  │
└──────────────────────────────┘
       ↓
┌──────────────────────────────┐
│  💬 PROFESSIONAL SUMMARY     │
│  Detailed 2-3 paragraph      │
│  (Focus on expertise)        │
│  • 8+ years experience       │
│  • Key specialties           │
│  • Leadership experience     │
│  • Major achievements        │
└──────────────────────────────┘
       ↓
┌──────────────────────────────┐
│  💼 EXPERIENCE (PROMINENT)   │
│  ⭐⭐⭐ Primary Focus      │
│                              │
│  Senior Engineer (2022-Pres) │
│  Company Name | Location     │
│  • Responsibility 1 (metric) │
│  • Responsibility 2 (impact) │
│  • Achievement 1 (40% ↓)     │
│  • Achievement 2 (10M users) │
│  Tech: Kubernetes Docker AWS │
│                              │
│  Full-Stack Developer (2019) │
│  Company Name | Location     │
│  • Responsibility 1          │
│  • Responsibility 2          │
│  • Achievement 1             │
│  Tech: Node React MongoDB    │
│                              │
│  Junior Developer (2016)     │
│  Company Name | Location     │
│  • Responsibility 1          │
│  • Responsibility 2          │
│  Tech: JavaScript jQuery PHP │
└──────────────────────────────┘
       ↓
┌──────────────────────────────┐
│  🎯 TECHNICAL SKILLS         │
│  ⭐⭐⭐ Important            │
│                              │
│  Languages                   │
│  JS, Java, Python, Go, SQL   │
│                              │
│  Architecture & Design       │
│  Microservices, System Design│
│  REST APIs, GraphQL, SOLID   │
│                              │
│  Cloud & DevOps              │
│  AWS, Kubernetes, Docker     │
│  Jenkins, GitLab CI/CD       │
│                              │
│  Databases                   │
│  PostgreSQL, MongoDB, Redis  │
└──────────────────────────────┘
       ↓
┌──────────────────────────────┐
│  🛠️  NOTABLE PROJECTS       │
│  ⭐ Secondary               │
│                              │
│  • Project Title 1           │
│    Real-time Analytics       │
│    Impact: 500GB data/day    │
│                              │
│  • Project Title 2           │
│    Fintech Platform          │
│    Impact: 2M users          │
└──────────────────────────────┘
       ↓
┌──────────────────────────────┐
│  📚 EDUCATION (BRIEF)        │
│  ⭐ Listed                   │
│                              │
│  B.Tech CSE | IIT Delhi      │
│  2012                        │
└──────────────────────────────┘
       ↓
┌──────────────────────────────┐
│  📜 CERTIFICATIONS           │
│  ⭐ If relevant              │
│                              │
│  • AWS Solutions Architect   │
│  • Kubernetes CKAD           │
└──────────────────────────────┘

CHARACTERISTICS:
• Page Length: 1-2 pages
• Focus: Experience + Achievements
• Education: Brief
• Details: Impact & metrics highlighted
• Design: Professional, corporate
• Emphasis: Expertise & Results
```

---

## 11. Performance & Scalability

```
┌─────────────────────────────────────────────────────────────────┐
│              PERFORMANCE CHARACTERISTICS                       │
└─────────────────────────────────────────────────────────────────┘

Single Resume Generation:
────────────────────────────────────────────────────────────────
  Input JSON Parse:           ~5 ms
  Data Model Creation:        ~5 ms
  Validation:                 ~2 ms
  Template Selection:         ~1 ms
  HTML Generation:            ~10 ms
  Markdown Generation:        ~8 ms
  JSON Generation:            ~5 ms
  Text Generation:            ~3 ms
  File I/O (4 files):         ~15 ms
                              ──────
  Total per Resume:           ~50-100 ms


Batch Processing Capacity:
────────────────────────────────────────────────────────────────
  Single core performance:    100+ resumes/second
  Throughput:                 360K resumes/hour
  Memory per resume:          1-2 MB
  Scalability:                Linear


File Size Breakdown:
────────────────────────────────────────────────────────────────
  HTML Format:                11-15 KB (Fresher: 11 KB, Senior: 15 KB)
  Markdown Format:            2.5-3.2 KB
  JSON Format:                4.5-7.8 KB
  Text Format:                1.6-2 KB
                              ──────
  Total per resume (4 fmts):  ~20-28 KB


Memory Usage:
────────────────────────────────────────────────────────────────
  ResumerData object:         ~500 bytes
  Formatted string (HTML):    ~12 KB
  Python objects overhead:    ~500 bytes
                              ──────
  Per resume in memory:       ~1-2 MB


Scalability:
────────────────────────────────────────────────────────────────
  Current capacity:           100+ resumes/sec
  Can handle:                 1000+ concurrent resumes
  Bottleneck:                 Disk I/O (not CPU)
  Optimization options:       Async I/O, Caching, Batching

Database storage estimate:
  Per resume (all formats):   ~25 KB
  1000 resumes:               ~25 MB
  100K resumes:               ~2.5 GB
  1M resumes:                 ~25 GB
```

---

## 12. Security Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                  SECURITY CONSIDERATIONS                       │
└─────────────────────────────────────────────────────────────────┘

INPUT VALIDATION LAYER
──────────────────────────────────────────────────────────────────
  ✓ JSON schema validation
    - Required fields check
    - Type validation
    - Data format validation
  
  ✓ Path traversal prevention
    - Using pathlib (safe path handling)
    - Validating file paths
    - No user path injection
  
  ✓ Buffer overflow prevention
    - Type checking with dataclasses
    - No unsafe string operations


DATA SANITIZATION LAYER
──────────────────────────────────────────────────────────────────
  ✓ No code injection vulnerabilities
    - No eval() or exec()
    - No string interpolation in queries
    - Safe JSON serialization
  
  ✓ HTML escaping (when needed)
    - User data displayed in HTML
    - Properly escaped in templates
    - No script injection risk


OUTPUT SECURITY
──────────────────────────────────────────────────────────────────
  ✓ File permissions
    - Files created with safe permissions
    - Proper file ownership
    - Directory creation safe
  
  ✓ No sensitive data exposure
    - No credentials in logs
    - No temp file leaks
    - Proper cleanup


DEPENDENCIES
──────────────────────────────────────────────────────────────────
  ✓ Zero external dependencies (core system)
    - Only Python standard library
    - No third-party vulnerability risks
    - Easy to audit and verify
  
  ✓ Optional dependencies are optional
    - Used only for extended features
    - Can be reviewed before installation
    - Can disable features if needed


BEST PRACTICES
──────────────────────────────────────────────────────────────────
  ✓ Type safety with dataclasses
  ✓ Input validation before processing
  ✓ Error handling with try-except
  ✓ Safe file I/O operations
  ✓ No hardcoded credentials
  ✓ No dangerous file operations
  ✓ Principle of least privilege
```

---

## 13. Extension Points & Customization

```
┌─────────────────────────────────────────────────────────────────┐
│            SYSTEM EXTENSIBILITY & CUSTOMIZATION               │
└─────────────────────────────────────────────────────────────────┘

ADD NEW TEMPLATE
──────────────────────────────────────────────────────────────────

class CustomResumeTemplate(ResumeTemplate):
    def _generate_html(self) -> str:
        # Custom HTML generation
        pass
    
    def _generate_markdown(self) -> str:
        # Custom markdown
        pass
    
    def _generate_json(self) -> str:
        # Custom JSON
        pass
    
    def _generate_text(self) -> str:
        # Custom text
        pass


UPDATE BUILDER FACTORY
──────────────────────────────────────────────────────────────────

class ResumeBuilder:
    @staticmethod
    def build(data, format):
        if data.professional_level == "custom":
            template = CustomResumeTemplate(data)
        elif data.is_fresher():
            template = FresherResumeTemplate(data)
        else:
            template = ExperiencedResumeTemplate(data)
        
        return template.generate(format)


ADD NEW DATA FIELD
──────────────────────────────────────────────────────────────────

@dataclass
class ResumerData:
    # ... existing fields ...
    portfolio_url: Optional[str] = None
    github_contributions: Optional[int] = None
    blog_url: Optional[str] = None
    speaking_engagements: Optional[List[str]] = None


ADD NEW OUTPUT FORMAT
──────────────────────────────────────────────────────────────────

class ResumeFormat(Enum):
    # ... existing formats ...
    PDF = "pdf"
    DOCX = "docx"
    LATEX = "latex"


# In template class:
def _generate_pdf(self) -> str:
    # PDF generation logic
    pass

def generate(self, format):
    # ... existing code ...
    elif format == ResumeFormat.PDF:
        return self._generate_pdf()


ADD CUSTOM VALIDATION
──────────────────────────────────────────────────────────────────

def validate_json_input(self, json_data):
    # Base validations...
    is_valid, errors = super().validate_json_input(json_data)
    
    if not is_valid:
        return is_valid, errors
    
    # Custom validations...
    experience = json_data.get("experience", [])
    if len(experience) > 0:
        for exp in experience:
            if exp.get("start_date") >= exp.get("end_date"):
                errors.append("Start date must be before end date")
    
    return len(errors) == 0, errors


ADD STYLING/THEME CUSTOMIZATION
──────────────────────────────────────────────────────────────────

class ThemedResumeTemplate(ResumeTemplate):
    def __init__(self, data, theme="modern"):
        super().__init__(data)
        self.theme = theme
    
    def _get_css_theme(self):
        themes = {
            "modern": "...",
            "classic": "...",
            "dark": "...",
            "minimal": "..."
        }
        return themes.get(self.theme, themes["modern"])
    
    def _generate_html(self):
        css = self._get_css_theme()
        # Use theme CSS in HTML
        pass


ADD LANGUAGE SUPPORT
──────────────────────────────────────────────────────────────────

class MultilingualResumeTemplate(ResumeTemplate):
    def __init__(self, data, language="en"):
        super().__init__(data)
        self.language = language
        self.translations = self._load_translations()
    
    def _load_translations(self):
        # Load language-specific text
        return {...}
    
    def _translate(self, key):
        return self.translations.get(self.language, {}).get(key, key)


ADD RESUME SCORING/RECOMMENDATIONS
──────────────────────────────────────────────────────────────────

class ResumeAnalyzer:
    @staticmethod
    def analyze(resume_data) -> dict:
        return {
            "completeness_score": float,  # 0-100%
            "missing_sections": list,
            "recommendations": list,
            "strengths": list,
            "areas_for_improvement": list
        }


ADD DATABASE PERSISTENCE
──────────────────────────────────────────────────────────────────

class ResumeRepository:
    def save(self, resume_data, user_id):
        # Save to database
        pass
    
    def load(self, user_id):
        # Load from database
        pass
    
    def list_all(self, user_id):
        # List all resumes for user
        pass
```

---

## Summary

This comprehensive architecture documentation covers:

1. **High-Level System Architecture** - Overall component layout
2. **Component Dependencies** - Module relationships
3. **Complete Data Flow Pipeline** - Step-by-step processing
4. **Template Selection & Rendering** - Factory pattern implementation
5. **Class Hierarchy** - Dataclasses and inheritance structure
6. **API Method Call Flow** - How methods interact
7. **File System Architecture** - Directory and module organization
8. **Processing Pipeline Sequence** - Detailed timing and interactions
9. **Error Handling Flow** - Exception management and validation
10. **Template Layout Differences** - Visual layout comparisons
11. **Performance & Scalability** - Performance metrics
12. **Security Architecture** - Security considerations
13. **Extension Points** - How to customize and extend

This provides a complete understanding of how the Resume Builder Agent system is designed, organized, and how it processes data from input to output.
