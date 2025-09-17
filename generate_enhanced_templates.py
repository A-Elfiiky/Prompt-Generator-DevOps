#!/usr/bin/env python3
"""
Generate Enhanced Excel Templates - Phase 2
This script creates enhanced Excel templates with expanded use cases
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from enhanced_excel_manager import EnhancedExcelManager

def main():
    print("🚀 Generating Enhanced Excel Templates for Phase 2...")
    
    try:
        # Initialize enhanced Excel manager
        mgr = EnhancedExcelManager()
        
        # Create all enhanced templates
        print("📊 Creating enhanced templates...")
        result = mgr.create_all_enhanced_templates()
        
        print(f"✅ Enhanced templates created successfully!")
        print(f"📁 Templates saved to: enhanced_templates/")
        
        # List created files
        enhanced_dir = 'enhanced_templates'
        if os.path.exists(enhanced_dir):
            files = os.listdir(enhanced_dir)
            print(f"\n📋 Created files:")
            for file in files:
                print(f"   - {file}")
        
        print(f"\n🎉 Phase 2 enhanced templates generation complete!")
        
    except Exception as e:
        print(f"❌ Error creating enhanced templates: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
