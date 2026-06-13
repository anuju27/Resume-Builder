"""
Resume Builder Agent
Main orchestration layer that handles user input and resume generation
"""

import json
from pathlib import Path
from typing import Optional, Dict, Any
from data_models import (
    ResumerData, ContactInfo, Education, Experience, Project, 
    Skill, Certification, ProfessionLevel
)
from resume_generator import ResumeBuilder, ResumeFormat


class ResumeBuilderAgent:
    """
    Intelligent Resume Builder Agent
    
    Features:
    - Accepts structured JSON input for resume data
    - Intelligently generates resumes for freshers and experienced professionals
    - Supports multiple output formats (HTML, Markdown, JSON, Text)
    - Validates input data
    - Provides intelligent defaults and suggestions
    """
    
    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def build_from_json(self, json_data: Dict[str, Any]) -> ResumerData:
        """
        Build ResumerData object from JSON dictionary
        
        Args:
            json_data: Dictionary containing resume information
        
        Returns:
            ResumerData object
        """
        # Extract contact information
        contact_data = json_data.get("contact_info", {})
        contact_info = ContactInfo(
            name=contact_data.get("name", ""),
            email=contact_data.get("email", ""),
            phone=contact_data.get("phone", ""),
            location=contact_data.get("location", ""),
            linkedin=contact_data.get("linkedin"),
            github=contact_data.get("github"),
            portfolio=contact_data.get("portfolio")
        )
        
        # Determine professional level
        prof_level_str = json_data.get("professional_level", "fresher").lower()
        try:
            professional_level = ProfessionLevel(prof_level_str)
        except ValueError:
            # Default to fresher if invalid level provided
            professional_level = ProfessionLevel.FRESHER
        
        # Extract education
        education_list = []
        for edu_data in json_data.get("education", []):
            education_list.append(Education(
                degree=edu_data.get("degree", ""),
                institution=edu_data.get("institution", ""),
                field=edu_data.get("field", ""),
                graduation_year=edu_data.get("graduation_year", 0),
                cgpa=edu_data.get("cgpa"),
                achievements=edu_data.get("achievements")
            ))
        
        # Extract experience
        experience_list = []
        for exp_data in json_data.get("experience", []):
            experience_list.append(Experience(
                company=exp_data.get("company", ""),
                position=exp_data.get("position", ""),
                location=exp_data.get("location", ""),
                start_date=exp_data.get("start_date", ""),
                end_date=exp_data.get("end_date", ""),
                responsibilities=exp_data.get("responsibilities", []),
                technologies_used=exp_data.get("technologies_used"),
                achievements=exp_data.get("achievements")
            ))
        
        # Extract projects
        project_list = []
        for proj_data in json_data.get("projects", []):
            project_list.append(Project(
                title=proj_data.get("title", ""),
                description=proj_data.get("description", ""),
                technologies=proj_data.get("technologies", []),
                duration=proj_data.get("duration"),
                link=proj_data.get("link"),
                highlights=proj_data.get("highlights")
            ))
        
        # Extract skills
        skill_list = []
        for skill_data in json_data.get("skills", []):
            skill_list.append(Skill(
                category=skill_data.get("category", ""),
                skills=skill_data.get("skills", [])
            ))
        
        # Extract certifications
        cert_list = []
        for cert_data in json_data.get("certifications", []):
            cert_list.append(Certification(
                name=cert_data.get("name", ""),
                issuing_organization=cert_data.get("issuing_organization", ""),
                issue_date=cert_data.get("issue_date", ""),
                expiration_date=cert_data.get("expiration_date"),
                credential_id=cert_data.get("credential_id")
            ))
        
        return ResumerData(
            contact_info=contact_info,
            professional_level=professional_level,
            summary=json_data.get("summary"),
            education=education_list,
            experience=experience_list,
            projects=project_list,
            skills=skill_list,
            certifications=cert_list,
            languages=json_data.get("languages"),
            additional_info=json_data.get("additional_info")
        )
    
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
            output_formats: List of formats to generate (default: ['html', 'markdown'])
            filename_prefix: Prefix for output files
        
        Returns:
            Dictionary with format as key and file path as value
        """
        if output_formats is None:
            output_formats = [ResumeFormat.HTML, ResumeFormat.MARKDOWN]
        
        # Ensure formats are ResumeFormat enums
        formats = []
        for fmt in output_formats:
            if isinstance(fmt, str):
                try:
                    formats.append(ResumeFormat(fmt.lower()))
                except ValueError:
                    print(f"Warning: Unknown format {fmt}, skipping")
            else:
                formats.append(fmt)
        
        generated_files = {}
        
        for fmt in formats:
            # Generate resume
            resume_content = ResumeBuilder.build(resume_data, fmt)
            
            # Determine file extension
            extension_map = {
                ResumeFormat.HTML: "html",
                ResumeFormat.MARKDOWN: "md",
                ResumeFormat.JSON: "json",
                ResumeFormat.TEXT: "txt"
            }
            
            ext = extension_map.get(fmt, "txt")
            filename = f"{filename_prefix}.{ext}"
            filepath = self.output_dir / filename
            
            # Write to file
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(resume_content)
            
            generated_files[fmt.value] = str(filepath)
            print(f"✓ Generated {fmt.value} resume: {filepath}")
        
        return generated_files
    
    def load_from_json_file(self, filepath: str) -> ResumerData:
        """Load resume data from JSON file"""
        with open(filepath, "r", encoding="utf-8") as f:
            json_data = json.load(f)
        return self.build_from_json(json_data)
    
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
            output_dir: Directory to save resumes (default: self.output_dir)
            output_formats: List of formats to generate
            filename_prefix: Prefix for output files
        
        Returns:
            Dictionary with generated file paths
        """
        if output_dir:
            self.output_dir = Path(output_dir)
            self.output_dir.mkdir(exist_ok=True)
        
        # Load and parse
        resume_data = self.load_from_json_file(json_filepath)
        
        # Generate
        return self.generate_resume(resume_data, output_formats, filename_prefix)
    
    def validate_json_input(self, json_data: Dict[str, Any]) -> tuple[bool, list]:
        """
        Validate JSON input for required fields
        
        Returns:
            (is_valid, error_messages)
        """
        errors = []
        
        # Check required fields
        contact = json_data.get("contact_info", {})
        if not contact.get("name"):
            errors.append("contact_info.name is required")
        if not contact.get("email"):
            errors.append("contact_info.email is required")
        if not contact.get("phone"):
            errors.append("contact_info.phone is required")
        if not contact.get("location"):
            errors.append("contact_info.location is required")
        
        # Check that at least education or experience exists
        has_education = len(json_data.get("education", [])) > 0
        has_experience = len(json_data.get("experience", [])) > 0
        
        if not has_education and not has_experience:
            errors.append("At least one education entry or experience entry is required")
        
        return len(errors) == 0, errors


# Command-line interface
if __name__ == "__main__":
    import sys
    
    agent = ResumeBuilderAgent(output_dir="./output")
    
    if len(sys.argv) < 2:
        print("""
Resume Builder Agent
Usage: python resume_agent.py <input.json> [output_dir] [formats]

Arguments:
  input.json    - Path to JSON file with resume data
  output_dir    - Output directory (optional, default: ./output)
  formats       - Comma-separated formats (optional, default: html,markdown)
                  Options: html, markdown, json, text

Example:
  python resume_agent.py resume_data.json ./output html,markdown,pdf
        """)
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "./output"
    formats = sys.argv[3].split(",") if len(sys.argv) > 3 else ["html", "markdown"]
    
    try:
        result = agent.build_complete_resume(
            input_file,
            output_dir=output_dir,
            output_formats=formats
        )
        print("\n✓ Resume generation completed successfully!")
        print("\nGenerated files:")
        for fmt, path in result.items():
            print(f"  {fmt}: {path}")
    except FileNotFoundError:
        print(f"Error: Input file '{input_file}' not found")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in '{input_file}'")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)
