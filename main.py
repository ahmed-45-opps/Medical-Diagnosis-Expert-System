#!/usr/bin/env python3
"""
Medical Diagnosis Expert System - Main Application
Entry point for the system
"""

import sys
import os
from pathlib import Path

# Add project to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from python_gui.medical_gui import MedicalDiagnosisGUI
import tkinter as tk

def main():
    """Main application entry point"""
    
    print("="*80)
    print("Medical Diagnosis Expert System")
    print("=" * 80)
    print("\nInitializing system...")
    print(f"Project Root: {project_root}")
    
    # Check CLIPS KB files
    kb_path = project_root / "clips_kb"
    if not kb_path.exists():
        print(f"Warning: CLIPS knowledge base path not found: {kb_path}")
    else:
        print(f"✓ CLIPS KB path found: {kb_path}")
        
        # List KB files
        clp_files = list(kb_path.glob("*.clp"))
        print(f"✓ Found {len(clp_files)} CLIPS files:")
        for clp_file in clp_files:
            print(f"  - {clp_file.name}")
    
    # Check Python GUI
    gui_path = project_root / "python_gui"
    if not gui_path.exists():
        print(f"Warning: Python GUI path not found: {gui_path}")
    else:
        print(f"✓ Python GUI path found: {gui_path}")
    
    # Check utils
    utils_path = project_root / "utils"
    if not utils_path.exists():
        print(f"Warning: Utils path not found: {utils_path}")
    else:
        print(f"✓ Utils path found: {utils_path}")
        
        # List util modules
        py_files = [f for f in utils_path.glob("*.py") if f.name != "__init__.py"]
        print(f"✓ Found {len(py_files)} utility modules:")
        for py_file in py_files:
            print(f"  - {py_file.name}")
    
    print("\n" + "="*80)
    print("Launching GUI Interface...")
    print("="*80 + "\n")
    
    try:
        # Create and run GUI
        root = tk.Tk()
        app = MedicalDiagnosisGUI(root)
        root.mainloop()
        
    except ImportError as e:
        print(f"\n✗ Import Error: {e}")
        print("\nMake sure all required Python packages are installed:")
        print("  pip install tkinter")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
