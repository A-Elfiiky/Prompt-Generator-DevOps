import pandas as pd
import os
from datetime import datetime
from typing import Dict, List
import json

class ExcelManager:
    """Manages Excel template creation and export functionality"""
    
    def __init__(self):
        self.templates_dir = 'excel_templates'
        self.exports_dir = 'generated_prompts'
        os.makedirs(self.templates_dir, exist_ok=True)
        os.makedirs(self.exports_dir, exist_ok=True)
    
    def initialize_default_templates(self):
        """Create default Excel templates for all supported tools"""
        tools_data = {
            'terraform': self._get_terraform_template_data(),
            'ansible': self._get_ansible_template_data(),
            'jenkins': self._get_jenkins_template_data()
        }
        
        for tool, data in tools_data.items():
            self._create_excel_template(tool, data)
    
    def _get_terraform_template_data(self) -> List[Dict]:
        """Get comprehensive Terraform template data"""
        return [
            {
                'Use_Case': 'EC2 Instance Provisioning',
                'Prompt': 'Create a Terraform configuration to provision an EC2 instance with specified instance type, AMI, key pair, and security groups. Include variables for customization and outputs for instance details.',
                'Tool': 'Terraform',
                'Category': 'Compute',
                'Expected_Output': 'main.tf, variables.tf, outputs.tf files with EC2 configuration',
                'Tags': 'ec2,aws,compute,instance',
                'Requirements': 'AWS provider, variable validation, proper tagging',
                'Complexity': 'Beginner',
                'Estimated_Time': '30 minutes',
                'Dependencies': 'AWS CLI configured'
            },
            {
                'Use_Case': 'VPC with Multi-AZ Subnets',
                'Prompt': 'Design a Terraform module for creating a VPC with public and private subnets across multiple availability zones, including internet gateway, NAT gateways, and route tables.',
                'Tool': 'Terraform',
                'Category': 'Networking',
                'Expected_Output': 'Modular VPC configuration with subnet and routing setup',
                'Tags': 'vpc,networking,subnets,multi-az',
                'Requirements': 'Modular design, CIDR calculation, resource tagging',
                'Complexity': 'Intermediate',
                'Estimated_Time': '60 minutes',
                'Dependencies': 'AWS provider, terraform >= 0.14'
            },
            {
                'Use_Case': 'Auto Scaling Group with Load Balancer',
                'Prompt': 'Create Terraform configuration for an Auto Scaling Group with Application Load Balancer, launch template, target groups, and health checks. Include scaling policies and CloudWatch alarms.',
                'Tool': 'Terraform',
                'Category': 'Compute',
                'Expected_Output': 'Complete auto scaling setup with load balancing',
                'Tags': 'auto-scaling,load-balancer,cloudwatch,alarms',
                'Requirements': 'Launch template, health checks, scaling policies',
                'Complexity': 'Advanced',
                'Estimated_Time': '90 minutes',
                'Dependencies': 'VPC, security groups, IAM roles'
            },
            {
                'Use_Case': 'RDS Database with Backup Strategy',
                'Prompt': 'Implement Terraform configuration for RDS database with automated backups, parameter groups, subnet groups, and monitoring. Include multi-AZ deployment option.',
                'Tool': 'Terraform',
                'Category': 'Database',
                'Expected_Output': 'RDS configuration with backup and monitoring',
                'Tags': 'rds,database,backup,multi-az,monitoring',
                'Requirements': 'Parameter groups, subnet groups, security groups',
                'Complexity': 'Intermediate',
                'Estimated_Time': '45 minutes',
                'Dependencies': 'VPC, subnets, security groups'
            },
            {
                'Use_Case': 'S3 Bucket with Lifecycle Policies',
                'Prompt': 'Create Terraform configuration for S3 bucket with versioning, lifecycle policies, server-side encryption, and access logging. Include bucket policies for secure access.',
                'Tool': 'Terraform',
                'Category': 'Storage',
                'Expected_Output': 'S3 bucket with security and lifecycle configuration',
                'Tags': 's3,storage,encryption,lifecycle,policies',
                'Requirements': 'Versioning, encryption, lifecycle rules, access policies',
                'Complexity': 'Intermediate',
                'Estimated_Time': '40 minutes',
                'Dependencies': 'IAM policies, KMS keys (optional)'
            },
            {
                'Use_Case': 'Lambda Function with API Gateway',
                'Prompt': 'Develop Terraform configuration for AWS Lambda function with API Gateway integration, including deployment packages, environment variables, and IAM roles.',
                'Tool': 'Terraform',
                'Category': 'Serverless',
                'Expected_Output': 'Lambda function with API Gateway setup',
                'Tags': 'lambda,api-gateway,serverless,iam',
                'Requirements': 'Deployment package, environment variables, IAM roles',
                'Complexity': 'Intermediate',
                'Estimated_Time': '50 minutes',
                'Dependencies': 'IAM policies, CloudWatch logs'
            }
        ]
    
    def _get_ansible_template_data(self) -> List[Dict]:
        """Get comprehensive Ansible template data"""
        return [
            {
                'Use_Case': 'Web Server Configuration (Apache/Nginx)',
                'Prompt': 'Create an Ansible playbook to install and configure Apache or Nginx web server with SSL certificates, virtual hosts, and firewall rules. Include handlers for service management.',
                'Tool': 'Ansible',
                'Category': 'Web Services',
                'Expected_Output': 'Playbook with roles for web server setup',
                'Tags': 'apache,nginx,web-server,ssl,firewall',
                'Requirements': 'SSL certificates, virtual host configuration, firewall setup',
                'Complexity': 'Intermediate',
                'Estimated_Time': '60 minutes',
                'Dependencies': 'Target servers, SSH access, sudo privileges'
            },
            {
                'Use_Case': 'Database Server Setup (MySQL/PostgreSQL)',
                'Prompt': 'Develop Ansible playbook for database server installation and configuration including security hardening, user management, backup scripts, and performance tuning.',
                'Tool': 'Ansible',
                'Category': 'Database',
                'Expected_Output': 'Database setup playbook with security configuration',
                'Tags': 'mysql,postgresql,database,security,backup',
                'Requirements': 'Database installation, user creation, backup configuration',
                'Complexity': 'Advanced',
                'Estimated_Time': '75 minutes',
                'Dependencies': 'Server access, database packages'
            },
            {
                'Use_Case': 'Docker Container Deployment',
                'Prompt': 'Create Ansible playbook for Docker installation, container deployment, and Docker Compose service management. Include image pulling, container configuration, and networking setup.',
                'Tool': 'Ansible',
                'Category': 'Containerization',
                'Expected_Output': 'Docker deployment and management playbook',
                'Tags': 'docker,containers,docker-compose,deployment',
                'Requirements': 'Docker installation, container configuration, networking',
                'Complexity': 'Intermediate',
                'Estimated_Time': '50 minutes',
                'Dependencies': 'Docker registry access, compose files'
            },
            {
                'Use_Case': 'System Monitoring Setup (Prometheus/Grafana)',
                'Prompt': 'Implement Ansible playbook for monitoring stack deployment including Prometheus, Grafana, node exporters, and alerting rules. Configure dashboards and notifications.',
                'Tool': 'Ansible',
                'Category': 'Monitoring',
                'Expected_Output': 'Complete monitoring stack deployment',
                'Tags': 'prometheus,grafana,monitoring,alerting,dashboards',
                'Requirements': 'Monitoring tools installation, dashboard configuration, alerting',
                'Complexity': 'Advanced',
                'Estimated_Time': '90 minutes',
                'Dependencies': 'Docker or direct installation, SMTP for alerts'
            },
            {
                'Use_Case': 'Security Hardening and Compliance',
                'Prompt': 'Create Ansible playbook for system security hardening including firewall configuration, SSH hardening, user account management, and compliance checks (CIS benchmarks).',
                'Tool': 'Ansible',
                'Category': 'Security',
                'Expected_Output': 'Security hardening playbook with compliance checks',
                'Tags': 'security,hardening,firewall,ssh,compliance',
                'Requirements': 'Security configurations, firewall rules, SSH hardening',
                'Complexity': 'Advanced',
                'Estimated_Time': '80 minutes',
                'Dependencies': 'Administrative access, security tools'
            },
            {
                'Use_Case': 'Application Deployment Pipeline',
                'Prompt': 'Develop Ansible playbook for application deployment including code checkout, dependency installation, configuration management, service deployment, and health checks.',
                'Tool': 'Ansible',
                'Category': 'Deployment',
                'Expected_Output': 'Application deployment automation playbook',
                'Tags': 'deployment,application,automation,health-checks',
                'Requirements': 'Code repository access, dependency management, service configuration',
                'Complexity': 'Intermediate',
                'Estimated_Time': '65 minutes',
                'Dependencies': 'Git access, application dependencies'
            }
        ]
    
    def _get_jenkins_template_data(self) -> List[Dict]:
        """Get comprehensive Jenkins template data"""
        return [
            {
                'Use_Case': 'CI/CD Pipeline for Web Application',
                'Prompt': 'Create a Jenkins pipeline (Jenkinsfile) for a web application with stages for checkout, build, test, security scan, Docker image creation, and deployment to multiple environments.',
                'Tool': 'Jenkins',
                'Category': 'CI/CD',
                'Expected_Output': 'Complete Jenkinsfile with multi-stage pipeline',
                'Tags': 'ci-cd,pipeline,web-app,docker,deployment',
                'Requirements': 'Multi-stage pipeline, parallel execution, environment management',
                'Complexity': 'Intermediate',
                'Estimated_Time': '70 minutes',
                'Dependencies': 'Jenkins plugins, Docker, deployment targets'
            },
            {
                'Use_Case': 'Multi-branch Pipeline with GitFlow',
                'Prompt': 'Design Jenkins multi-branch pipeline supporting GitFlow workflow with different build strategies for feature, develop, release, and master branches. Include automated testing and conditional deployments.',
                'Tool': 'Jenkins',
                'Category': 'CI/CD',
                'Expected_Output': 'Multi-branch pipeline with GitFlow support',
                'Tags': 'multi-branch,gitflow,branching,conditional-deployment',
                'Requirements': 'Branch-specific logic, automated testing, deployment conditions',
                'Complexity': 'Advanced',
                'Estimated_Time': '90 minutes',
                'Dependencies': 'Git repository, Jenkins multibranch plugin'
            },
            {
                'Use_Case': 'Infrastructure as Code Pipeline',
                'Prompt': 'Create Jenkins pipeline for infrastructure deployment using Terraform with validation, planning, approval gates, and rollback capabilities. Include state management and notifications.',
                'Tool': 'Jenkins',
                'Category': 'Infrastructure',
                'Expected_Output': 'Infrastructure deployment pipeline with approval workflow',
                'Tags': 'infrastructure,terraform,approval,rollback,notifications',
                'Requirements': 'Terraform integration, approval process, state management',
                'Complexity': 'Advanced',
                'Estimated_Time': '85 minutes',
                'Dependencies': 'Terraform, AWS CLI, approval plugin'
            },
            {
                'Use_Case': 'Automated Testing Pipeline',
                'Prompt': 'Implement Jenkins pipeline for comprehensive testing including unit tests, integration tests, performance tests, and security scans. Include test reporting and quality gates.',
                'Tool': 'Jenkins',
                'Category': 'Testing',
                'Expected_Output': 'Comprehensive testing pipeline with reporting',
                'Tags': 'testing,unit-tests,integration-tests,performance,security',
                'Requirements': 'Multiple test types, reporting, quality gates',
                'Complexity': 'Advanced',
                'Estimated_Time': '80 minutes',
                'Dependencies': 'Testing frameworks, reporting plugins'
            },
            {
                'Use_Case': 'Microservices Deployment Pipeline',
                'Prompt': 'Design Jenkins pipeline for microservices architecture with service discovery, container orchestration, health checks, and rolling deployments. Include service mesh integration.',
                'Tool': 'Jenkins',
                'Category': 'Microservices',
                'Expected_Output': 'Microservices deployment pipeline with orchestration',
                'Tags': 'microservices,containers,orchestration,service-mesh',
                'Requirements': 'Container orchestration, service discovery, health monitoring',
                'Complexity': 'Expert',
                'Estimated_Time': '120 minutes',
                'Dependencies': 'Kubernetes, Docker, service mesh tools'
            },
            {
                'Use_Case': 'Mobile App CI/CD Pipeline',
                'Prompt': 'Create Jenkins pipeline for mobile application development including code signing, automated testing on devices/simulators, app store deployment, and crash reporting integration.',
                'Tool': 'Jenkins',
                'Category': 'Mobile',
                'Expected_Output': 'Mobile app CI/CD pipeline with device testing',
                'Tags': 'mobile,ios,android,code-signing,app-store',
                'Requirements': 'Code signing, device testing, app store integration',
                'Complexity': 'Advanced',
                'Estimated_Time': '95 minutes',
                'Dependencies': 'Mobile SDKs, signing certificates, test devices'
            }
        ]
    
    def _create_excel_template(self, tool: str, data: List[Dict]):
        """Create Excel template for a specific tool"""
        df = pd.DataFrame(data)
        file_path = os.path.join(self.templates_dir, f'{tool}_prompts_template.xlsx')
        
        with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
            # Main prompts sheet
            df.to_excel(writer, sheet_name='Prompts', index=False)
            
            # Metadata sheet
            metadata = {
                'Field': ['Use_Case', 'Prompt', 'Tool', 'Category', 'Expected_Output', 'Tags', 'Requirements', 'Complexity', 'Estimated_Time', 'Dependencies'],
                'Description': [
                    'Brief description of the use case or scenario',
                    'Detailed prompt text for the specific use case',
                    'The DevOps tool being used (Terraform, Ansible, Jenkins, etc.)',
                    'Category or domain (Compute, Networking, Database, etc.)',
                    'What should be delivered as a result of the prompt',
                    'Comma-separated tags for searchability',
                    'Specific requirements or constraints for the implementation',
                    'Difficulty level: Beginner, Intermediate, Advanced, Expert',
                    'Estimated time to complete the task',
                    'Prerequisites or dependencies needed'
                ],
                'Required': ['Yes', 'Yes', 'Yes', 'Yes', 'No', 'No', 'No', 'No', 'No', 'No'],
                'Data_Type': ['Text', 'Text', 'Text', 'Text', 'Text', 'Text', 'Text', 'Text', 'Text', 'Text']
            }
            metadata_df = pd.DataFrame(metadata)
            metadata_df.to_excel(writer, sheet_name='Metadata', index=False)
            
            # Categories sheet
            categories = list(set(item['Category'] for item in data))
            categories_df = pd.DataFrame({'Categories': sorted(categories)})
            categories_df.to_excel(writer, sheet_name='Categories', index=False)
            
            # Format the Excel file
            workbook = writer.book
            
            # Format main sheet
            prompts_sheet = writer.sheets['Prompts']
            prompts_sheet.column_dimensions['A'].width = 25  # Use Case
            prompts_sheet.column_dimensions['B'].width = 50  # Prompt
            prompts_sheet.column_dimensions['C'].width = 12  # Tool
            prompts_sheet.column_dimensions['D'].width = 15  # Category
            prompts_sheet.column_dimensions['E'].width = 30  # Expected Output
            prompts_sheet.column_dimensions['F'].width = 20  # Tags
            
            # Add header formatting
            try:
                from openpyxl.styles import Font, PatternFill
                header_font = Font(bold=True, color='FFFFFF')
                header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
                
                for cell in prompts_sheet[1]:
                    cell.font = header_font
                    cell.fill = header_fill
            except ImportError:
                # Skip formatting if openpyxl.styles not available
                pass
    
    def get_available_templates(self) -> List[Dict]:
        """Get list of available templates"""
        templates = []
        for filename in os.listdir(self.templates_dir):
            if filename.endswith('.xlsx'):
                tool_name = filename.replace('_prompts_template.xlsx', '').title()
                file_path = os.path.join(self.templates_dir, filename)
                
                # Get file stats
                stat = os.stat(file_path)
                
                templates.append({
                    'tool': tool_name,
                    'filename': filename,
                    'size': f"{stat.st_size / 1024:.1f} KB",
                    'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M'),
                    'path': file_path
                })
        
        return templates
    
    def get_template_path(self, tool: str) -> str:
        """Get path to template file for a specific tool"""
        filename = f'{tool.lower()}_prompts_template.xlsx'
        file_path = os.path.join(self.templates_dir, filename)
        return file_path if os.path.exists(file_path) else None
    
    def generate_excel_export(self, tool: str, prompts: List[Dict] = None) -> str:
        """Generate Excel export of current prompts for a tool"""
        if prompts is None:
            # Load prompts from JSON if not provided
            from prompt_generator import PromptGenerator
            pg = PromptGenerator()
            prompts = pg.get_prompts(tool=tool)
        
        # Convert prompts to DataFrame format
        export_data = []
        for prompt in prompts:
            export_data.append({
                'Use_Case': prompt['use_case'],
                'Prompt': prompt['prompt'],
                'Tool': prompt['tool'],
                'Category': prompt['category'],
                'Expected_Output': prompt['expected_output'],
                'Tags': ','.join(prompt['tags']),
                'Created_Date': prompt['created_date'],
                'Version': prompt['version'],
                'Rating': prompt['rating'],
                'Usage_Count': prompt['usage_count']
            })
        
        df = pd.DataFrame(export_data)
        
        # Generate filename with timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'{tool.lower()}_prompts_export_{timestamp}.xlsx'
        file_path = os.path.join(self.exports_dir, filename)
        
        # Create Excel file
        with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Prompts', index=False)
            
            # Format the file
            workbook = writer.book
            sheet = writer.sheets['Prompts']
            
            # Auto-adjust column widths
            for column in sheet.columns:
                max_length = 0
                column_letter = column[0].column_letter
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)
                sheet.column_dimensions[column_letter].width = adjusted_width
        
        return file_path
    
    def import_prompts_from_excel(self, file_path: str) -> Dict:
        """Import prompts from Excel file"""
        try:
            df = pd.read_excel(file_path, sheet_name='Prompts')
            
            from prompt_generator import PromptGenerator
            pg = PromptGenerator()
            
            imported_count = 0
            errors = []
            
            for index, row in df.iterrows():
                try:
                    # Convert row to prompt format
                    prompt_data = {
                        'use_case': str(row.get('Use_Case', '')),
                        'prompt': str(row.get('Prompt', '')),
                        'tool': str(row.get('Tool', '')),
                        'category': str(row.get('Category', 'General')),
                        'expected_output': str(row.get('Expected_Output', '')),
                        'tags': str(row.get('Tags', '')).split(',') if row.get('Tags') else [],
                        'requirements': str(row.get('Requirements', '')).split(',') if row.get('Requirements') else [],
                        'context': str(row.get('Context', ''))
                    }
                    
                    # Validate required fields
                    if not prompt_data['use_case'] or not prompt_data['prompt'] or not prompt_data['tool']:
                        errors.append(f"Row {index + 2}: Missing required fields")
                        continue
                    
                    # Generate the prompt (this will save it)
                    pg.generate_prompt(**prompt_data)
                    imported_count += 1
                    
                except Exception as e:
                    errors.append(f"Row {index + 2}: {str(e)}")
            
            return {
                'status': 'success' if imported_count > 0 else 'warning',
                'imported_count': imported_count,
                'errors': errors,
                'message': f'Imported {imported_count} prompts successfully'
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to import Excel file: {str(e)}',
                'imported_count': 0,
                'errors': [str(e)]
            }
