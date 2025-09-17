from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import os
from dotenv import load_dotenv
from prompt_generator import PromptGenerator
from excel_manager import ExcelManager
from enhanced_excel_manager import EnhancedExcelManager
from github_integration import GitHubIntegration
from dashboard_analytics import DashboardAnalytics
import json
from datetime import datetime

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-key')
CORS(app)

# Initialize managers
prompt_generator = PromptGenerator()
excel_manager = ExcelManager()
enhanced_excel_manager = EnhancedExcelManager()
github_integration = GitHubIntegration()
dashboard_analytics = DashboardAnalytics()

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/browse')
def browse_prompts():
    """Browse existing prompts page"""
    prompts = prompt_generator.get_all_prompts()
    tools = prompt_generator.get_available_tools()
    categories = prompt_generator.get_categories()
    return render_template('browse.html', prompts=prompts, tools=tools, categories=categories)

@app.route('/generate')
def generate_page():
    """Generate new prompt page"""
    tools = prompt_generator.get_available_tools()
    return render_template('generate.html', tools=tools)

@app.route('/analytics')
def analytics_page():
    """Enhanced analytics dashboard page"""
    return render_template('analytics.html')

@app.route('/templates')
def templates_page():
    """Excel templates page"""
    templates = excel_manager.get_available_templates()
    return render_template('templates.html', templates=templates)

# API Routes
@app.route('/api/prompts', methods=['GET'])
def api_get_prompts():
    """Get all prompts with optional filtering"""
    tool = request.args.get('tool')
    category = request.args.get('category')
    search = request.args.get('search')
    
    prompts = prompt_generator.get_prompts(tool=tool, category=category, search=search)
    return jsonify(prompts)

@app.route('/api/prompts/generate', methods=['POST'])
def api_generate_prompt():
    """Generate a new prompt"""
    data = request.json
    
    required_fields = ['use_case', 'tool']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'Missing required field: {field}'}), 400
    
    try:
        result = prompt_generator.generate_prompt(
            use_case=data['use_case'],
            tool=data['tool'],
            category=data.get('category', 'General'),
            requirements=data.get('requirements', []),
            context=data.get('context', '')
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/prompts/search', methods=['GET'])
def api_search_prompts():
    """Search prompts"""
    query = request.args.get('q', '')
    tool = request.args.get('tool')
    category = request.args.get('category')
    
    results = prompt_generator.search_prompts(query, tool=tool, category=category)
    return jsonify(results)

@app.route('/api/prompts/feedback', methods=['POST'])
def api_submit_feedback():
    """Submit feedback for a prompt"""
    data = request.json
    
    required_fields = ['prompt_id', 'rating']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'Missing required field: {field}'}), 400
    
    result = prompt_generator.submit_feedback(
        prompt_id=data['prompt_id'],
        rating=data['rating'],
        comment=data.get('comment', '')
    )
    return jsonify(result)

@app.route('/api/excel/download/<tool>')
def api_download_excel(tool):
    """Download Excel template for a specific tool"""
    try:
        file_path = excel_manager.get_template_path(tool)
        if not file_path or not os.path.exists(file_path):
            return jsonify({'error': 'Template not found'}), 404
        
        return send_file(
            file_path,
            as_attachment=True,
            download_name=f'{tool}_prompts_template.xlsx'
        )
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/excel/generate/<tool>')
def api_generate_excel(tool):
    """Generate and download Excel file with current prompts"""
    try:
        file_path = excel_manager.generate_excel_export(tool)
        return send_file(
            file_path,
            as_attachment=True,
            download_name=f'{tool}_prompts_{datetime.now().strftime("%Y%m%d")}.xlsx'
        )
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Phase 2 API Routes - Enhanced Features

@app.route('/api/analytics')
def api_get_analytics():
    """Get comprehensive dashboard analytics"""
    try:
        analytics = dashboard_analytics.get_comprehensive_analytics()
        return jsonify({'status': 'success', 'data': analytics})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/enhanced-templates')
