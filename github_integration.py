import os
import json
import requests
from datetime import datetime
from typing import Dict, List, Optional
import base64
from pathlib import Path

class GitHubIntegration:
    """GitHub integration for version control and collaboration"""
    
    def __init__(self, github_token: str = None, repo_owner: str = None, repo_name: str = None):
        self.github_token = github_token or os.getenv('GITHUB_TOKEN')
        self.repo_owner = repo_owner or os.getenv('GITHUB_REPO_OWNER')
        self.repo_name = repo_name or os.getenv('GITHUB_REPO_NAME')
        self.base_url = 'https://api.github.com'
        self.headers = {
            'Authorization': f'token {self.github_token}',
            'Accept': 'application/vnd.github.v3+json',
            'Content-Type': 'application/json'
        }
        self.local_sync_dir = 'github_sync'
        os.makedirs(self.local_sync_dir, exist_ok=True)
    
    def is_configured(self) -> bool:
        """Check if GitHub integration is properly configured"""
        return all([self.github_token, self.repo_owner, self.repo_name])
    
    def test_connection(self) -> Dict:
        """Test GitHub API connection"""
        if not self.is_configured():
            return {
                'status': 'error',
                'message': 'GitHub integration not configured. Set GITHUB_TOKEN, GITHUB_REPO_OWNER, and GITHUB_REPO_NAME'
            }
        
        try:
            url = f'{self.base_url}/repos/{self.repo_owner}/{self.repo_name}'
            response = requests.get(url, headers=self.headers)
            
            if response.status_code == 200:
                repo_info = response.json()
                return {
                    'status': 'success',
                    'message': 'GitHub connection successful',
                    'repo_info': {
                        'name': repo_info['name'],
                        'description': repo_info.get('description', ''),
                        'private': repo_info['private'],
                        'default_branch': repo_info['default_branch'],
                        'last_updated': repo_info['updated_at']
                    }
                }
            else:
                return {
                    'status': 'error',
                    'message': f'GitHub API error: {response.status_code} - {response.text}'
                }
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Connection failed: {str(e)}'
            }
    
    def create_repository_structure(self) -> Dict:
        """Create initial repository structure for prompt templates"""
        if not self.is_configured():
            return {'status': 'error', 'message': 'GitHub not configured'}
        
        structure = {
            'templates/terraform/': 'Terraform prompt templates',
            'templates/ansible/': 'Ansible prompt templates', 
            'templates/jenkins/': 'Jenkins prompt templates',
            'templates/aws/': 'AWS prompt templates',
            'exports/': 'Generated Excel exports',
            'docs/': 'Documentation',
            'README.md': '# DevOps Prompt Templates Repository\n\nThis repository contains prompt templates for DevOps tools.'
        }
        
        results = []
        for path, content in structure.items():
            if path.endswith('/'):
                # Create directory with .gitkeep file
                result = self.create_or_update_file(f'{path}.gitkeep', f'# {content}')
            else:
                result = self.create_or_update_file(path, content)
            results.append(result)
        
        return {
            'status': 'success' if all(r['status'] == 'success' for r in results) else 'partial',
            'message': 'Repository structure created',
            'results': results
        }
    
    def sync_excel_template(self, tool: str, file_path: str, commit_message: str = None) -> Dict:
        """Sync Excel template to GitHub repository"""
        if not self.is_configured():
            return {'status': 'error', 'message': 'GitHub not configured'}
        
        if not os.path.exists(file_path):
            return {'status': 'error', 'message': f'File not found: {file_path}'}
        
        try:
            # Read file content and encode to base64
            with open(file_path, 'rb') as f:
                content = base64.b64encode(f.read()).decode('utf-8')
            
            filename = os.path.basename(file_path)
            github_path = f'templates/{tool.lower()}/{filename}'
            
            message = commit_message or f'Update {tool} template: {filename}'
            
            return self.create_or_update_file(github_path, content, message, is_binary=True)
            
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to sync Excel template: {str(e)}'
            }
    
    def sync_prompts_json(self, prompts_data: List[Dict], commit_message: str = None) -> Dict:
        """Sync prompts JSON data to GitHub"""
        if not self.is_configured():
            return {'status': 'error', 'message': 'GitHub not configured'}
        
        try:
            content = json.dumps(prompts_data, indent=2, ensure_ascii=False)
            message = commit_message or f'Update prompts database: {datetime.now().isoformat()}'
            
            return self.create_or_update_file('data/prompts.json', content, message)
            
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to sync prompts JSON: {str(e)}'
            }
    
    def sync_prompts_to_repo(self, prompts: List[Dict], commit_message: str = None) -> Dict:
        """Sync all prompts to GitHub repository"""
        if not self.is_configured():
            return {'status': 'error', 'message': 'GitHub not configured'}
        
        try:
            # Create prompts JSON file
            prompts_content = json.dumps(prompts, indent=2, ensure_ascii=False)
            
            # Upload prompts file
            result = self.create_or_update_file(
                'data/prompts.json',
                prompts_content,
                commit_message or 'Update prompts from DevOps Platform'
            )
            
            if result['status'] == 'success':
                # Create a summary file
                summary = {
                    'total_prompts': len(prompts),
                    'tools': list(set(p.get('tool', 'Unknown') for p in prompts)),
                    'categories': list(set(p.get('category', 'Unknown') for p in prompts)),
                    'last_updated': datetime.now().isoformat(),
                    'platform_version': '2.0.0'
                }
                
                summary_content = json.dumps(summary, indent=2)
                self.create_or_update_file(
                    'data/summary.json',
                    summary_content,
                    'Update prompts summary'
                )
                
                return {
                    'status': 'success',
                    'message': f'Successfully synced {len(prompts)} prompts to GitHub',
                    'commit_info': result.get('commit_info')
                }
            else:
                return result
                
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to sync prompts: {str(e)}'
            }

    def create_or_update_file(self, file_path: str, content: str, commit_message: str = None, is_binary: bool = False) -> Dict:
        """Create or update a file in the GitHub repository"""
        if not self.is_configured():
            return {'status': 'error', 'message': 'GitHub not configured'}
        
        try:
            # Get current file info (if exists)
            url = f'{self.base_url}/repos/{self.repo_owner}/{self.repo_name}/contents/{file_path}'
            response = requests.get(url, headers=self.headers)
            
            sha = None
            if response.status_code == 200:
                sha = response.json()['sha']
            
            # Prepare content
            if is_binary:
                content_encoded = content  # Already base64 encoded
            else:
                content_encoded = base64.b64encode(content.encode('utf-8')).decode('utf-8')
            
            # Create/update file
            data = {
                'message': commit_message or f'Update {file_path}',
                'content': content_encoded
            }
            
            if sha:
                data['sha'] = sha
            
            response = requests.put(url, headers=self.headers, json=data)
            
            if response.status_code in [200, 201]:
                return {
                    'status': 'success',
                    'message': f'File {file_path} {"updated" if sha else "created"} successfully',
                    'commit_info': response.json()['commit']
                }
            else:
                return {
                    'status': 'error',
                    'message': f'GitHub API error: {response.status_code} - {response.text}'
                }
                
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to create/update file: {str(e)}'
            }
    
    def download_file(self, file_path: str, local_path: str = None) -> Dict:
        """Download file from GitHub repository"""
        if not self.is_configured():
            return {'status': 'error', 'message': 'GitHub not configured'}
        
        try:
            url = f'{self.base_url}/repos/{self.repo_owner}/{self.repo_name}/contents/{file_path}'
            response = requests.get(url, headers=self.headers)
            
            if response.status_code == 200:
                file_info = response.json()
                content = base64.b64decode(file_info['content']).decode('utf-8')
                
                if local_path:
                    os.makedirs(os.path.dirname(local_path), exist_ok=True)
                    with open(local_path, 'w', encoding='utf-8') as f:
                        f.write(content)
                
                return {
                    'status': 'success',
                    'message': f'File {file_path} downloaded successfully',
                    'content': content,
                    'local_path': local_path
                }
            else:
                return {
                    'status': 'error',
                    'message': f'File not found or GitHub API error: {response.status_code}'
                }
                
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to download file: {str(e)}'
            }
    
    def list_repository_files(self, path: str = '') -> Dict:
        """List files in repository path"""
        if not self.is_configured():
            return {'status': 'error', 'message': 'GitHub not configured'}
        
        try:
            url = f'{self.base_url}/repos/{self.repo_owner}/{self.repo_name}/contents/{path}'
            response = requests.get(url, headers=self.headers)
            
            if response.status_code == 200:
                files = response.json()
                file_list = []
                
                for file_info in files:
                    file_list.append({
                        'name': file_info['name'],
                        'path': file_info['path'],
                        'type': file_info['type'],
                        'size': file_info.get('size', 0),
                        'download_url': file_info.get('download_url'),
                        'last_modified': file_info.get('last_modified', 'Unknown')
                    })
                
                return {
                    'status': 'success',
                    'message': f'Found {len(file_list)} items in {path or "root"}',
                    'files': file_list
                }
            else:
                return {
                    'status': 'error',
                    'message': f'GitHub API error: {response.status_code}'
                }
                
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to list files: {str(e)}'
            }
    
    def create_webhook(self, webhook_url: str, events: List[str] = None) -> Dict:
        """Create webhook for repository updates"""
        if not self.is_configured():
            return {'status': 'error', 'message': 'GitHub not configured'}
        
        events = events or ['push', 'pull_request']
        
        try:
            url = f'{self.base_url}/repos/{self.repo_owner}/{self.repo_name}/hooks'
            data = {
                'name': 'web',
                'active': True,
                'events': events,
                'config': {
                    'url': webhook_url,
                    'content_type': 'json'
                }
            }
            
            response = requests.post(url, headers=self.headers, json=data)
            
            if response.status_code == 201:
                webhook_info = response.json()
                return {
                    'status': 'success',
                    'message': 'Webhook created successfully',
                    'webhook_id': webhook_info['id'],
                    'webhook_url': webhook_info['url']
                }
            else:
                return {
                    'status': 'error',
                    'message': f'Failed to create webhook: {response.status_code} - {response.text}'
                }
                
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to create webhook: {str(e)}'
            }
    
    def get_commit_history(self, file_path: str = None, limit: int = 10) -> Dict:
        """Get commit history for repository or specific file"""
        if not self.is_configured():
            return {'status': 'error', 'message': 'GitHub not configured'}
        
        try:
            url = f'{self.base_url}/repos/{self.repo_owner}/{self.repo_name}/commits'
            params = {'per_page': limit}
            
            if file_path:
                params['path'] = file_path
            
            response = requests.get(url, headers=self.headers, params=params)
            
            if response.status_code == 200:
                commits = response.json()
                commit_history = []
                
                for commit in commits:
                    commit_history.append({
                        'sha': commit['sha'][:8],
                        'message': commit['commit']['message'],
                        'author': commit['commit']['author']['name'],
                        'date': commit['commit']['author']['date'],
                        'url': commit['html_url']
                    })
                
                return {
                    'status': 'success',
                    'message': f'Retrieved {len(commit_history)} commits',
                    'commits': commit_history
                }
            else:
                return {
                    'status': 'error',
                    'message': f'GitHub API error: {response.status_code}'
                }
                
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to get commit history: {str(e)}'
            }
    
    def auto_sync_templates(self) -> Dict:
        """Automatically sync all Excel templates to GitHub"""
        if not self.is_configured():
            return {'status': 'error', 'message': 'GitHub not configured'}
        
        results = []
        templates_dir = 'excel_templates'
        enhanced_dir = 'enhanced_templates'
        
        # Sync regular templates
        if os.path.exists(templates_dir):
            for filename in os.listdir(templates_dir):
                if filename.endswith('.xlsx'):
                    tool = filename.split('_')[0]
                    file_path = os.path.join(templates_dir, filename)
                    result = self.sync_excel_template(tool, file_path)
                    results.append({
                        'file': filename,
                        'result': result
                    })
        
        # Sync enhanced templates
        if os.path.exists(enhanced_dir):
            for filename in os.listdir(enhanced_dir):
                if filename.endswith('.xlsx'):
                    tool = filename.split('_')[0]
                    file_path = os.path.join(enhanced_dir, filename)
                    result = self.sync_excel_template(f'{tool}_enhanced', file_path)
                    results.append({
                        'file': filename,
                        'result': result
                    })
        
        # Sync prompts data
        prompts_file = 'data/prompts.json'
        if os.path.exists(prompts_file):
            with open(prompts_file, 'r', encoding='utf-8') as f:
                prompts_data = json.load(f)
            
            sync_result = self.sync_prompts_json(prompts_data)
            results.append({
                'file': 'prompts.json',
                'result': sync_result
            })
        
        success_count = sum(1 for r in results if r['result']['status'] == 'success')
        
        return {
            'status': 'success' if success_count == len(results) else 'partial',
            'message': f'Synced {success_count}/{len(results)} files to GitHub',
            'results': results
        }
