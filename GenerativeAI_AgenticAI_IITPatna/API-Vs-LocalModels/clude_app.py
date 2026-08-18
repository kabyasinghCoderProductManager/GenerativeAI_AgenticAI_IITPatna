import os
import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

# ─── Your Profile ───────────────────────────────────────────────
USER_PROFILE = """
Name: Kabya Singh
Email: kabya.singh@in.abb.com
Phone: +91-XXXXXXXXXX
Location: India

Experience:
- 5 years at ABB as Product Manager
- Managed IoT-based industrial automation projects
- Led cross-functional teams of 10+ members
- Experience with Agile, Scrum methodologies

Skills:
- Product Management, Roadmapping, Stakeholder Management
- Python, SQL, Power BI, JIRA, Confluence
- AI/ML understanding, Generative AI tools
- Market Research, Competitive Analysis

Education:
- B.Tech in Electrical Engineering
- Currently doing IIT Patna - Generative AI & Agentic AI course

Certifications:
- Certified Scrum Product Owner (CSPO)
- Six Sigma Green Belt

Achievements:
- Launched 3 industrial IoT products generating $2M revenue
- Reduced product delivery time by 30% using Agile
"""

# ─── Agent Tools ─────────────────────────────────────────────────
tools = [
    {
        "name": "analyze_jd",
        "description": "Analyzes a job description and extracts key requirements, skills, and keywords",
        "input_schema": {
            "type": "object",
            "properties": {
                "job_description": {
                    "type": "string",
                    "description": "The full job description text"
                }
            },
            "required": ["job_description"]
        }
    },
    {
        "name": "calculate_fitment_score",
        "description": "Calculates how well the candidate profile matches the job requirements",
        "input_schema": {
            "type": "object",
            "properties": {
                "required_skills": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of skills required in JD"
                },
                "candidate_skills": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of candidate skills"
                }
            },
            "required": ["required_skills", "candidate_skills"]
        }
    },
    {
        "name": "build_resume",
        "description": "Builds a tailored resume based on job description and candidate profile",
        "input_schema": {
            "type": "object",
            "properties": {
                "jd_keywords": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Keywords extracted from JD to tailor resume"
                },
                "focus_areas": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Key areas to highlight in resume"
                }
            },
            "required": ["jd_keywords", "focus_areas"]
        }
    },
    {
        "name": "generate_cover_letter",
        "description": "Generates a tailored cover letter for the job",
        "input_schema": {
            "type": "object",
            "properties": {
                "company_name": {
                    "type": "string",
                    "description": "Name of the company"
                },
                "role": {
                    "type": "string",
                    "description": "Job role/title"
                },
                "key_points": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Key points to highlight in cover letter"
                }
            },
            "required": ["company_name", "role", "key_points"]
        }
    }
]