def api_get_enhanced_templates():
    """Get enhanced Excel templates with expanded use cases"""
    try:
        templates = {
            'terraform': enhanced_excel_manager.get_enhanced_terraform_templates(),
            'ansible': enhanced_excel_manager.get_enhanced_ansible_templates(),
            'jenkins': enhanced_excel_manager.get_enhanced_jenkins_templates(),
            'aws': enhanced_excel_manager.get_enhanced_aws_templates()
        }
        return jsonify({'status': 'success', 'templates': templates})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/enhanced-templates/export', methods=['POST'])
def api_export_enhanced_templates():
    """Export enhanced templates to Excel"""
    try:
        data = request.get_json()
        tool = data.get('tool', 'all')
        
        if tool == 'all':
            filename = enhanced_excel_manager.create_all_enhanced_templates()
        else:
            filename = enhanced_excel_manager.create_enhanced_template(tool)
        
        return jsonify({
            'status': 'success',
            'message': f'Enhanced templates exported successfully',
            'filename': filename
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/github/status')
def api_github_status():
    """Get GitHub integration status"""
    try:
        if not github_integration.is_configured():
            return jsonify({
                'status': 'not_configured',
                'message': 'GitHub integration not configured'
            })
        
        connection_test = github_integration.test_connection()
        return jsonify(connection_test)
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/github/sync', methods=['POST'])
def api_github_sync():
    """Sync prompts with GitHub repository"""
    try:
        if not github_integration.is_configured():
            return jsonify({
                'status': 'error',
                'message': 'GitHub integration not configured'
            }), 400
        
        data = request.get_json()
        commit_message = data.get('commit_message', 'Update prompts from DevOps Platform')
        
        # Get current prompts and sync to GitHub
        prompts = prompt_generator.get_all_prompts()
        result = github_integration.sync_prompts_to_repo(prompts, commit_message)
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/github/commits')
def api_github_commits():
    """Get recent GitHub commits"""
    try:
        if not github_integration.is_configured():
            return jsonify({
                'status': 'error',
                'message': 'GitHub integration not configured'
            }), 400
        
        commits = github_integration.get_commit_history(limit=10)
        return jsonify({'status': 'success', 'commits': commits})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/usage/track', methods=['POST'])
def api_track_usage():
    """Track usage analytics"""
    try:
        data = request.get_json()
        dashboard_analytics.track_usage(
            action=data.get('action'),
            tool=data.get('tool'),
            prompt_id=data.get('prompt_id'),
            user_agent=request.headers.get('User-Agent')
        )
        return jsonify({'status': 'success'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/stats')
def api_get_stats():
    """Get platform statistics"""
    stats = {
        'total_prompts': len(prompt_generator.get_all_prompts()),
        'tools_count': len(prompt_generator.get_available_tools()),
        'categories_count': len(prompt_generator.get_categories()),
        'recent_prompts': prompt_generator.get_recent_prompts(5)
    }
    return jsonify(stats)

if __name__ == '__main__':
    # Ensure required directories exist
    os.makedirs('excel_templates', exist_ok=True)
    os.makedirs('generated_prompts', exist_ok=True)
    os.makedirs('data', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    os.makedirs('templates', exist_ok=True)
    
    # Initialize default templates
    excel_manager.initialize_default_templates()
    
    # Ensure Phase 2 directories exist
    os.makedirs('enhanced_templates', exist_ok=True)
    os.makedirs('github_sync', exist_ok=True)
    
    # Create enhanced templates on startup
    try:
        enhanced_excel_manager.create_all_enhanced_templates()
        print("✅ Enhanced Excel templates created successfully")
    except Exception as e:
        print(f"⚠️  Warning: Could not create enhanced templates: {e}")
    
    # Test GitHub integration if configured
    if github_integration.is_configured():
        connection_test = github_integration.test_connection()
        if connection_test['status'] == 'success':
            print("✅ GitHub integration configured and connected")
        else:
            print(f"⚠️  GitHub integration issue: {connection_test['message']}")
    else:
        print("ℹ️  GitHub integration not configured (optional)")
    
    print("🚀 DevOps Prompt Platform started successfully!")
    print("📊 Phase 2 features enabled: Enhanced Templates, Analytics, GitHub Integration")
    
    # Get debug mode from environment, default to False for production
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', debug=debug_mode, port=5000)
