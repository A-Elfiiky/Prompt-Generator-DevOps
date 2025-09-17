import pandas as pd
import os
import json
from datetime import datetime
from typing import List, Dict, Optional
import uuid

# Try to import openai, but don't fail if it's not available
try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    openai = None

class PromptGenerator:
    """Core class for generating and managing DevOps prompts"""
    
    def __init__(self):
        self.data_dir = 'data'
        self.prompts_file = os.path.join(self.data_dir, 'prompts.json')
        self.feedback_file = os.path.join(self.data_dir, 'feedback.json')
        
        # Initialize OpenAI
        if OPENAI_AVAILABLE and os.getenv('OPENAI_API_KEY'):
            openai.api_key = os.getenv('OPENAI_API_KEY')
        else:
            openai = None
        
        # Load existing prompts
        self.prompts = self._load_prompts()
        self.feedback = self._load_feedback()
        
        # Initialize with default prompts if none exist
        if not self.prompts:
            self._initialize_default_prompts()
    
    def _load_prompts(self) -> List[Dict]:
        """Load prompts from JSON file"""
        os.makedirs(self.data_dir, exist_ok=True)
        if os.path.exists(self.prompts_file):
            with open(self.prompts_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def _save_prompts(self):
        """Save prompts to JSON file"""
        with open(self.prompts_file, 'w', encoding='utf-8') as f:
            json.dump(self.prompts, f, indent=2, ensure_ascii=False)
    
    def _load_feedback(self) -> List[Dict]:
        """Load feedback from JSON file"""
        if os.path.exists(self.feedback_file):
            with open(self.feedback_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def _save_feedback(self):
        """Save feedback to JSON file"""
        with open(self.feedback_file, 'w', encoding='utf-8') as f:
            json.dump(self.feedback, f, indent=2, ensure_ascii=False)
    
    def _initialize_default_prompts(self):
        """Initialize with comprehensive default prompts"""
        default_prompts = [
            # Terraform Prompts
            {
                'id': str(uuid.uuid4()),
                'use_case': 'EC2 Instance with Auto Scaling',
                'prompt': 'Create a Terraform configuration that provisions an EC2 instance with auto scaling group, launch template, and application load balancer. Include variables for instance type, AMI ID, key pair, and scaling policies. Use tags for resource identification and include outputs for instance IDs and load balancer DNS.',
                'tool': 'Terraform',
                'category': 'Compute',
                'expected_output': 'Complete Terraform files (main.tf, variables.tf, outputs.tf) with EC2 auto scaling configuration',
                'tags': ['ec2', 'auto-scaling', 'load-balancer', 'aws'],
                'created_date': datetime.now().isoformat(),
                'version': '1.0',
                'rating': 0,
                'usage_count': 0
            },
            {
                'id': str(uuid.uuid4()),
                'use_case': 'VPC with Subnets and Security Groups',
                'prompt': 'Generate a Terraform module for creating a VPC with public and private subnets across multiple availability zones. Include NAT gateways, internet gateway, route tables, and security groups for web, application, and database tiers. Use CIDR blocks as variables and output all resource IDs.',
                'tool': 'Terraform',
                'category': 'Networking',
                'expected_output': 'Modular Terraform configuration for complete VPC setup',
                'tags': ['vpc', 'subnets', 'security-groups', 'networking'],
                'created_date': datetime.now().isoformat(),
                'version': '1.0',
                'rating': 0,
                'usage_count': 0
            },
            {
                'id': str(uuid.uuid4()),
                'use_case': 'RDS Database with Backup',
                'prompt': 'Create Terraform configuration for RDS MySQL database with automated backups, multi-AZ deployment, parameter groups, and subnet groups. Include variables for database size, engine version, backup retention period, and maintenance window. Add monitoring and alerting setup.',
                'tool': 'Terraform',
                'category': 'Database',
                'expected_output': 'RDS configuration with backup and monitoring setup',
                'tags': ['rds', 'mysql', 'backup', 'multi-az'],
                'created_date': datetime.now().isoformat(),
                'version': '1.0',
                'rating': 0,
                'usage_count': 0
            },
            
            # Ansible Prompts
            {
                'id': str(uuid.uuid4()),
                'use_case': 'Web Server Configuration',
                'prompt': 'Create an Ansible playbook to configure Apache web servers on Ubuntu. Include tasks for installing Apache, configuring virtual hosts, setting up SSL certificates, installing PHP, and configuring firewall rules. Use variables for domain names and SSL certificate paths.',
                'tool': 'Ansible',
                'category': 'Web Services',
                'expected_output': 'Complete Ansible playbook with roles and variables',
                'tags': ['apache', 'web-server', 'ssl', 'ubuntu'],
                'created_date': datetime.now().isoformat(),
                'version': '1.0',
                'rating': 0,
                'usage_count': 0
            },
            {
                'id': str(uuid.uuid4()),
                'use_case': 'Database Server Setup',
                'prompt': 'Develop an Ansible playbook for setting up MySQL database servers. Include tasks for installing MySQL, securing the installation, creating databases and users, configuring replication, setting up automated backups, and performance tuning. Use encrypted variables for passwords.',
                'tool': 'Ansible',
                'category': 'Database',
                'expected_output': 'MySQL setup playbook with security and backup configuration',
                'tags': ['mysql', 'database', 'replication', 'backup'],
                'created_date': datetime.now().isoformat(),
                'version': '1.0',
                'rating': 0,
                'usage_count': 0
            },
            {
                'id': str(uuid.uuid4()),
                'use_case': 'Docker Container Deployment',
                'prompt': 'Create an Ansible playbook to deploy and manage Docker containers. Include tasks for installing Docker, pulling images, running containers with proper networking and volumes, setting up Docker Compose services, and implementing health checks and logging.',
                'tool': 'Ansible',
                'category': 'Containerization',
                'expected_output': 'Docker deployment playbook with container management',
                'tags': ['docker', 'containers', 'docker-compose', 'deployment'],
                'created_date': datetime.now().isoformat(),
                'version': '1.0',
                'rating': 0,
                'usage_count': 0
            },
            
            # Jenkins Prompts
            {
                'id': str(uuid.uuid4()),
                'use_case': 'CI/CD Pipeline for Node.js Application',
                'prompt': 'Create a Jenkins pipeline (Jenkinsfile) for a Node.js application. Include stages for code checkout, dependency installation, unit testing, code quality analysis with SonarQube, building Docker image, pushing to registry, and deployment to staging/production environments. Include parallel execution and proper error handling.',
                'tool': 'Jenkins',
                'category': 'CI/CD',
                'expected_output': 'Complete Jenkinsfile with multi-stage pipeline',
                'tags': ['nodejs', 'ci-cd', 'docker', 'sonarqube'],
                'created_date': datetime.now().isoformat(),
                'version': '1.0',
                'rating': 0,
                'usage_count': 0
            },
            {
                'id': str(uuid.uuid4()),
                'use_case': 'Multi-branch Pipeline with GitFlow',
                'prompt': 'Design a Jenkins multi-branch pipeline that follows GitFlow branching strategy. Include different build strategies for feature, develop, release, and master branches. Implement automated testing, code coverage reporting, artifact management, and conditional deployments based on branch type.',
                'tool': 'Jenkins',
                'category': 'CI/CD',
                'expected_output': 'Multi-branch pipeline configuration with GitFlow support',
                'tags': ['multi-branch', 'gitflow', 'branching', 'deployment'],
                'created_date': datetime.now().isoformat(),
                'version': '1.0',
                'rating': 0,
                'usage_count': 0
            },
            {
                'id': str(uuid.uuid4()),
                'use_case': 'Infrastructure Deployment Pipeline',
                'prompt': 'Create a Jenkins pipeline for infrastructure deployment using Terraform. Include stages for Terraform validation, planning, applying changes with approval gates, and rollback capabilities. Integrate with AWS CLI, implement state file management, and add notifications for deployment status.',
                'tool': 'Jenkins',
                'category': 'Infrastructure',
                'expected_output': 'Infrastructure deployment pipeline with Terraform integration',
                'tags': ['infrastructure', 'terraform', 'deployment', 'aws'],
                'created_date': datetime.now().isoformat(),
                'version': '1.0',
                'rating': 0,
                'usage_count': 0
            }
        ]
        
        self.prompts.extend(default_prompts)
        self._save_prompts()
    
    def generate_prompt(self, use_case: str, tool: str, category: str = 'General', 
                       requirements: List[str] = None, context: str = '') -> Dict:
        """Generate a new prompt using OpenAI API"""
        
        if not OPENAI_AVAILABLE or not openai or not os.getenv('OPENAI_API_KEY'):
            # Generate basic prompt without AI if no API key or OpenAI not available
            return self._generate_basic_prompt(use_case, tool, category, requirements, context)
        
        try:
            # Construct AI prompt
            ai_prompt = self._construct_ai_prompt(use_case, tool, category, requirements, context)
            
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert DevOps engineer creating detailed, actionable prompts for infrastructure and automation tools."},
                    {"role": "user", "content": ai_prompt}
                ],
                max_tokens=1000,
                temperature=0.7
            )
            
            generated_prompt = response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"AI generation failed: {e}")
            # Fallback to basic generation
            return self._generate_basic_prompt(use_case, tool, category, requirements, context)
        
        # Create prompt object
        new_prompt = {
            'id': str(uuid.uuid4()),
            'use_case': use_case,
            'prompt': generated_prompt,
            'tool': tool,
            'category': category,
            'expected_output': f'Implementation for {use_case} using {tool}',
            'tags': self._extract_tags(use_case, tool, requirements),
            'created_date': datetime.now().isoformat(),
            'version': '1.0',
            'rating': 0,
            'usage_count': 0,
            'requirements': requirements or [],
            'context': context
        }
        
        # Save prompt
        self.prompts.append(new_prompt)
        self._save_prompts()
        
        return new_prompt
    
    def _construct_ai_prompt(self, use_case: str, tool: str, category: str, 
                           requirements: List[str], context: str) -> str:
        """Construct prompt for AI generation"""
        prompt = f"""Create a detailed, actionable prompt for {tool} that addresses the following use case: {use_case}

Tool: {tool}
Category: {category}
Context: {context}

Requirements:
{chr(10).join(f'- {req}' for req in (requirements or []))}

The prompt should:
1. Be specific and actionable
2. Include best practices for {tool}
3. Specify expected outputs and deliverables
4. Include proper error handling and security considerations
5. Be suitable for both beginners and experienced users
6. Include relevant configuration options and parameters

Generate a comprehensive prompt that a DevOps engineer can use immediately."""
        
        return prompt
    
    def _generate_basic_prompt(self, use_case: str, tool: str, category: str, 
                             requirements: List[str], context: str) -> Dict:
        """Generate basic prompt without AI"""
        
        tool_templates = {
            'Terraform': f"Create a Terraform configuration for {use_case}. Include proper variable definitions, resource configurations, and outputs. Follow Terraform best practices for modularity and state management.",
            'Ansible': f"Develop an Ansible playbook for {use_case}. Include tasks, handlers, variables, and templates as needed. Use best practices for idempotency and error handling.",
            'Jenkins': f"Create a Jenkins pipeline for {use_case}. Include all necessary stages, error handling, and notifications. Follow Jenkins best practices for pipeline design."
        }
        
        base_prompt = tool_templates.get(tool, f"Create a {tool} configuration for {use_case}.")
        
        if requirements:
            base_prompt += f"\n\nRequirements:\n" + "\n".join(f"- {req}" for req in requirements)
        
        if context:
            base_prompt += f"\n\nContext: {context}"
        
        new_prompt = {
            'id': str(uuid.uuid4()),
            'use_case': use_case,
            'prompt': base_prompt,
            'tool': tool,
            'category': category,
            'expected_output': f'Implementation for {use_case} using {tool}',
            'tags': self._extract_tags(use_case, tool, requirements),
            'created_date': datetime.now().isoformat(),
            'version': '1.0',
            'rating': 0,
            'usage_count': 0,
            'requirements': requirements or [],
            'context': context
        }
        
        self.prompts.append(new_prompt)
        self._save_prompts()
        
        return new_prompt
    
    def _extract_tags(self, use_case: str, tool: str, requirements: List[str]) -> List[str]:
        """Extract relevant tags from use case and requirements"""
        tags = [tool.lower()]
        
        # Common keywords to look for
        keywords = [
            'aws', 'ec2', 'vpc', 'rds', 's3', 'lambda',
            'docker', 'kubernetes', 'ansible', 'terraform',
            'jenkins', 'ci-cd', 'deployment', 'automation',
            'security', 'monitoring', 'backup', 'scaling',
            'load-balancer', 'database', 'web-server'
        ]
        
        text = f"{use_case} {' '.join(requirements or [])}".lower()
        
        for keyword in keywords:
            if keyword in text:
                tags.append(keyword)
        
        return list(set(tags))
    
    def get_all_prompts(self) -> List[Dict]:
        """Get all prompts"""
        return self.prompts
    
    def get_prompts(self, tool: str = None, category: str = None, search: str = None) -> List[Dict]:
        """Get filtered prompts"""
        filtered_prompts = self.prompts.copy()
        
        if tool:
            filtered_prompts = [p for p in filtered_prompts if p['tool'].lower() == tool.lower()]
        
        if category:
            filtered_prompts = [p for p in filtered_prompts if p['category'].lower() == category.lower()]
        
        if search:
            search_lower = search.lower()
            filtered_prompts = [
                p for p in filtered_prompts 
                if search_lower in p['use_case'].lower() or 
                   search_lower in p['prompt'].lower() or
                   any(search_lower in tag.lower() for tag in p['tags'])
            ]
        
        return filtered_prompts
    
    def search_prompts(self, query: str, tool: str = None, category: str = None) -> List[Dict]:
        """Search prompts with ranking"""
        results = self.get_prompts(tool=tool, category=category)
        
        if not query:
            return results
        
        query_lower = query.lower()
        scored_results = []
        
        for prompt in results:
            score = 0
            
            # Title match (highest weight)
            if query_lower in prompt['use_case'].lower():
                score += 10
            
            # Tag match
            if any(query_lower in tag.lower() for tag in prompt['tags']):
                score += 5
            
            # Content match
            if query_lower in prompt['prompt'].lower():
                score += 3
            
            # Category match
            if query_lower in prompt['category'].lower():
                score += 2
            
            if score > 0:
                prompt['search_score'] = score
                scored_results.append(prompt)
        
        # Sort by score (descending) and usage count
        scored_results.sort(key=lambda x: (x['search_score'], x['usage_count']), reverse=True)
        
        return scored_results
    
    def submit_feedback(self, prompt_id: str, rating: int, comment: str = '') -> Dict:
        """Submit feedback for a prompt"""
        feedback_entry = {
            'id': str(uuid.uuid4()),
            'prompt_id': prompt_id,
            'rating': rating,
            'comment': comment,
            'timestamp': datetime.now().isoformat()
        }
        
        self.feedback.append(feedback_entry)
        self._save_feedback()
        
        # Update prompt rating
        for prompt in self.prompts:
            if prompt['id'] == prompt_id:
                # Calculate average rating
                prompt_feedback = [f for f in self.feedback if f['prompt_id'] == prompt_id]
                total_rating = sum(f['rating'] for f in prompt_feedback)
                prompt['rating'] = total_rating / len(prompt_feedback)
                break
        
        self._save_prompts()
        
        return {'status': 'success', 'message': 'Feedback submitted successfully'}
    
    def get_available_tools(self) -> List[str]:
        """Get list of available tools"""
        return ['Terraform', 'Ansible', 'Jenkins', 'AWS CLI', 'Docker', 'Kubernetes']
    
    def get_categories(self) -> List[str]:
        """Get list of available categories"""
        categories = set()
        for prompt in self.prompts:
            categories.add(prompt['category'])
        return sorted(list(categories))
    
    def get_recent_prompts(self, limit: int = 10) -> List[Dict]:
        """Get recently created prompts"""
        sorted_prompts = sorted(self.prompts, key=lambda x: x['created_date'], reverse=True)
        return sorted_prompts[:limit]