# ─── Tool Execution ───────────────────────────────────────────────
def execute_tool(tool_name, tool_input):
    
    if tool_name == "analyze_jd":
        jd = tool_input["job_description"]
        # Simple keyword extraction
        keywords = []
        skill_keywords = ["python", "sql", "agile", "scrum", "product", "roadmap",
                         "stakeholder", "ai", "ml", "data", "jira", "leadership",
                         "strategy", "analytics", "management", "iot", "cloud"]
        for word in skill_keywords:
            if word.lower() in jd.lower():
                keywords.append(word)
        
        return {
            "extracted_keywords": keywords,
            "jd_length": len(jd.split()),
            "analysis": f"Found {len(keywords)} matching keywords in JD"
        }
    
    elif tool_name == "calculate_fitment_score":
        required = set([s.lower() for s in tool_input["required_skills"]])
        candidate = set([s.lower() for s in tool_input["candidate_skills"]])
        
        matched = required.intersection(candidate)
        score = (len(matched) / len(required) * 100) if required else 0
        missing = required - candidate
        
        return {
            "fitment_score": round(score, 2),
            "matched_skills": list(matched),
            "missing_skills": list(missing),
            "recommendation": "Strong Fit ✅" if score >= 70 else "Moderate Fit ⚠️" if score >= 50 else "Weak Fit ❌"
        }
    
    elif tool_name == "build_resume":
        keywords = tool_input["jd_keywords"]
        focus_areas = tool_input["focus_areas"]
        
        resume = f"""
══════════════════════════════════════
           TAILORED RESUME
══════════════════════════════════════

KABYA SINGH
kabya.singh@in.abb.com | +91-XXXXXXXXXX | India
LinkedIn: linkedin.com/in/kabya-singh

──────────────────────────────────────
PROFESSIONAL SUMMARY
──────────────────────────────────────
Results-driven Product Manager with 5+ years of experience 
in industrial automation and IoT products. Proven track record 
in {', '.join(focus_areas[:3])}. Passionate about leveraging 
AI/ML and data-driven insights to deliver impactful products.

──────────────────────────────────────
KEY SKILLS (Tailored to JD)
──────────────────────────────────────
Highlighted for this role: {', '.join(keywords[:8])}

• Product Strategy & Roadmapping
• Agile / Scrum / CSPO Certified
• Stakeholder & Cross-functional Team Management
• Python, SQL, Power BI, JIRA, Confluence
• AI/ML & Generative AI (IIT Patna Certified)
• IoT Industrial Automation
• Six Sigma Green Belt

──────────────────────────────────────
EXPERIENCE
──────────────────────────────────────
ABB | Product Manager                         [2019 - Present]
• Launched 3 industrial IoT products → $2M revenue impact
• Led cross-functional teams of 10+ members globally
• Reduced product delivery time by 30% using Agile
• Managed end-to-end product lifecycle for automation solutions
• Conducted market research & competitive analysis

──────────────────────────────────────
EDUCATION
──────────────────────────────────────
• B.Tech - Electrical Engineering
• IIT Patna - Generative AI & Agentic AI (2025-26)

──────────────────────────────────────
CERTIFICATIONS
──────────────────────────────────────
• Certified Scrum Product Owner (CSPO)
• Six Sigma Green Belt
• Generative AI - IIT Patna

══════════════════════════════════════
"""
        return {"resume": resume, "tailored_keywords": keywords}
    
    elif tool_name == "generate_cover_letter":
        company = tool_input["company_name"]
        role = tool_input["role"]
        key_points = tool_input["key_points"]
        
        cover_letter = f"""
══════════════════════════════════════
           COVER LETTER
══════════════════════════════════════

Dear Hiring Manager,

I am excited to apply for the {role} position at {company}. 
With 5+ years of experience as a Product Manager at ABB, I bring 
strong expertise in {', '.join(key_points[:3])}.

At ABB, I successfully launched 3 IoT products generating $2M in 
revenue and led teams of 10+ members across geographies. My background 
in {', '.join(key_points[3:5] if len(key_points) > 3 else key_points)} 
aligns perfectly with this role.

I am also currently advancing my skills in Generative AI and Agentic AI 
through IIT Patna's program, making me well-suited for AI-driven product 
roles.

I would love the opportunity to discuss how my experience can contribute 
to {company}'s goals.

Warm regards,
Kabya Singh
kabya.singh@in.abb.com
══════════════════════════════════════
"""
        return {"cover_letter": cover_letter}


# ─── Main Agent Loop ──────────────────────────────────────────────
def resume_builder_agent(job_description: str, company_name: str = "the company"):
    print("\n🤖 Claude Resume Builder Agent Started...\n")
    print("=" * 50)
    
    messages = [
        {
            "role": "user",
            "content": f"""
You are a professional resume builder agent. 
Use the tools available to:
1. Analyze the job description
2. Calculate fitment score for the candidate
3. Build a tailored resume
4. Generate a cover letter

Candidate Profile:
{USER_PROFILE}

Job Description:
{job_description}

Company Name: {company_name}

Execute all tools step by step and provide a complete output with:
- JD Analysis
- Fitment Score
- Tailored Resume
- Cover Letter
"""
        }
    ]
    
    # Agentic Loop
    while True:
        response = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=4096,
            tools=tools,
            messages=messages
        )
        
        print(f"📌 Stop Reason: {response.stop_reason}")
        
        # If Claude wants to use a tool
        if response.stop_reason == "tool_use":
            tool_results = []
            
            for block in response.content:
                if block.type == "tool_use":
                    print(f"\n🔧 Tool Called: {block.name}")
                    print(f"   Input: {block.input}")
                    
                    # Execute tool
                    result = execute_tool(block.name, block.input)
                    print(f"   Result: ✅ Done")
                    
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": str(result)
                    })
            
            # Add Claude's response and tool results to messages
            messages.append({"role": "assistant", "content": response.content})
            messages.append({"role": "user", "content": tool_results})
        
        # If Claude is done
        elif response.stop_reason == "end_turn":
            print("\n✅ Agent Completed!\n")
            print("=" * 50)
            for block in response.content:
                if hasattr(block, "text"):
                    print(block.text)
            break
    
    return response


# ─── Run Agent ────────────────────────────────────────────────────
if __name__ == "__main__":
    
    JOB_DESCRIPTION = """
    We are hiring a Senior Product Manager for our AI & IoT Platform.
    
    Requirements:
    - 5+ years of Product Management experience
    - Strong understanding of AI/ML products
    - Experience with Agile and Scrum methodologies
    - Ability to manage stakeholders and cross-functional teams
    - Technical background (Python, SQL preferred)
    - Experience with IoT or industrial products
    - Strong analytical and data-driven decision making
    - Excellent communication and leadership skills
    - JIRA, Confluence, roadmapping tools experience
    
    Nice to have:
    - Cloud experience (AWS/Azure/GCP)
    - Six Sigma or PMP certification
    - Experience with B2B SaaS products
    """
    
    COMPANY = "TechCorp India"
    
    resume_builder_agent(JOB_DESCRIPTION, COMPANY)
