#!/usr/bin/env python3
"""
Demo script showing the Resume Builder Agent in action
Run this to generate sample resumes and see the output
"""

import json
from pathlib import Path
from resume_agent import ResumeBuilderAgent
from resume_generator import ResumeFormat


def print_section(title):
    """Print formatted section header"""
    print(f"\n{'='*70}")
    print(f"  {title}")
    print(f"{'='*70}\n")


def demo_fresher_resume():
    """Generate a resume for a fresher"""
    print_section("DEMO 1: Fresher Resume Generation")
    
    agent = ResumeBuilderAgent(output_dir="./output/fresher")
    
    print("📋 Loading fresher resume data...")
    resume_data = agent.load_from_json_file("sample_fresher_resume.json")
    
    print(f"✓ Loaded resume for: {resume_data.contact_info.name}")
    print(f"  Professional Level: {resume_data.professional_level.value}")
    print(f"  Location: {resume_data.contact_info.location}")
    
    print("\n🔨 Generating resume in multiple formats...")
    result = agent.generate_resume(
        resume_data,
        output_formats=[
            ResumeFormat.HTML,
            ResumeFormat.MARKDOWN,
            ResumeFormat.JSON,
            ResumeFormat.TEXT
        ],
        filename_prefix="priya_sharma_resume"
    )
    
    print("\n✓ Generated Files:")
    for fmt, filepath in result.items():
        file_size = Path(filepath).stat().st_size
        print(f"  📄 {fmt.upper():12} → {filepath} ({file_size} bytes)")
    
    return result


def demo_experienced_resume():
    """Generate a resume for an experienced professional"""
    print_section("DEMO 2: Experienced Professional Resume Generation")
    
    agent = ResumeBuilderAgent(output_dir="./output/experienced")
    
    print("📋 Loading experienced professional resume data...")
    resume_data = agent.load_from_json_file("sample_experienced_resume.json")
    
    print(f"✓ Loaded resume for: {resume_data.contact_info.name}")
    print(f"  Professional Level: {resume_data.professional_level.value}")
    print(f"  Location: {resume_data.contact_info.location}")
    print(f"  Years of Experience: {len(resume_data.experience)}")
    
    print("\n🔨 Generating resume in multiple formats...")
    result = agent.generate_resume(
        resume_data,
        output_formats=[
            ResumeFormat.HTML,
            ResumeFormat.MARKDOWN,
            ResumeFormat.JSON
        ],
        filename_prefix="rajesh_singh_resume"
    )
    
    print("\n✓ Generated Files:")
    for fmt, filepath in result.items():
        file_size = Path(filepath).stat().st_size
        print(f"  📄 {fmt.upper():12} → {filepath} ({file_size} bytes)")
    
    return result


def demo_validation():
    """Demonstrate data validation"""
    print_section("DEMO 3: Input Validation")
    
    agent = ResumeBuilderAgent()
    
    # Valid resume
    print("Testing VALID resume data:")
    with open("sample_fresher_resume.json") as f:
        valid_data = json.load(f)
    
    is_valid, errors = agent.validate_json_input(valid_data)
    if is_valid:
        print("✓ Resume data is VALID")
    else:
        print("✗ Validation errors found:")
        for error in errors:
            print(f"  - {error}")
    
    # Invalid resume (missing required fields)
    print("\nTesting INVALID resume data (missing email):")
    invalid_data = {
        "contact_info": {
            "name": "Test User",
            "phone": "1234567890",
            "location": "City"
        },
        "education": [
            {
                "degree": "B.Tech",
                "institution": "University",
                "field": "CS",
                "graduation_year": 2024
            }
        ]
    }
    
    is_valid, errors = agent.validate_json_input(invalid_data)
    if is_valid:
        print("✓ Resume data is VALID")
    else:
        print("✗ Validation errors found:")
        for error in errors:
            print(f"  - {error}")
    
    # Invalid resume (no education or experience)
    print("\nTesting INVALID resume data (no education/experience):")
    no_history = {
        "contact_info": {
            "name": "Test User",
            "email": "test@example.com",
            "phone": "1234567890",
            "location": "City"
        }
    }
    
    is_valid, errors = agent.validate_json_input(no_history)
    if is_valid:
        print("✓ Resume data is VALID")
    else:
        print("✗ Validation errors found:")
        for error in errors:
            print(f"  - {error}")


def demo_analysis():
    """Analyze generated resumes"""
    print_section("DEMO 4: Resume Analysis")
    
    agent = ResumeBuilderAgent()
    
    # Load both resumes
    fresher = agent.load_from_json_file("sample_fresher_resume.json")
    experienced = agent.load_from_json_file("sample_experienced_resume.json")
    
    def analyze_resume(resume_data, title):
        print(f"\n{title}")
        print("-" * 60)
        print(f"Name:                  {resume_data.contact_info.name}")
        print(f"Professional Level:    {resume_data.professional_level.value}")
        print(f"Education Entries:     {len(resume_data.education)}")
        print(f"Experience Entries:    {len(resume_data.experience)}")
        print(f"Projects:              {len(resume_data.projects)}")
        print(f"Skill Categories:      {len(resume_data.skills)}")
        
        if resume_data.skills:
            print(f"\n  Skill Categories:")
            for skill in resume_data.skills:
                print(f"    - {skill.category}: {len(skill.skills)} skills")
        
        print(f"\nCertifications:        {len(resume_data.certifications)}")
        print(f"Has Summary:           {'Yes' if resume_data.summary else 'No'}")
        print(f"Languages:             {', '.join(resume_data.languages) if resume_data.languages else 'Not specified'}")
    
    analyze_resume(fresher, "👶 FRESHER PROFILE")
    analyze_resume(experienced, "👨‍💼 EXPERIENCED PROFILE")


