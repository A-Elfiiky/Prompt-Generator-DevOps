#!/usr/bin/env python3
"""
Startup script for DevOps Prompt Generator
"""

import os
import sys
from pathlib import Path

def check_requirements():
    """Check if all requirements are met"""
    try:
        import flask
        import pandas
        import openpyxl
        import flask_cors
        from dotenv import load_dotenv
        print("✓ All required packages are installed")
        return True
    except ImportError as e:
        print(f"✗ Missing required package: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def check_environment():
    """Check environment setup"""
    env_file = Path('.env')
    if env_file.exists():
        print("✓ Environment file (.env) found")
    else:
        print("⚠ Environment file (.env) not found - using defaults")
    
    # Load environment
    from dotenv import load_dotenv
    load_dotenv()
    
    openai_key = os.getenv('OPENAI_API_KEY')
    if openai_key and openai_key.strip():
        print("✓ OpenAI API key configured")
    else:
        print("⚠ OpenAI API key not configured - using basic prompt generation")
    
    return True

def create_directories():
    """Create necessary directories"""
    directories = [
        'data',
        'excel_templates', 
        'generated_prompts',
        'static',
        'templates'
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✓ Directory '{directory}' ready")

def initialize_data():
    """Initialize default data"""
    print("Initializing default templates and prompts...")
    
    try:
        from excel_manager import ExcelManager
        from prompt_generator import PromptGenerator
        
        # Initialize Excel templates
        em = ExcelManager()
        em.initialize_default_templates()
        print("✓ Excel templates initialized")
        
        # Initialize default prompts
        pg = PromptGenerator()
        print("✓ Default prompts initialized")
        
        return True
    except Exception as e:
        print(f"✗ Failed to initialize data: {e}")
        return False

def main():
    """Main startup function"""
    print("🚀 DevOps Prompt Generator - Startup Check")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Check environment
    if not check_environment():
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Initialize data
    if not initialize_data():
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("✅ Startup checks completed successfully!")
    print("\nNext steps:")
    print("1. Configure OpenAI API key in .env file (optional)")
    print("2. Run: python app.py")
    print("3. Open: http://localhost:5000")
    print("\nOr run the demo: python demo.py")

if __name__ == "__main__":
    main()
