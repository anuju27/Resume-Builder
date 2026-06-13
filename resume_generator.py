"""
Resume Template Engine
Generates resume in different formats based on professional level
"""

from typing import Optional
from enum import Enum
from data_models import ResumerData, ProfessionLevel


class ResumeFormat(Enum):
    """Resume output formats"""
    HTML = "html"
    MARKDOWN = "markdown"
    JSON = "json"
    TEXT = "text"


class ResumeTemplate:
    """Base resume template"""
    
    def __init__(self, data: ResumerData):
        self.data = data
    
    def generate(self, format: ResumeFormat = ResumeFormat.HTML) -> str:
        """Generate resume in specified format"""
        if format == ResumeFormat.HTML:
            return self._generate_html()
        elif format == ResumeFormat.MARKDOWN:
            return self._generate_markdown()
        elif format == ResumeFormat.JSON:
            return self._generate_json()
        elif format == ResumeFormat.TEXT:
            return self._generate_text()
    
    def _generate_html(self) -> str:
        """Generate HTML resume"""
        raise NotImplementedError
    
    def _generate_markdown(self) -> str:
        """Generate Markdown resume"""
        raise NotImplementedError
    
    def _generate_json(self) -> str:
        """Generate JSON resume"""
        raise NotImplementedError
    
    def _generate_text(self) -> str:
        """Generate plain text resume"""
        raise NotImplementedError


