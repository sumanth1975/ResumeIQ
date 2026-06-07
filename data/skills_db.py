"""
ResumeIQ - Skills Database
Comprehensive skills taxonomy for resume analysis
"""

SKILLS_DATABASE = {
    "programming_languages": [
        "Python", "Java", "JavaScript", "TypeScript", "C++", "C#", 
        "Ruby", "Go", "Rust", "Swift", "Kotlin", "PHP", "Scala",
        "R", "MATLAB", "Perl", "Haskell", "Dart", "Elixir", "Clojure"
    ],
    
    "web_development": [
        "HTML", "CSS", "React", "Angular", "Vue.js", "Next.js",
        "Node.js", "Express.js", "Django", "Flask", "FastAPI",
        "Spring Boot", "Laravel", "Ruby on Rails", "ASP.NET",
        "jQuery", "Bootstrap", "Tailwind CSS", "SASS", "GraphQL",
        "REST API", "WebSocket", "Microservices", "API Gateway"
    ],
    
    "databases": [
        "SQL", "MySQL", "PostgreSQL", "MongoDB", "Redis",
        "Elasticsearch", "Cassandra", "DynamoDB", "Oracle",
        "SQLite", "MariaDB", "Neo4j", "Firebase", "Supabase",
        "Snowflake", "BigQuery", "Redshift", "Data Warehouse"
    ],
    
    "cloud_devops": [
        "AWS", "Azure", "Google Cloud", "Docker", "Kubernetes",
        "Jenkins", "GitLab CI", "GitHub Actions", "Terraform",
        "Ansible", "Prometheus", "Grafana", "ELK Stack",
        "Linux", "Bash", "Nginx", "Apache", "Helm", "ArgoCD",
        "CircleCI", "Travis CI", "Vault", "Consul"
    ],
    
    "data_science": [
        "Machine Learning", "Deep Learning", "NLP", "Computer Vision",
        "TensorFlow", "PyTorch", "Scikit-learn", "Pandas", "NumPy",
        "Data Analysis", "Statistics", "A/B Testing", "Data Mining",
        "Tableau", "Power BI", "Jupyter", "Spark", "Hadoop",
        "MLOps", "Feature Engineering", "Model Deployment"
    ],
    
    "soft_skills": [
        "Leadership", "Communication", "Team Management",
        "Problem Solving", "Critical Thinking", "Time Management",
        "Agile", "Scrum", "Project Management", "Stakeholder Management",
        "Mentoring", "Negotiation", "Conflict Resolution",
        "Strategic Planning", "Decision Making", "Emotional Intelligence"
    ],
    
    "tools_platforms": [
        "Git", "JIRA", "Confluence", "Slack", "Microsoft Office",
        "Google Workspace", "Notion", "Figma", "Adobe Creative Suite",
        "Salesforce", "SAP", "ServiceNow", "Zendesk", "HubSpot",
        "WordPress", "Shopify", "Contentful", "Strapi", "Sanity.io"
    ],
    
    "certifications": [
        "AWS Certified", "Azure Certified", "Google Cloud Certified",
        "PMP", "Scrum Master", "CISSP", "CompTIA", "Cisco",
        "Oracle Certified", "ISTQB", "Six Sigma", "ITIL",
        "CPA", "CFA", "PHR", "SPHR"
    ]
}

# Flatten all skills for quick lookup
ALL_SKILLS = set()
for category_skills in SKILLS_DATABASE.values():
    ALL_SKILLS.update(category_skills)

# Skill categories for analysis
SKILL_CATEGORIES = list(SKILLS_DATABASE.keys())

# Common skill abbreviations
SKILL_ABBREVIATIONS = {
    "AWS": "Amazon Web Services",
    "GCP": "Google Cloud Platform",
    "K8s": "Kubernetes",
    "CI/CD": "Continuous Integration/Continuous Deployment",
    "TDD": "Test-Driven Development",
    "OOP": "Object-Oriented Programming",
    "FP": "Functional Programming",
    "REST": "Representational State Transfer",
    "SQL": "Structured Query Language",
    "NoSQL": "Not Only SQL",
    "ETL": "Extract Transform Load",
    "EDA": "Exploratory Data Analysis"
}