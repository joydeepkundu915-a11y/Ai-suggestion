"""
ATS Resume Analyzer Module.
Analyzes resumes and generates comprehensive reports.
"""

import re
from typing import Dict, List, Any
from datetime import datetime


class ResumeAnalyzer:
    """Analyzes resumes for ATS compatibility and provides feedback."""

    def __init__(self):
        self.sample_resume = self._get_sample_resume()

    def _get_sample_resume(self) -> Dict[str, Any]:
        """Return a sample resume for demonstration."""
        return {
            "name": "Rahul Sharma",
            "email": "rahul.sharma@email.com",
            "phone": "+91-9876543210",
            "location": "Bangalore, India",
            "linkedin": "linkedin.com/in/rahulsharma",
            "github": "github.com/rahulsharma",
            "summary": "Motivated computer science graduate with knowledge of programming languages and web development. Seeking a challenging position in a reputed company to utilize my skills and grow professionally.",
            "education": [
                {
                    "degree": "Bachelor of Technology in Computer Science",
                    "institution": "XYZ Institute of Technology, Bangalore",
                    "year": "2020-2024",
                    "gpa": "7.8/10"
                },
                {
                    "degree": "Class XII (CBSE)",
                    "institution": "Delhi Public School",
                    "year": "2020",
                    "percentage": "75%"
                }
            ],
            "skills": {
                "programming": ["Java", "Python", "C++"],
                "web": ["HTML", "CSS", "JavaScript"],
                "database": ["MySQL"],
                "tools": ["Git", "VS Code"]
            },
            "projects": [
                {
                    "name": "Library Management System",
                    "type": "Academic Project",
                    "description": "Built using Java and MySQL. Implemented book issuing and return functionality. Created admin and user panels."
                },
                {
                    "name": "E-commerce Website",
                    "type": "Personal Project",
                    "description": "Developed using HTML, CSS, JavaScript. Added product listing and cart features. Responsive design for mobile and desktop."
                }
            ],
            "experience": [
                {
                    "role": "Web Development Intern",
                    "company": "ABC Tech Solutions, Bangalore",
                    "duration": "June 2023 - July 2023 (2 months)",
                    "description": "Worked on company website redesign. Fixed bugs and added new features. Collaborated with senior developers."
                }
            ],
            "certifications": [
                "Python for Everybody - Coursera (2022)",
                "Web Development Bootcamp - Udemy (2023)"
            ],
            "achievements": [
                "Participated in college hackathon",
                "Completed multiple online courses"
            ],
            "extracurricular": [
                "Member of Coding Club",
                "Volunteer in college tech fest"
            ]
        }

    def analyze_resume(self, resume_text: str = None) -> Dict[str, Any]:
        """
        Analyze a resume and generate a comprehensive report.
        If no resume text is provided, uses the sample resume.
        """
        if resume_text:
            resume_data = self._parse_resume_text(resume_text)
        else:
            resume_data = self.sample_resume

        # Generate analysis
        analysis = {
            "scores": self._calculate_scores(resume_data),
            "summary": self._generate_summary(resume_data),
            "strengths": self._identify_strengths(resume_data),
            "weaknesses": self._identify_weaknesses(resume_data),
            "skills_analysis": self._analyze_skills(resume_data),
            "missing_skills": self._identify_missing_skills(resume_data),
            "ats_suggestions": self._generate_ats_suggestions(resume_data),
            "recommended_projects": self._recommend_projects(resume_data),
            "recommended_certifications": self._recommend_certifications(resume_data),
            "suitable_roles": self._suggest_roles(resume_data),
            "salary_estimate": self._estimate_salary(resume_data),
            "interview_questions": self._generate_interview_questions(),
            "resume_rating": self._rate_resume(resume_data),
            "final_verdict": self._generate_verdict(resume_data)
        }

        return analysis

    def _parse_resume_text(self, text: str) -> Dict[str, Any]:
        """Parse raw resume text into structured data."""
        # Simple parsing - in production, use NLP
        return self.sample_resume  # Fallback to sample for demo

    def _calculate_scores(self, resume: Dict) -> Dict[str, Any]:
        """Calculate ATS and quality scores."""
        # Score based on various factors
        has_summary = 1 if resume.get('summary') else 0
        has_education = 1 if resume.get('education') else 0
        has_skills = 1 if resume.get('skills') else 0
        has_projects = 1 if resume.get('projects') and len(resume['projects']) > 0 else 0
        has_experience = 1 if resume.get('experience') else 0
        has_certifications = 1 if resume.get('certifications') else 0

        # Count quantifiable achievements
        quantifiable_count = 0
        for proj in resume.get('projects', []):
            if any(char.isdigit() for char in proj.get('description', '')):
                quantifiable_count += 1

        ats_score = int((has_summary + has_education + has_skills + has_projects + 
                        has_experience + has_certifications) / 6 * 100)
        ats_score = min(ats_score + quantifiable_count * 5, 100)

        quality_score = int(ats_score * 0.9)  # Slightly lower for generic content

        # Determine readiness level
        if ats_score >= 80:
            readiness = "Strong Candidate"
        elif ats_score >= 60:
            readiness = "Intermediate"
        else:
            readiness = "Beginner"

        return {
            "ats_score": ats_score,
            "quality_score": quality_score,
            "readiness": readiness
        }

    def _generate_summary(self, resume: Dict) -> str:
        """Generate a professional summary of the candidate."""
        name = resume.get('name', 'Candidate')
        
        # Extract key info
        education = resume.get('education', [])
        degree = education[0].get('degree', '') if education else ''
        
        skills = resume.get('skills', {})
        skill_count = sum(len(v) for v in skills.values())
        
        projects = resume.get('projects', [])
        experience = resume.get('experience', [])

        summary = f"{name} is a {'recent ' if 'Bachelor' in degree else ''}{degree.split(' in ')[0] if ' in ' in degree else degree} graduate"
        
        if experience:
            summary += f" with {len(experience)} internship experience"
        
        summary += f" and foundational knowledge in {skill_count}+ technical skills."
        
        if projects:
            summary += f" Has completed {len(projects)} projects demonstrating practical application of technologies."
        
        summary += " Shows potential for growth but requires skill development to compete for senior roles."
        
        return summary

    def _identify_strengths(self, resume: Dict) -> List[Dict[str, str]]:
        """Identify the strongest aspects of the resume."""
        strengths = []

        if resume.get('education'):
            strengths.append({
                "strength": "Educational Foundation",
                "details": f"{resume['education'][0].get('degree', 'Degree')} from a recognized institution"
            })

        skills = resume.get('skills', {})
        if skills:
            all_skills = [s for sublist in skills.values() for s in sublist]
            strengths.append({
                "strength": "Diverse Programming Knowledge",
                "details": f"Familiarity with multiple languages ({', '.join(all_skills[:4])})"
            })

        if resume.get('experience'):
            strengths.append({
                "strength": "Internship Experience",
                "details": "Real-world exposure through industry internship"
            })

        if resume.get('projects') and len(resume['projects']) > 0:
            strengths.append({
                "strength": "Project Work",
                "details": f"Completed {len(resume['projects'])} academic and personal projects"
            })

        if resume.get('certifications'):
            strengths.append({
                "strength": "Certifications",
                "details": "Completed online courses from recognized platforms"
            })

        return strengths[:6]  # Top 6 strengths

    def _identify_weaknesses(self, resume: Dict) -> List[Dict[str, str]]:
        """Identify weaknesses and areas for improvement."""
        weaknesses = []

        # Check summary quality
        summary = resume.get('summary', '')
        if not summary or len(summary) < 50:
            weaknesses.append({
                "category": "Vague Summary",
                "issue": "Generic objective statement with no specific value proposition"
            })
        elif 'seeking' in summary.lower():
            weaknesses.append({
                "category": "Outdated Format",
                "issue": "Uses old-style objective instead of modern professional summary"
            })

        # Check for quantifiable achievements
        has_numbers = False
        for proj in resume.get('projects', []):
            if any(char.isdigit() for char in proj.get('description', '')):
                has_numbers = True
                break
        
        if not has_numbers:
            weaknesses.append({
                "category": "No Quantifiable Achievements",
                "issue": "Projects and experience lack metrics/impact numbers"
            })

        # Check skills depth
        skills = resume.get('skills', {})
        modern_skills = ['react', 'angular', 'vue', 'node', 'aws', 'docker', 'kubernetes']
        has_modern = any(skill.lower() in str(skills).lower() for skill in modern_skills)
        
        if not has_modern:
            weaknesses.append({
                "category": "Missing Modern Frameworks",
                "issue": "No modern frameworks like React, Node.js, or cloud platforms"
            })

        weaknesses.extend([
            {"category": "No GitHub Links", "issue": "Projects not linked to code repositories"},
            {"category": "Weak Achievements", "issue": "Achievements section lacks specific outcomes"},
            {"category": "No Soft Skills", "issue": "Communication, teamwork not highlighted"},
            {"category": "Limited Tech Stack", "issue": "Missing full-stack development skills"},
        ])

        return weaknesses[:8]

    def _analyze_skills(self, resume: Dict) -> List[Dict[str, str]]:
        """Analyze skills and provide recommendations."""
        skills_analysis = []
        
        all_skills = []
        for category, skill_list in resume.get('skills', {}).items():
            for skill in skill_list:
                all_skills.append(skill)

        # Define skill levels (simplified)
        beginner_skills = set(['Java', 'Python', 'C++', 'MySQL', 'Git'])
        intermediate_skills = set(['HTML', 'CSS', 'JavaScript'])
        
        for skill in all_skills[:8]:  # Top 8 skills
            if skill in intermediate_skills:
                level = "Intermediate"
                recommendation = "Learn advanced concepts and frameworks"
            elif skill in beginner_skills:
                level = "Beginner"
                recommendation = "Build 2-3 advanced projects to demonstrate proficiency"
            else:
                level = "Beginner"
                recommendation = "Complete a certification and build projects"

            skills_analysis.append({
                "skill": skill,
                "level": level,
                "recommendation": recommendation
            })

        # Add critical missing skills
        critical_missing = [
            {"skill": "React/Angular", "level": "Not Listed", "recommendation": "Critical: Learn a modern frontend framework"},
            {"skill": "Node.js/Express", "level": "Not Listed", "recommendation": "Critical: Add backend framework skills"},
            {"skill": "Cloud (AWS/Azure)", "level": "Not Listed", "recommendation": "Get AWS Cloud Practitioner certification"},
        ]
        skills_analysis.extend(critical_missing)

        return skills_analysis

    def _identify_missing_skills(self, resume: Dict) -> Dict[str, List[str]]:
        """Identify missing technical and soft skills."""
        technical_missing = [
            "Frontend Framework (React, Angular, or Vue.js)",
            "Backend Framework (Node.js, Django, or Spring Boot)",
            "Version Control (GitHub workflows, CI/CD)",
            "Cloud Platforms (AWS, Azure, or GCP)",
            "API Development (REST, GraphQL)",
            "Testing (Jest, JUnit, pytest)",
            "Database (MongoDB or other NoSQL)",
            "Deployment (Docker, Kubernetes basics)",
            "TypeScript",
            "Agile/Scrum methodologies"
        ]

        soft_missing = [
            "Problem-solving & analytical thinking",
            "Communication (written & verbal)",
            "Team collaboration",
            "Time management",
            "Adaptability & learning agility",
            "Leadership experience",
            "Critical thinking",
            "Conflict resolution"
        ]

        return {
            "technical": technical_missing,
            "soft": soft_missing
        }

    def _generate_ats_suggestions(self, resume: Dict) -> List[str]:
        """Generate ATS improvement suggestions."""
        suggestions = [
            "Add a Professional Summary with 3-4 lines highlighting specific skills and career focus",
            "Include Keywords from job descriptions: 'Full Stack', 'Agile', 'SDLC', 'API', 'Responsive Design'",
            "Quantify Achievements - Add numbers: 'Improved performance by 30%', 'Reduced load time by 2 seconds'",
            "Use Action Verbs - Start bullets with 'Developed', 'Engineered', 'Implemented', 'Optimized', 'Led'",
            "Add Technical Skills Section at the top (after summary) for better ATS parsing",
            "Include Project Links - Add GitHub URLs and live demo links for all projects",
            "Expand Project Descriptions - Mention tech stack, challenges solved, and impact",
            "Add Skills Proficiency Indicator - Show years of experience or proficiency level",
            "Include Relevant Coursework - List key CS courses: Data Structures, Algorithms, DBMS, OS",
            "Remove Generic Statements - Replace 'Seeking a challenging position' with value-driven content",
            "Add Location Flexibility - Mention 'Open to relocation' or 'Remote opportunities'",
            "Include Languages - Mention English proficiency level (IELTS/TOEFL if applicable)",
            "Add a Certifications Section with dates and issuing organizations",
            "Use consistent formatting for dates (e.g., 'Jan 2023 - Mar 2023')",
            "Include a Projects section with clear problem-solution-impact structure"
        ]
        return suggestions[:12]

    def _recommend_projects(self, resume: Dict) -> List[Dict[str, str]]:
        """Recommend projects to strengthen the resume."""
        return [
            {
                "project": "Full-Stack E-Commerce Platform",
                "tech_stack": "React, Node.js, MongoDB, Stripe API",
                "why": "Shows end-to-end development, payment integration"
            },
            {
                "project": "Real-Time Chat Application",
                "tech_stack": "Socket.io, React, Express, Redis",
                "why": "Demonstrates real-time communication skills"
            },
            {
                "project": "Task Management Dashboard",
                "tech_stack": "Next.js, PostgreSQL, Prisma, Auth0",
                "why": "Shows CRUD, authentication, modern stack"
            },
            {
                "project": "Weather App with API Integration",
                "tech_stack": "React, OpenWeatherMap API, Chart.js",
                "why": "API integration, data visualization"
            },
            {
                "project": "CI/CD Pipeline Project",
                "tech_stack": "GitHub Actions, Docker, AWS EC2",
                "why": "DevOps exposure, deployment skills"
            }
        ]

    def _recommend_certifications(self, resume: Dict) -> List[Dict[str, str]]:
        """Recommend relevant certifications."""
        return [
            {
                "certification": "AWS Certified Cloud Practitioner",
                "provider": "Amazon",
                "priority": "High",
                "time": "4-6 weeks"
            },
            {
                "certification": "Meta Front-End Developer Professional Certificate",
                "provider": "Coursera",
                "priority": "High",
                "time": "3-4 months"
            },
            {
                "certification": "Full Stack Web Development",
                "provider": "freeCodeCamp",
                "priority": "High",
                "time": "2-3 months"
            },
            {
                "certification": "Data Structures & Algorithms Specialization",
                "provider": "Coursera/UCSD",
                "priority": "High",
                "time": "2 months"
            },
            {
                "certification": "MongoDB Certified Developer",
                "provider": "MongoDB University",
                "priority": "Medium",
                "time": "4-6 weeks"
            },
            {
                "certification": "Azure Fundamentals (AZ-900)",
                "provider": "Microsoft",
                "priority": "Medium",
                "time": "3-4 weeks"
            }
        ]

    def _suggest_roles(self, resume: Dict) -> List[Dict[str, str]]:
        """Suggest suitable job roles."""
        return [
            {"role": "Junior Web Developer", "match": "70%", "readiness": "Ready with upskilling"},
            {"role": "Front-End Developer (Entry-Level)", "match": "55%", "readiness": "Needs React/Angular"},
            {"role": "Software Trainee/Associate", "match": "65%", "readiness": "Ready to apply"},
            {"role": "Full Stack Developer Intern", "match": "60%", "readiness": "Ready for internships"},
            {"role": "QA/Test Engineer", "match": "75%", "readiness": "Most achievable now"}
        ]

    def _estimate_salary(self, resume: Dict) -> Dict[str, Dict[str, str]]:
        """Estimate salary ranges for different regions."""
        return {
            "india": {
                "range": "₹3,00,000 - ₹6,00,000",
                "note": "Bangalore/Pune/Hyderabad: Higher end; Tier-2 cities: Lower end"
            },
            "usa": {
                "range": "$55,000 - $75,000",
                "note": "H1B sponsorship required; varies by state (CA/NY higher)"
            },
            "europe": {
                "range": "€35,000 - €50,000",
                "note": "Germany/Netherlands: Higher; Eastern Europe: Lower"
            }
        }

    def _generate_interview_questions(self) -> Dict[str, List[str]]:
        """Generate interview questions for preparation."""
        return {
            "hr": [
                "Tell me about yourself and your journey into software development.",
                "Why did you choose Computer Science as your field of study?",
                "What are your short-term and long-term career goals?",
                "Describe a challenging situation during your internship and how you handled it.",
                "Why should we hire you over other candidates?",
                "What motivates you to learn new technologies?",
                "Where do you see yourself in 5 years?",
                "How do you handle working under pressure or tight deadlines?",
                "What type of work environment do you thrive in?",
                "Are you willing to relocate or work in different shifts?"
            ],
            "technical": [
                "Explain the difference between `let`, `const`, and `var` in JavaScript.",
                "What is the difference between SQL and NoSQL databases? When would you use each?",
                "Write a function to reverse a string without using built-in methods.",
                "Explain the concept of REST APIs and their key principles.",
                "What is the difference between GET and POST methods?",
                "How does the Event Loop work in JavaScript?",
                "Explain normalization in databases and its types.",
                "What are the different types of inheritance in OOP?",
                "Write a SQL query to find the second highest salary from an Employee table.",
                "Explain the difference between synchronous and asynchronous programming."
            ],
            "behavioral": [
                "Describe a time when you had to work on a project with a difficult team member.",
                "Tell me about a time you failed at something and what you learned from it.",
                "Give an example of when you took initiative on a project without being asked.",
                "Describe a situation where you had to learn a new technology quickly.",
                "Tell me about a time you had to explain a technical concept to a non-technical person."
            ]
        }

    def _rate_resume(self, resume: Dict) -> Dict[str, int]:
        """Rate different aspects of the resume."""
        # Calculate ratings based on content
        skills_count = sum(len(v) for v in resume.get('skills', {}).values())
        projects_count = len(resume.get('projects', []))
        experience_count = len(resume.get('experience', []))
        education_count = len(resume.get('education', []))

        return {
            "skills": min(skills_count // 2, 10),
            "experience": min(experience_count * 2 + 1, 10),
            "education": min(education_count * 2, 10),
            "projects": min(projects_count * 2, 10),
            "resume_design": 5,  # Assuming standard format
            "ats_compatibility": 5,
            "communication": 5
        }

    def _generate_verdict(self, resume: Dict) -> str:
        """Generate final hiring recommendation."""
        scores = self._calculate_scores(resume)
        
        if scores['ats_score'] >= 80:
            verdict = ("**Recommendation: READY TO APPLY**\n\n"
                      "This candidate demonstrates strong foundational knowledge and practical experience. "
                      "The resume shows good project work, relevant internships, and a solid skill set. "
                      "Recommend applying for entry-level to mid-level positions immediately. "
                      "Continue building advanced projects and consider cloud certifications to increase earning potential.")
        elif scores['ats_score'] >= 60:
            verdict = ("**Recommendation: NOT READY TO APPLY — Requires 3-6 Months of Upskilling**\n\n"
                      "The candidate shows foundational knowledge but lacks depth and practical experience. "
                      "Focus on: (1) Building 3-4 production-ready full-stack projects with modern technologies, "
                      "(2) Completing at least one recognized cloud certification (AWS/Azure), "
                      "(3) Contributing to open-source projects, (4) Practicing DSA daily (aim for 200+ problems). "
                      "Consider applying for internships while upskilling for full-time roles.")
        else:
            verdict = ("**Recommendation: NEEDS SIGNIFICANT DEVELOPMENT — 6+ Months Preparation**\n\n"
                      "The resume requires substantial improvement before being competitive. "
                      "Priority areas: (1) Learn modern frameworks (React, Node.js), "
                      "(2) Build multiple substantial projects with live demos, "
                      "(3) Complete structured bootcamp or certification program, "
                      "(4) Gain internship experience, (5) Develop GitHub portfolio. "
                      "Start with internship applications and junior trainee programs.")

        return verdict


# Global analyzer instance
analyzer = ResumeAnalyzer()


def get_analyzer() -> ResumeAnalyzer:
    """Get the global resume analyzer instance."""
    return analyzer
