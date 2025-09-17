import pandas as pd
import os
from datetime import datetime
from typing import Dict, List
import json

class EnhancedExcelManager:
    """Enhanced Excel Manager with expanded use cases and cloud sync capabilities"""
    
    def __init__(self):
        self.templates_dir = 'excel_templates'
        self.exports_dir = 'generated_prompts'
        self.enhanced_templates_dir = 'enhanced_templates'
        os.makedirs(self.templates_dir, exist_ok=True)
        os.makedirs(self.exports_dir, exist_ok=True)
        os.makedirs(self.enhanced_templates_dir, exist_ok=True)
    
    def get_enhanced_terraform_templates(self) -> List[Dict]:
        """Get expanded Terraform template data with advanced use cases"""
        return [
            # Original templates (keeping existing)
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
                'Dependencies': 'AWS CLI configured',
                'Prerequisites': 'AWS account, Terraform installed',
                'Execution_Environment': 'Local or CI/CD pipeline'
            },
            # NEW ENHANCED TEMPLATES
            {
                'Use_Case': 'Multi-Cloud Infrastructure Setup',
                'Prompt': 'Design a Terraform configuration that provisions similar infrastructure across AWS, Azure, and GCP. Include provider abstractions, variable mapping for cloud-specific resources, and unified outputs. Support conditional deployment based on target cloud.',
                'Tool': 'Terraform',
                'Category': 'Multi-Cloud',
                'Expected_Output': 'Multi-provider Terraform configuration with conditional logic',
                'Tags': 'multi-cloud,aws,azure,gcp,provider-abstraction',
                'Requirements': 'Multiple cloud provider configurations, conditional logic, variable mapping',
                'Complexity': 'Expert',
                'Estimated_Time': '180 minutes',
                'Dependencies': 'AWS, Azure, GCP CLI tools configured',
                'Prerequisites': 'Multi-cloud accounts, advanced Terraform knowledge',
                'Execution_Environment': 'Dedicated deployment environment'
            },
            {
                'Use_Case': 'Custom Terraform Modules with Registry',
                'Prompt': 'Create reusable Terraform modules for common infrastructure patterns (VPC, EKS, RDS) with proper versioning, documentation, and publishing to a private Terraform registry. Include module testing and validation.',
                'Tool': 'Terraform',
                'Category': 'Modules',
                'Expected_Output': 'Reusable modules with registry configuration and tests',
                'Tags': 'modules,registry,reusable,testing,versioning',
                'Requirements': 'Module structure, versioning strategy, testing framework',
                'Complexity': 'Advanced',
                'Estimated_Time': '240 minutes',
                'Dependencies': 'Terraform registry, testing tools',
                'Prerequisites': 'Module design patterns, registry access',
                'Execution_Environment': 'Development and testing environment'
            },
            {
                'Use_Case': 'Infrastructure State Management at Scale',
                'Prompt': 'Implement advanced Terraform state management for large organizations including remote state backends, state locking, workspace strategies, and automated state backup and recovery procedures.',
                'Tool': 'Terraform',
                'Category': 'State Management',
                'Expected_Output': 'Enterprise-grade state management configuration',
                'Tags': 'state-management,remote-backend,workspaces,locking,backup',
                'Requirements': 'Remote backend, locking mechanism, backup strategy',
                'Complexity': 'Expert',
                'Estimated_Time': '150 minutes',
                'Dependencies': 'S3/Azure Storage, DynamoDB/Cosmos DB',
                'Prerequisites': 'Understanding of Terraform state, backend configuration',
                'Execution_Environment': 'Production infrastructure environment'
            },
            {
                'Use_Case': 'Cost Optimization Infrastructure',
                'Prompt': 'Design Terraform configuration focused on cost optimization including spot instances, reserved capacity, right-sizing policies, automated resource scheduling, and cost monitoring with alerts.',
                'Tool': 'Terraform',
                'Category': 'Cost Optimization',
                'Expected_Output': 'Cost-optimized infrastructure with monitoring',
                'Tags': 'cost-optimization,spot-instances,scheduling,monitoring,alerts',
                'Requirements': 'Cost analysis, scheduling automation, monitoring setup',
                'Complexity': 'Advanced',
                'Estimated_Time': '120 minutes',
                'Dependencies': 'CloudWatch, Cost Explorer APIs',
                'Prerequisites': 'Cost optimization knowledge, monitoring tools',
                'Execution_Environment': 'Production with cost monitoring'
            },
            {
                'Use_Case': 'Zero-Downtime Blue-Green Deployment Infrastructure',
                'Prompt': 'Create Terraform configuration for blue-green deployment infrastructure including dual environments, traffic switching mechanisms, automated rollback capabilities, and health checking.',
                'Tool': 'Terraform',
                'Category': 'Deployment',
                'Expected_Output': 'Blue-green deployment infrastructure setup',
                'Tags': 'blue-green,deployment,zero-downtime,rollback,health-checks',
                'Requirements': 'Dual environments, load balancer configuration, health checks',
                'Complexity': 'Advanced',
                'Estimated_Time': '200 minutes',
                'Dependencies': 'Load balancers, health check systems',
                'Prerequisites': 'Deployment strategy knowledge, networking concepts',
                'Execution_Environment': 'Production deployment pipeline'
            }
        ]
    
    def get_enhanced_ansible_templates(self) -> List[Dict]:
        """Get expanded Ansible template data with advanced use cases"""
        return [
            # Original templates maintained...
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
                'Dependencies': 'Target servers, SSH access, sudo privileges',
                'Prerequisites': 'Basic Ansible knowledge, SSL certificates',
                'Execution_Environment': 'Ansible control node'
            },
            # NEW ENHANCED TEMPLATES
            {
                'Use_Case': 'Advanced Security Hardening with CIS Benchmarks',
                'Prompt': 'Develop comprehensive Ansible playbook for enterprise security hardening following CIS benchmarks. Include user account policies, SSH hardening, filesystem security, network configuration, logging, and compliance reporting.',
                'Tool': 'Ansible',
                'Category': 'Security',
                'Expected_Output': 'Enterprise security hardening playbook with compliance reports',
                'Tags': 'security,hardening,cis-benchmarks,compliance,audit,ssh',
                'Requirements': 'CIS benchmark implementation, compliance checking, reporting',
                'Complexity': 'Expert',
                'Estimated_Time': '300 minutes',
                'Dependencies': 'Audit tools, compliance frameworks',
                'Prerequisites': 'Security expertise, CIS benchmark knowledge',
                'Execution_Environment': 'Secure environment with audit capabilities'
            },
            {
                'Use_Case': 'Automated User and Group Management at Scale',
                'Prompt': 'Create Ansible playbook for large-scale user and group management including LDAP integration, automated provisioning/deprovisioning, role-based access control, and audit trail maintenance.',
                'Tool': 'Ansible',
                'Category': 'User Management',
                'Expected_Output': 'Scalable user management automation with LDAP integration',
                'Tags': 'user-management,ldap,rbac,provisioning,audit,automation',
                'Requirements': 'LDAP integration, RBAC implementation, audit logging',
                'Complexity': 'Advanced',
                'Estimated_Time': '180 minutes',
                'Dependencies': 'LDAP server, directory services',
                'Prerequisites': 'LDAP knowledge, user management concepts',
                'Execution_Environment': 'Enterprise directory environment'
            },
            {
                'Use_Case': 'Zero-Downtime Application Updates',
                'Prompt': 'Implement Ansible playbook for zero-downtime application deployments using rolling updates, health checks, automatic rollback on failure, and load balancer integration.',
                'Tool': 'Ansible',
                'Category': 'Deployment',
                'Expected_Output': 'Zero-downtime deployment automation',
                'Tags': 'zero-downtime,rolling-updates,health-checks,rollback,load-balancer',
                'Requirements': 'Rolling update strategy, health monitoring, rollback mechanism',
                'Complexity': 'Advanced',
                'Estimated_Time': '150 minutes',
                'Dependencies': 'Load balancers, health check endpoints',
                'Prerequisites': 'Deployment strategies, load balancing concepts',
                'Execution_Environment': 'Production deployment environment'
            },
            {
                'Use_Case': 'Infrastructure Compliance and Drift Detection',
                'Prompt': 'Create Ansible playbook for continuous compliance monitoring and configuration drift detection. Include baseline configuration enforcement, compliance reporting, and automated remediation.',
                'Tool': 'Ansible',
                'Category': 'Compliance',
                'Expected_Output': 'Compliance monitoring and drift detection automation',
                'Tags': 'compliance,drift-detection,monitoring,remediation,baseline',
                'Requirements': 'Configuration baselines, compliance frameworks, monitoring',
                'Complexity': 'Advanced',
                'Estimated_Time': '200 minutes',
                'Dependencies': 'Monitoring tools, compliance frameworks',
                'Prerequisites': 'Compliance knowledge, configuration management',
                'Execution_Environment': 'Compliance monitoring environment'
            },
            {
                'Use_Case': 'Multi-Environment Secret Management',
                'Prompt': 'Develop Ansible playbook for secure secret management across multiple environments using Ansible Vault, HashiCorp Vault, or AWS Secrets Manager. Include secret rotation and access auditing.',
                'Tool': 'Ansible',
                'Category': 'Security',
                'Expected_Output': 'Secure secret management automation',
                'Tags': 'secrets,vault,rotation,security,multi-environment,audit',
                'Requirements': 'Secret management system, rotation policies, access controls',
                'Complexity': 'Advanced',
                'Estimated_Time': '120 minutes',
                'Dependencies': 'Vault systems, secret management tools',
                'Prerequisites': 'Secret management concepts, security practices',
                'Execution_Environment': 'Secure environment with vault access'
            }
        ]
    
    def get_enhanced_jenkins_templates(self) -> List[Dict]:
        """Get expanded Jenkins template data with advanced use cases"""
        return [
            # Original templates maintained...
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
                'Dependencies': 'Jenkins plugins, Docker, deployment targets',
                'Prerequisites': 'Jenkins basics, Docker knowledge',
                'Execution_Environment': 'Jenkins server with required plugins'
            },
            # NEW ENHANCED TEMPLATES
            {
                'Use_Case': 'Blue Ocean Visual Pipeline for Complex Workflows',
                'Prompt': 'Design Jenkins Blue Ocean pipeline for complex multi-service applications with visual workflow management, parallel builds, approval gates, and comprehensive reporting.',
                'Tool': 'Jenkins',
                'Category': 'Blue Ocean',
                'Expected_Output': 'Blue Ocean pipeline with visual workflow and reporting',
                'Tags': 'blue-ocean,visual-pipeline,multi-service,approval-gates,reporting',
                'Requirements': 'Blue Ocean plugin, visual workflow design, approval processes',
                'Complexity': 'Advanced',
                'Estimated_Time': '120 minutes',
                'Dependencies': 'Blue Ocean plugin, approval systems',
                'Prerequisites': 'Blue Ocean knowledge, complex workflow design',
                'Execution_Environment': 'Jenkins with Blue Ocean enabled'
            },
            {
                'Use_Case': 'Pipeline-as-Code for Monorepo Architecture',
                'Prompt': 'Implement Jenkins pipeline-as-code solution for monorepo architecture with selective building, dependency management, parallel execution, and intelligent testing strategies.',
                'Tool': 'Jenkins',
                'Category': 'Monorepo',
                'Expected_Output': 'Monorepo pipeline with selective build and dependency management',
                'Tags': 'monorepo,pipeline-as-code,selective-build,dependencies,parallel',
                'Requirements': 'Monorepo structure, dependency tracking, selective build logic',
                'Complexity': 'Expert',
                'Estimated_Time': '240 minutes',
                'Dependencies': 'Monorepo tools, dependency analyzers',
                'Prerequisites': 'Monorepo concepts, advanced pipeline design',
                'Execution_Environment': 'Jenkins with monorepo plugins'
            },
            {
                'Use_Case': 'Enterprise Security Scanning Pipeline',
                'Prompt': 'Create comprehensive security scanning pipeline including SAST, DAST, dependency scanning, container scanning, and infrastructure security checks with automated reporting and compliance tracking.',
                'Tool': 'Jenkins',
                'Category': 'Security',
                'Expected_Output': 'Complete security scanning pipeline with compliance reporting',
                'Tags': 'security,sast,dast,container-scanning,compliance,automated-reporting',
                'Requirements': 'Multiple security tools integration, compliance frameworks',
                'Complexity': 'Expert',
                'Estimated_Time': '200 minutes',
                'Dependencies': 'Security scanning tools, compliance systems',
                'Prerequisites': 'Security scanning knowledge, compliance requirements',
                'Execution_Environment': 'Secure Jenkins environment'
            },
            {
                'Use_Case': 'Multi-Cloud Deployment Pipeline',
                'Prompt': 'Design Jenkins pipeline for multi-cloud deployments supporting AWS, Azure, and GCP with environment-specific configurations, credential management, and deployment verification.',
                'Tool': 'Jenkins',
                'Category': 'Multi-Cloud',
                'Expected_Output': 'Multi-cloud deployment pipeline with credential management',
                'Tags': 'multi-cloud,aws,azure,gcp,credentials,deployment-verification',
                'Requirements': 'Multi-cloud integration, credential management, verification',
                'Complexity': 'Expert',
                'Estimated_Time': '180 minutes',
                'Dependencies': 'Cloud CLI tools, credential management systems',
                'Prerequisites': 'Multi-cloud knowledge, deployment strategies',
                'Execution_Environment': 'Jenkins with multi-cloud access'
            },
            {
                'Use_Case': 'Performance Testing and Load Testing Pipeline',
                'Prompt': 'Implement Jenkins pipeline for automated performance and load testing including test environment provisioning, test execution, results analysis, and performance regression detection.',
                'Tool': 'Jenkins',
                'Category': 'Performance Testing',
                'Expected_Output': 'Automated performance testing pipeline with analysis',
                'Tags': 'performance-testing,load-testing,automation,regression-detection',
                'Requirements': 'Performance testing tools, environment provisioning, analysis',
                'Complexity': 'Advanced',
                'Estimated_Time': '160 minutes',
                'Dependencies': 'Performance testing tools, monitoring systems',
                'Prerequisites': 'Performance testing knowledge, tool expertise',
                'Execution_Environment': 'Jenkins with performance testing capabilities'
            }
        ]
    
    def get_enhanced_aws_templates(self) -> List[Dict]:
        """Get AWS-specific template data with advanced use cases"""
        return [
            {
                'Use_Case': 'Multi-Account Security Baseline',
                'Prompt': 'Design AWS multi-account security baseline using AWS Organizations, Control Tower, and Security Hub. Include account provisioning, guardrails, compliance monitoring, and centralized logging.',
                'Tool': 'AWS',
                'Category': 'Security',
                'Expected_Output': 'Multi-account security baseline configuration',
                'Tags': 'multi-account,security,organizations,control-tower,compliance',
                'Requirements': 'AWS Organizations, Control Tower, Security Hub setup',
                'Complexity': 'Expert',
                'Estimated_Time': '300 minutes',
                'Dependencies': 'AWS Organizations, multiple AWS accounts',
                'Prerequisites': 'AWS enterprise knowledge, security expertise',
                'Execution_Environment': 'AWS enterprise environment'
            },
            {
                'Use_Case': 'Cost Optimization and FinOps Implementation',
                'Prompt': 'Implement comprehensive AWS cost optimization strategy including automated resource rightsizing, reserved instance recommendations, spot instance utilization, and detailed cost allocation with automated reporting.',
                'Tool': 'AWS',
                'Category': 'Cost Optimization',
                'Expected_Output': 'Complete cost optimization automation framework',
                'Tags': 'cost-optimization,finops,rightsizing,reserved-instances,automation',
                'Requirements': 'Cost analysis tools, automation scripts, reporting dashboard',
                'Complexity': 'Advanced',
                'Estimated_Time': '240 minutes',
                'Dependencies': 'AWS Cost Explorer, Trusted Advisor, Lambda',
                'Prerequisites': 'FinOps knowledge, AWS cost management',
                'Execution_Environment': 'AWS account with cost management access'
            },
            {
                'Use_Case': 'Disaster Recovery and Business Continuity',
                'Prompt': 'Design comprehensive AWS disaster recovery solution including cross-region replication, automated failover, backup strategies, and business continuity testing procedures.',
                'Tool': 'AWS',
                'Category': 'Disaster Recovery',
                'Expected_Output': 'Complete DR solution with automated failover',
                'Tags': 'disaster-recovery,cross-region,failover,backup,business-continuity',
                'Requirements': 'Multi-region setup, replication strategies, testing procedures',
                'Complexity': 'Expert',
                'Estimated_Time': '360 minutes',
                'Dependencies': 'Multiple AWS regions, backup services',
                'Prerequisites': 'DR planning expertise, AWS architecture knowledge',
                'Execution_Environment': 'Multi-region AWS environment'
            },
            {
                'Use_Case': 'Serverless Application Architecture',
                'Prompt': 'Create comprehensive serverless application architecture using Lambda, API Gateway, DynamoDB, and EventBridge with monitoring, security, and cost optimization.',
                'Tool': 'AWS',
                'Category': 'Serverless',
                'Expected_Output': 'Complete serverless application architecture',
                'Tags': 'serverless,lambda,api-gateway,dynamodb,eventbridge,monitoring',
                'Requirements': 'Serverless design patterns, monitoring setup, security implementation',
                'Complexity': 'Advanced',
                'Estimated_Time': '200 minutes',
                'Dependencies': 'AWS serverless services, monitoring tools',
                'Prerequisites': 'Serverless architecture knowledge, AWS services',
                'Execution_Environment': 'AWS account with serverless services'
            },
            {
                'Use_Case': 'Data Lake and Analytics Platform',
                'Prompt': 'Design AWS data lake architecture using S3, Glue, Athena, and QuickSight with data ingestion, transformation, security, and analytics capabilities.',
                'Tool': 'AWS',
                'Category': 'Data Analytics',
                'Expected_Output': 'Complete data lake and analytics platform',
                'Tags': 'data-lake,s3,glue,athena,quicksight,analytics,etl',
                'Requirements': 'Data architecture design, ETL processes, security controls',
                'Complexity': 'Advanced',
                'Estimated_Time': '280 minutes',
                'Dependencies': 'AWS analytics services, data sources',
                'Prerequisites': 'Data architecture knowledge, AWS analytics services',
                'Execution_Environment': 'AWS account with data services'
            }
        ]
    
    def create_enhanced_templates(self):
        """Create enhanced Excel templates with expanded use cases"""
        tools_data = {
            'terraform_enhanced': self.get_enhanced_terraform_templates(),
            'ansible_enhanced': self.get_enhanced_ansible_templates(),
            'jenkins_enhanced': self.get_enhanced_jenkins_templates(),
            'aws_enhanced': self.get_enhanced_aws_templates()
        }
        
        for tool, data in tools_data.items():
            self._create_enhanced_excel_template(tool, data)
    
    def create_all_enhanced_templates(self) -> str:
        """Create all enhanced Excel templates"""
        try:
            # Create individual templates
            terraform_file = self.create_enhanced_template('terraform')
            ansible_file = self.create_enhanced_template('ansible')
            jenkins_file = self.create_enhanced_template('jenkins')
            aws_file = self.create_enhanced_template('aws')
            
            return f"All enhanced templates created: {terraform_file}, {ansible_file}, {jenkins_file}, {aws_file}"
        except Exception as e:
            raise Exception(f"Failed to create enhanced templates: {str(e)}")
    
    def create_enhanced_template(self, tool: str) -> str:
        """Create enhanced template for specific tool"""
        if tool == 'terraform':
            templates = self.get_enhanced_terraform_templates()
        elif tool == 'ansible':
            templates = self.get_enhanced_ansible_templates()
        elif tool == 'jenkins':
            templates = self.get_enhanced_jenkins_templates()
        elif tool == 'aws':
            templates = self.get_enhanced_aws_templates()
        else:
            raise ValueError(f"Unknown tool: {tool}")
        
        # Create enhanced template
        return self._create_enhanced_excel_template(templates, tool)
    
    def _create_enhanced_excel_template(self, templates: List[Dict], tool: str) -> str:
        """Create enhanced Excel template with expanded metadata"""
        try:
            import pandas as pd
            from openpyxl import Workbook
            from openpyxl.utils.dataframe import dataframe_to_rows
            
            # Create workbook
            wb = Workbook()
            ws = wb.active
            ws.title = f"{tool.title()} Enhanced Prompts"
            
            # Define headers
            headers = [
                'Use_Case', 'Prompt', 'Tool', 'Category', 'Expected_Output', 
                'Tags', 'Requirements', 'Complexity', 'Estimated_Time', 
                'Dependencies', 'Prerequisites', 'Execution_Environment'
            ]
            
            # Add headers
            for col, header in enumerate(headers, 1):
                ws.cell(row=1, column=col, value=header)
            
            # Add data
            for row_idx, template in enumerate(templates, 2):
                for col_idx, header in enumerate(headers, 1):
                    value = template.get(header, '')
                    ws.cell(row=row_idx, column=col_idx, value=value)
            
            # Save file
            filename = f'enhanced_{tool}_prompts_template.xlsx'
            filepath = os.path.join(self.enhanced_templates_dir, filename)
            wb.save(filepath)
            
            return filename
            
        except Exception as e:
            raise Exception(f"Failed to create enhanced template for {tool}: {str(e)}")

        except ImportError:
            # Skip advanced formatting if openpyxl.styles not available
            pass
    
    def _format_enhanced_excel(self, writer, df):
        """Apply enhanced formatting to Excel file"""
        try:
            from openpyxl.styles import Font, PatternFill, Alignment
            workbook = writer.book
            
            # Format main sheet
            prompts_sheet = writer.sheets['Prompts']
            
            # Set column widths
            column_widths = {
                'A': 25,  # Use_Case
                'B': 60,  # Prompt
                'C': 12,  # Tool
                'D': 15,  # Category
                'E': 30,  # Expected_Output
                'F': 20,  # Tags
                'G': 25,  # Requirements
                'H': 12,  # Complexity
                'I': 15,  # Estimated_Time
                'J': 25,  # Dependencies
                'K': 25,  # Prerequisites
                'L': 20   # Execution_Environment
            }
            
            for col, width in column_widths.items():
                prompts_sheet.column_dimensions[col].width = width
            
            # Header formatting
            header_font = Font(bold=True, color='FFFFFF')
            header_fill = PatternFill(start_color='2E86AB', end_color='2E86AB', fill_type='solid')
            header_alignment = Alignment(horizontal='center', vertical='center')
            
            for cell in prompts_sheet[1]:
                cell.font = header_font
                cell.fill = header_fill
                cell.alignment = header_alignment
            
            # Complexity color coding
            complexity_colors = {
                'Beginner': 'C7F9CC',
                'Intermediate': 'FFF3CD',
                'Advanced': 'F8D7DA',
                'Expert': 'D1ECF1'
            }
            
            for row in prompts_sheet.iter_rows(min_row=2):
                complexity_cell = row[7]  # H column (Complexity)
                if complexity_cell.value in complexity_colors:
                    fill = PatternFill(start_color=complexity_colors[complexity_cell.value], 
                                     end_color=complexity_colors[complexity_cell.value], 
                                     fill_type='solid')
                    complexity_cell.fill = fill
                    
        except ImportError:
            # Skip advanced formatting if openpyxl.styles not available
            pass