def demo_comparison():
    """Compare fresher vs experienced template layouts"""
    print_section("DEMO 5: Template Comparison")
    
    agent = ResumeBuilderAgent(output_dir="./output/comparison")
    
    fresher = agent.load_from_json_file("sample_fresher_resume.json")
    experienced = agent.load_from_json_file("sample_experienced_resume.json")
    
    # Generate HTML for both
    print("Generating HTML resumes for comparison...")
    
    fresher_html = agent.generate_resume(
        fresher,
        output_formats=[ResumeFormat.HTML],
        filename_prefix="fresher_template"
    )
    
    experienced_html = agent.generate_resume(
        experienced,
        output_formats=[ResumeFormat.HTML],
        filename_prefix="experienced_template"
    )
    
    print("\n✓ Template Comparison:")
    print(f"  Fresher Template:     {fresher_html['html']}")
    print(f"  Experienced Template: {experienced_html['html']}")
    
    # Analyze file sizes
    fresher_size = Path(fresher_html['html']).stat().st_size
    experienced_size = Path(experienced_html['html']).stat().st_size
    
    print(f"\n  File Size Comparison:")
    print(f"    Fresher:            {fresher_size:,} bytes")
    print(f"    Experienced:        {experienced_size:,} bytes")
    print(f"    Difference:         {abs(experienced_size - fresher_size):,} bytes")


def demo_python_api():
    """Show Python API usage patterns"""
    print_section("DEMO 6: Python API Usage Patterns")
    
    print("Pattern 1: Simple Generation")
    print("-" * 60)
    code1 = """
from resume_agent import ResumeBuilderAgent
from resume_generator import ResumeFormat

agent = ResumeBuilderAgent(output_dir="./output")
resume_data = agent.load_from_json_file("resume.json")
result = agent.generate_resume(
    resume_data,
    output_formats=[ResumeFormat.HTML, ResumeFormat.MARKDOWN]
)
"""
    print(code1)
    
    print("Pattern 2: Complete Pipeline")
    print("-" * 60)
    code2 = """
from resume_agent import ResumeBuilderAgent

agent = ResumeBuilderAgent()
files = agent.build_complete_resume(
    json_filepath="resume.json",
    output_dir="./output",
    output_formats=["html", "markdown", "json"]
)
"""
    print(code2)
    
    print("Pattern 3: Validation")
    print("-" * 60)
    code3 = """
from resume_agent import ResumeBuilderAgent
import json

agent = ResumeBuilderAgent()
with open("resume.json") as f:
    json_data = json.load(f)

is_valid, errors = agent.validate_json_input(json_data)
if is_valid:
    resume = agent.build_from_json(json_data)
    result = agent.generate_resume(resume)
"""
    print(code3)
    
    print("Pattern 4: Batch Processing")
    print("-" * 60)
    code4 = """
from pathlib import Path
from resume_agent import ResumeBuilderAgent

agent = ResumeBuilderAgent(output_dir="./output")
for json_file in Path("./resumes").glob("*.json"):
    result = agent.build_complete_resume(
        str(json_file),
        output_formats=["html", "markdown"]
    )
"""
    print(code4)


def main():
    """Run all demos"""
    print("\n")
    print("╔" + "="*68 + "╗")
    print("║" + " "*15 + "RESUME BUILDER AGENT - DEMO" + " "*26 + "║")
    print("╚" + "="*68 + "╝")
    
    try:
        # Run demos
        demo_fresher_resume()
        demo_experienced_resume()
        demo_validation()
        demo_analysis()
        demo_comparison()
        demo_python_api()
        
        # Summary
        print_section("✓ ALL DEMOS COMPLETED SUCCESSFULLY")
        print("""
The Resume Builder Agent has been successfully demonstrated!

Generated Files Location: ./output/

Key Features Demonstrated:
  ✓ Fresher resume generation with optimized layout
  ✓ Experienced professional resume with focus on experience
  ✓ Multiple output formats (HTML, Markdown, JSON, Text)
  ✓ Input validation and error handling
  ✓ Resume analysis and comparison
  ✓ Python API usage patterns

Next Steps:
  1. Review the generated HTML resumes in ./output/
  2. Customize sample JSON files with your own data
  3. Run: python resume_agent.py your_resume.json ./output
  4. Check README.md for complete documentation

Happy Resume Building! 🚀
        """)
        
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        print("Make sure sample JSON files exist in the current directory")
        return 1
    except Exception as e:
        print(f"❌ Error during demo: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
