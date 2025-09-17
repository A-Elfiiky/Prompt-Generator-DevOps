# DevOps Prompt Generator Platform

A comprehensive prompt-driven platform for generating use-case-specific prompts for AWS and DevOps tools.

## Features

- **Excel-based Prompt Templates**: Pre-built templates for Terraform, Ansible, and Jenkins
- **Dynamic Prompt Generation**: AI-powered prompt creation using OpenAI API
- **Web Interface**: User-friendly UI for browsing, searching, and downloading prompts
- **Custom Use Case Requests**: Submit and generate custom prompts
- **Version Control**: Track prompt updates and history
- **User Feedback**: Rate and improve prompt quality

## Quick Start

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your OpenAI API key
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Open http://localhost:5000 in your browser

## Project Structure

```
├── app.py                 # Main Flask application
├── prompt_generator.py    # Core prompt generation logic
├── excel_manager.py       # Excel template management
├── templates/            # HTML templates
├── static/              # CSS, JS, and assets
├── excel_templates/     # Pre-built Excel templates
├── generated_prompts/   # User-generated prompts
└── data/               # Database and user data
```

## Excel Templates

The platform includes comprehensive templates for:
- **Terraform**: Infrastructure provisioning, modules, state management
- **Ansible**: Configuration management, playbooks, roles
- **Jenkins**: CI/CD pipelines, build automation, deployment

## API Endpoints

- `GET /api/prompts` - List all prompts
- `POST /api/prompts/generate` - Generate new prompt
- `GET /api/prompts/search` - Search prompts
- `POST /api/prompts/feedback` - Submit feedback
- `GET /api/excel/download/<tool>` - Download Excel template

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request
