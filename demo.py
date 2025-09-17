#!/usr/bin/env python3
"""
Demo script for DevOps Prompt Generator
This script demonstrates the core functionality without requiring OpenAI API
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from prompt_generator import PromptGenerator
from excel_manager import ExcelManager

def demo_basic_functionality():
    """Demonstrate basic functionality of the prompt generator"""
    print("=== DevOps Prompt Generator Demo ===\n")
    
    # Initialize components
    print("1. Initializing Prompt Generator...")
    pg = PromptGenerator()
    
    print("2. Initializing Excel Manager...")
    em = ExcelManager()
    em.initialize_default_templates()
    
    # Show available tools and categories
    print(f"\n3. Available Tools: {', '.join(pg.get_available_tools())}")
    print(f"4. Available Categories: {', '.join(pg.get_categories())}")
    
    # Generate a sample prompt
    print("\n5. Generating a sample prompt...")
    sample_prompt = pg.generate_prompt(
        use_case="EKS cluster with monitoring",
        tool="Terraform",
        category="Compute",
        requirements=["Use modules", "Include monitoring", "Add auto-scaling"],
        context="Need to deploy a production-ready Kubernetes cluster on AWS"
    )
    
    print(f"   Generated Prompt ID: {sample_prompt['id']}")
    print(f"   Use Case: {sample_prompt['use_case']}")
    print(f"   Tool: {sample_prompt['tool']}")
    print(f"   Category: {sample_prompt['category']}")
    print(f"   Tags: {', '.join(sample_prompt['tags'])}")
    print(f"   Prompt Preview: {sample_prompt['prompt'][:100]}...")
    
    # Show statistics
    print(f"\n6. Platform Statistics:")
    all_prompts = pg.get_all_prompts()
    print(f"   Total Prompts: {len(all_prompts)}")
    
    # Show prompts by tool
    for tool in pg.get_available_tools():
        tool_prompts = pg.get_prompts(tool=tool)
        print(f"   {tool}: {len(tool_prompts)} prompts")
    
    # Test search functionality
    print(f"\n7. Testing Search Functionality:")
    search_results = pg.search_prompts("EC2")
    print(f"   Search for 'EC2': {len(search_results)} results")
    
    search_results = pg.search_prompts("database")
    print(f"   Search for 'database': {len(search_results)} results")
    
    # Test Excel functionality
    print(f"\n8. Testing Excel Templates:")
    templates = em.get_available_templates()
    for template in templates:
        print(f"   {template['tool']}: {template['filename']} ({template['size']})")
    
    print(f"\n9. Demo completed successfully!")
    print(f"   You can now run 'python app.py' to start the web interface.")

if __name__ == "__main__":
    try:
        demo_basic_functionality()
    except Exception as e:
        print(f"Demo failed: {e}")
        import traceback
        traceback.print_exc()