class FresherResumeTemplate(ResumeTemplate):
    """Template optimized for freshers/entry-level professionals"""
    
    def _generate_html(self) -> str:
        """Generate HTML resume for fresher"""
        contact = self.data.contact_info
        
        html = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>{contact.name} - Resume</title>
            <style>
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 900px;
                    margin: 0 auto;
                    padding: 20px;
                    background-color: #f4f4f4;
                }}
                .container {{
                    background-color: white;
                    padding: 40px;
                    border-radius: 5px;
                    box-shadow: 0 0 10px rgba(0,0,0,0.1);
                }}
                .header {{
                    text-align: center;
                    margin-bottom: 30px;
                    border-bottom: 3px solid #2c3e50;
                    padding-bottom: 20px;
                }}
                .header h1 {{
                    margin: 0;
                    font-size: 2.5em;
                    color: #2c3e50;
                }}
                .header .contact {{
                    font-size: 0.9em;
                    color: #666;
                    margin-top: 10px;
                }}
                .section {{
                    margin-bottom: 30px;
                }}
                .section-title {{
                    font-size: 1.3em;
                    font-weight: bold;
                    color: #2c3e50;
                    margin-bottom: 15px;
                    border-bottom: 2px solid #3498db;
                    padding-bottom: 8px;
                }}
                .entry {{
                    margin-bottom: 20px;
                }}
                .entry-header {{
                    display: flex;
                    justify-content: space-between;
                    align-items: baseline;
                    margin-bottom: 5px;
                }}
                .entry-title {{
                    font-weight: bold;
                    font-size: 1.1em;
                    color: #2c3e50;
                }}
                .entry-meta {{
                    color: #666;
                    font-size: 0.95em;
                }}
                .entry-description {{
                    color: #555;
                    margin-top: 8px;
                    padding-left: 20px;
                }}
                .skills-grid {{
                    display: grid;
                    grid-template-columns: repeat(2, 1fr);
                    gap: 15px;
                }}
                .skill-category {{
                    background-color: #ecf0f1;
                    padding: 15px;
                    border-radius: 5px;
                }}
                .skill-category-title {{
                    font-weight: bold;
                    color: #2c3e50;
                    margin-bottom: 8px;
                }}
                .skill-list {{
                    display: flex;
                    flex-wrap: wrap;
                    gap: 8px;
                }}
                .skill-badge {{
                    background-color: #3498db;
                    color: white;
                    padding: 5px 12px;
                    border-radius: 20px;
                    font-size: 0.9em;
                }}
                ul {{
                    margin: 10px 0;
                    padding-left: 20px;
                }}
                li {{
                    margin-bottom: 5px;
                }}
                .summary {{
                    background-color: #ecf0f1;
                    padding: 15px;
                    border-left: 4px solid #3498db;
                    border-radius: 3px;
                    font-style: italic;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>{contact.name}</h1>
                    <div class="contact">
                        <span>{contact.email}</span> | 
                        <span>{contact.phone}</span> | 
                        <span>{contact.location}</span>
        """
        
        if contact.github:
            html += f"| <span><a href='{contact.github}'>GitHub</a></span> "
        if contact.linkedin:
            html += f"| <span><a href='{contact.linkedin}'>LinkedIn</a></span> "
        
        html += """
                    </div>
                </div>
        """
        
        # Professional Summary
        if self.data.summary:
            html += f"""
                <div class="section">
                    <div class="section-title">Professional Summary</div>
                    <div class="summary">{self.data.summary}</div>
                </div>
            """
        
        # Education (Most important for freshers)
        if self.data.education:
            html += """
                <div class="section">
                    <div class="section-title">Education</div>
            """
            for edu in self.data.education:
                html += f"""
                    <div class="entry">
                        <div class="entry-header">
                            <div class="entry-title">{edu.degree} in {edu.field}</div>
                            <div class="entry-meta">{edu.graduation_year}</div>
                        </div>
                        <div class="entry-meta">{edu.institution}</div>
                """
                if edu.cgpa:
                    html += f"<div class='entry-meta'>CGPA: {edu.cgpa}/10.0</div>"
                if edu.achievements:
                    html += "<ul>"
                    for achievement in edu.achievements:
                        html += f"<li>{achievement}</li>"
                    html += "</ul>"
                html += "</div>"
            html += "</div>"
        
        # Projects (Important for freshers)
        if self.data.projects:
            html += """
                <div class="section">
                    <div class="section-title">Projects</div>
            """
            for project in self.data.projects:
                html += f"""
                    <div class="entry">
                        <div class="entry-header">
                            <div class="entry-title">{project.title}</div>
                        </div>
                        <div class="entry-meta">Technologies: {', '.join(project.technologies)}</div>
                        <div class="entry-description">{project.description}</div>
                """
                if project.highlights:
                    html += "<ul>"
                    for highlight in project.highlights:
                        html += f"<li>{highlight}</li>"
                    html += "</ul>"
                html += "</div>"
            html += "</div>"
        
        # Skills
        if self.data.skills:
            html += """
                <div class="section">
                    <div class="section-title">Skills</div>
                    <div class="skills-grid">
            """
            for skill_group in self.data.skills:
                html += f"""
                        <div class="skill-category">
                            <div class="skill-category-title">{skill_group.category}</div>
                            <div class="skill-list">
                """
                for skill in skill_group.skills:
                    html += f"<span class='skill-badge'>{skill}</span>"
                html += """
                            </div>
                        </div>
                """
            html += """
                    </div>
                </div>
            """
        
        # Certifications (if any)
        if self.data.certifications:
            html += """
                <div class="section">
                    <div class="section-title">Certifications</div>
            """
            for cert in self.data.certifications:
                html += f"""
                    <div class="entry">
                        <div class="entry-title">{cert.name}</div>
                        <div class="entry-meta">{cert.issuing_organization} • {cert.issue_date}</div>
                    </div>
                """
            html += "</div>"
        
        html += """
            </div>
        </body>
        </html>
        """
        return html
    
    def _generate_markdown(self) -> str:
        """Generate Markdown resume for fresher"""
        contact = self.data.contact_info
        md = f"""# {contact.name}

**{contact.email}** | **{contact.phone}** | **{contact.location}**
"""
        
        if contact.linkedin or contact.github:
            md += "**"
            if contact.linkedin:
                md += f"[LinkedIn]({contact.linkedin}) | "
            if contact.github:
                md += f"[GitHub]({contact.github})"
            md += "**\n\n"
        
        if self.data.summary:
            md += f"""## Professional Summary
{self.data.summary}

"""
        
        if self.data.education:
            md += "## Education\n"
            for edu in self.data.education:
                md += f"**{edu.degree}** in {edu.field} | {edu.graduation_year}\n"
                md += f"{edu.institution}\n"
                if edu.cgpa:
                    md += f"*CGPA: {edu.cgpa}/10.0*\n"
                if edu.achievements:
                    for achievement in edu.achievements:
                        md += f"- {achievement}\n"
                md += "\n"
        
        if self.data.projects:
            md += "## Projects\n"
            for project in self.data.projects:
                md += f"### {project.title}\n"
                md += f"**Technologies:** {', '.join(project.technologies)}\n"
                md += f"{project.description}\n"
                if project.highlights:
                    for highlight in project.highlights:
                        md += f"- {highlight}\n"
                md += "\n"
        
        if self.data.skills:
            md += "## Skills\n"
            for skill_group in self.data.skills:
                md += f"**{skill_group.category}:** {', '.join(skill_group.skills)}\n"
            md += "\n"
        
        if self.data.certifications:
            md += "## Certifications\n"
            for cert in self.data.certifications:
                md += f"- **{cert.name}** - {cert.issuing_organization} ({cert.issue_date})\n"
        
        return md
    
    def _generate_json(self) -> str:
        """Generate JSON resume"""
        import json
        from dataclasses import asdict
        return json.dumps(asdict(self.data), indent=2, default=str)
    
    def _generate_text(self) -> str:
        """Generate plain text resume"""
        contact = self.data.contact_info
        
        text = f"""
{'=' * 80}
{contact.name.upper()}
{'=' * 80}

Contact Information:
  Email: {contact.email}
  Phone: {contact.phone}
  Location: {contact.location}
"""
        
        if contact.linkedin:
            text += f"  LinkedIn: {contact.linkedin}\n"
        if contact.github:
            text += f"  GitHub: {contact.github}\n"
        
        if self.data.summary:
            text += f"""
Professional Summary:
{self.data.summary}
"""
        
        if self.data.education:
            text += f"""
{'=' * 80}
EDUCATION
{'=' * 80}
"""
            for edu in self.data.education:
                text += f"""{edu.degree} in {edu.field}
{edu.institution} | {edu.graduation_year}
"""
                if edu.cgpa:
                    text += f"CGPA: {edu.cgpa}/10.0\n"
                if edu.achievements:
                    for achievement in edu.achievements:
                        text += f"  • {achievement}\n"
                text += "\n"
        
        if self.data.skills:
            text += f"""
{'=' * 80}
SKILLS
{'=' * 80}
"""
            for skill_group in self.data.skills:
                text += f"{skill_group.category}: {', '.join(skill_group.skills)}\n"
        
        return text


class ExperiencedResumeTemplate(ResumeTemplate):
    """Template optimized for experienced professionals"""
    
    def _generate_html(self) -> str:
        """Generate HTML resume for experienced professional"""
        contact = self.data.contact_info
        
        html = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>{contact.name} - Resume</title>
            <style>
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    line-height: 1.5;
                    color: #2c3e50;
                    max-width: 950px;
                    margin: 0 auto;
                    padding: 15px;
                    background-color: #f5f5f5;
                }}
                .container {{
                    background-color: white;
                    padding: 35px;
                    box-shadow: 0 0 15px rgba(0,0,0,0.1);
                }}
                .header {{
                    margin-bottom: 25px;
                    border-bottom: 2px solid #34495e;
                    padding-bottom: 15px;
                }}
                .header h1 {{
                    margin: 0 0 8px 0;
                    font-size: 2.2em;
                    color: #1a252f;
                }}
                .header .contact {{
                    font-size: 0.85em;
                    color: #555;
                }}
                .section {{
                    margin-bottom: 25px;
                }}
                .section-title {{
                    font-size: 1.2em;
                    font-weight: bold;
                    color: #1a252f;
                    margin-bottom: 12px;
                    border-bottom: 1px solid #bdc3c7;
                    padding-bottom: 6px;
                    text-transform: uppercase;
                    letter-spacing: 1px;
                }}
                .entry {{
                    margin-bottom: 18px;
                    padding-left: 10px;
                }}
                .entry-header {{
                    display: flex;
                    justify-content: space-between;
                    margin-bottom: 3px;
                }}
                .entry-title {{
                    font-weight: 600;
                    font-size: 1em;
                    color: #1a252f;
                }}
                .entry-meta {{
                    color: #666;
                    font-size: 0.9em;
                }}
                .entry-company {{
                    font-weight: 500;
                    color: #555;
                    font-size: 0.95em;
                }}
                .entry-content {{
                    margin-top: 8px;
                    color: #444;
                }}
                .tech-tags {{
                    margin-top: 6px;
                    display: flex;
                    flex-wrap: wrap;
                    gap: 6px;
                }}
                .tech-tag {{
                    background-color: #ecf0f1;
                    padding: 3px 10px;
                    border-radius: 12px;
                    font-size: 0.85em;
                    color: #34495e;
                }}
                .skills-grid {{
                    display: grid;
                    grid-template-columns: repeat(3, 1fr);
                    gap: 15px;
                }}
                .skill-category {{
                    background-color: #f8f9fa;
                    padding: 12px;
                    border-left: 3px solid #3498db;
                }}
                .skill-category-title {{
                    font-weight: 600;
                    color: #1a252f;
                    margin-bottom: 6px;
                    font-size: 0.95em;
                }}
                .skill-list {{
                    font-size: 0.9em;
                    line-height: 1.6;
                    color: #555;
                }}
                .summary {{
                    background-color: #f0f7ff;
                    padding: 12px;
                    border-left: 4px solid #3498db;
                    color: #333;
                    line-height: 1.6;
                }}
                ul {{
                    margin: 8px 0;
                    padding-left: 18px;
                }}
                li {{
                    margin-bottom: 4px;
                    line-height: 1.5;
                }}
                a {{
                    color: #3498db;
                    text-decoration: none;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>{contact.name}</h1>
                    <div class="contact">
                        {contact.email} | {contact.phone} | {contact.location}
        """
        
        if contact.github or contact.linkedin or contact.portfolio:
            html += " | "
            if contact.linkedin:
                html += f"<a href='{contact.linkedin}'>LinkedIn</a> "
            if contact.github:
                html += f"<a href='{contact.github}'>GitHub</a> "
            if contact.portfolio:
                html += f"<a href='{contact.portfolio}'>Portfolio</a>"
        
        html += """
                    </div>
                </div>
        """
        
        # Professional Summary
        if self.data.summary:
            html += f"""
                <div class="section">
                    <div class="section-title">Professional Summary</div>
                    <div class="summary">{self.data.summary}</div>
                </div>
            """
        
        # Work Experience (Most important for experienced)
        if self.data.experience:
            html += """
                <div class="section">
                    <div class="section-title">Professional Experience</div>
            """
            for exp in self.data.experience:
                html += f"""
                    <div class="entry">
                        <div class="entry-header">
                            <div>
                                <div class="entry-title">{exp.position}</div>
                                <div class="entry-company">{exp.company} • {exp.location}</div>
                            </div>
                            <div class="entry-meta">{exp.start_date} - {exp.end_date}</div>
                        </div>
                """
                
                if exp.responsibilities:
                    html += "<ul>"
                    for resp in exp.responsibilities:
                        html += f"<li>{resp}</li>"
                    html += "</ul>"
                
                if exp.technologies_used:
                    html += f"""
                    <div class="tech-tags">
                """
                    for tech in exp.technologies_used:
                        html += f"<span class='tech-tag'>{tech}</span>"
                    html += "</div>"
                
                if exp.achievements:
                    html += "<div class='entry-content'><strong>Key Achievements:</strong><ul>"
                    for achievement in exp.achievements:
                        html += f"<li>{achievement}</li>"
                    html += "</ul></div>"
                
                html += "</div>"
            html += "</div>"
        
        # Skills (organized by category)
        if self.data.skills:
            html += """
                <div class="section">
                    <div class="section-title">Technical Skills</div>
                    <div class="skills-grid">
            """
            for skill_group in self.data.skills:
                html += f"""
                        <div class="skill-category">
                            <div class="skill-category-title">{skill_group.category}</div>
                            <div class="skill-list">
                                {', '.join(skill_group.skills)}
                            </div>
                        </div>
                """
            html += """
                    </div>
                </div>
            """
        
        # Projects (if significant)
        if self.data.projects:
            html += """
                <div class="section">
                    <div class="section-title">Notable Projects</div>
            """
            for project in self.data.projects:
                html += f"""
                    <div class="entry">
                        <div class="entry-title">{project.title}</div>
                """
                if project.description:
                    html += f"<div class='entry-content'>{project.description}</div>"
                if project.technologies:
                    html += f"""
                    <div class="tech-tags">
                """
                    for tech in project.technologies:
                        html += f"<span class='tech-tag'>{tech}</span>"
                    html += "</div>"
                html += "</div>"
            html += "</div>"
        
        # Education
        if self.data.education:
            html += """
                <div class="section">
                    <div class="section-title">Education</div>
            """
            for edu in self.data.education:
                html += f"""
                    <div class="entry">
                        <div class="entry-header">
                            <div>
                                <div class="entry-title">{edu.degree} in {edu.field}</div>
                                <div class="entry-company">{edu.institution}</div>
                            </div>
                            <div class="entry-meta">{edu.graduation_year}</div>
                        </div>
                    </div>
                """
            html += "</div>"
        
        # Certifications
        if self.data.certifications:
            html += """
                <div class="section">
                    <div class="section-title">Certifications & Credentials</div>
            """
            for cert in self.data.certifications:
                html += f"""
                    <div class="entry">
                        <div class="entry-title">{cert.name}</div>
                        <div class="entry-company">{cert.issuing_organization} • {cert.issue_date}</div>
                    </div>
                """
            html += "</div>"
        
        html += """
            </div>
        </body>
        </html>
        """
        return html
    
    def _generate_markdown(self) -> str:
        """Generate Markdown resume for experienced professional"""
        contact = self.data.contact_info
        md = f"""# {contact.name}

{contact.email} | {contact.phone} | {contact.location}
"""
        
        if contact.linkedin or contact.github:
            md += "**"
            if contact.linkedin:
                md += f"[LinkedIn]({contact.linkedin}) | "
            if contact.github:
                md += f"[GitHub]({contact.github})"
            md += "**\n\n"
        
        if self.data.summary:
            md += f"""## Professional Summary
{self.data.summary}

"""
        
        if self.data.experience:
            md += "## Professional Experience\n"
            for exp in self.data.experience:
                md += f"""### {exp.position}
**{exp.company}** | {exp.location} | {exp.start_date} - {exp.end_date}

"""
                if exp.responsibilities:
                    for resp in exp.responsibilities:
                        md += f"- {resp}\n"
                if exp.technologies_used:
                    md += f"**Technologies:** {', '.join(exp.technologies_used)}\n"
                md += "\n"
        
        if self.data.skills:
            md += "## Technical Skills\n"
            for skill_group in self.data.skills:
                md += f"**{skill_group.category}:** {', '.join(skill_group.skills)}\n"
            md += "\n"
        
        if self.data.education:
            md += "## Education\n"
            for edu in self.data.education:
                md += f"**{edu.degree}** in {edu.field} | {edu.institution} | {edu.graduation_year}\n"
        
        return md
    
    def _generate_json(self) -> str:
        """Generate JSON resume"""
        import json
        from dataclasses import asdict
        return json.dumps(asdict(self.data), indent=2, default=str)
    
    def _generate_text(self) -> str:
        """Generate plain text resume"""
        contact = self.data.contact_info
        text = f"""
{'=' * 90}
{contact.name.upper()}
{'=' * 90}

{contact.email} | {contact.phone} | {contact.location}

"""
        
        if self.data.summary:
            text += f"""{self.data.summary}

"""
        
        if self.data.experience:
            text += f"""{'=' * 90}
PROFESSIONAL EXPERIENCE
{'=' * 90}
"""
            for exp in self.data.experience:
                text += f"""{exp.position}
{exp.company} | {exp.location} | {exp.start_date} - {exp.end_date}

"""
                if exp.responsibilities:
                    for resp in exp.responsibilities:
                        text += f"  • {resp}\n"
                text += "\n"
        
        if self.data.skills:
            text += f"""
{'=' * 90}
TECHNICAL SKILLS
{'=' * 90}
"""
            for skill_group in self.data.skills:
                text += f"{skill_group.category}: {', '.join(skill_group.skills)}\n"
        
        return text


class ResumeBuilder:
    """Factory class to create appropriate resume template"""
    
    @staticmethod
    def build(data: ResumerData, output_format: ResumeFormat = ResumeFormat.HTML) -> str:
        """Build resume based on professional level"""
        if data.is_fresher():
            template = FresherResumeTemplate(data)
        else:
            template = ExperiencedResumeTemplate(data)
        
        return template.generate(output_format)
