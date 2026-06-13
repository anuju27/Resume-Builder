"""
Data models for Resume Builder Agent
Supports both fresher and experienced IT professionals
"""

from dataclasses import dataclass, field
from typing import List, Optional
from enum import Enum


class ProfessionLevel(Enum):
    """Professional experience level"""
    FRESHER = "fresher"
    JUNIOR = "junior"
    MID = "mid-level"
    SENIOR = "senior"


@dataclass
class ContactInfo:
    """Contact information"""
    name: str
    email: str
    phone: str
    location: str
    linkedin: Optional[str] = None
    github: Optional[str] = None
    portfolio: Optional[str] = None


@dataclass
class Education:
    """Education details"""
    degree: str
    institution: str
    field: str
    graduation_year: int
    cgpa: Optional[float] = None
    achievements: Optional[List[str]] = None


@dataclass
class Experience:
    """Work experience"""
    company: str
    position: str
    location: str
    start_date: str  # Format: YYYY-MM or YYYY
    end_date: str  # Format: YYYY-MM or "Present"
    responsibilities: List[str]
    technologies_used: Optional[List[str]] = None
    achievements: Optional[List[str]] = None


@dataclass
class Project:
    """Project details"""
    title: str
    description: str
    technologies: List[str]
    duration: Optional[str] = None
    link: Optional[str] = None
    highlights: Optional[List[str]] = None


@dataclass
class Skill:
    """Technical skill"""
    category: str  # e.g., "Programming Languages", "Frameworks", "Databases"
    skills: List[str]


@dataclass
class Certification:
    """Certification/Course"""
    name: str
    issuing_organization: str
    issue_date: str
    expiration_date: Optional[str] = None
    credential_id: Optional[str] = None


@dataclass
class ResumerData:
    """Main resume data model"""
    contact_info: ContactInfo
    professional_level: ProfessionLevel
    summary: Optional[str] = None
    education: List[Education] = field(default_factory=list)
    experience: List[Experience] = field(default_factory=list)
    projects: List[Project] = field(default_factory=list)
    skills: List[Skill] = field(default_factory=list)
    certifications: List[Certification] = field(default_factory=list)
    languages: Optional[List[str]] = None
    additional_info: Optional[str] = None

    def is_fresher(self) -> bool:
        """Check if profile is for a fresher"""
        return self.professional_level == ProfessionLevel.FRESHER
    
    def years_of_experience(self) -> int:
        """Calculate total years of experience"""
        # Simplified calculation - in production, would parse dates properly
        return len(self.experience)
