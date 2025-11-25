#!/usr/bin/env python3
"""
Render Deployment Validation Script
Run this before deploying to catch common issues
"""

import os
import sys
from pathlib import Path

def print_header(text):
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70)

def check_mark(passed):
    return "✅" if passed else "❌"

def validate_files():
    """Check if all required files exist"""
    print_header("1. Checking Required Files")
    
    required_files = [
        "api_server.py",
        "index.html",
        "requirements.txt",
        "render.yaml"
    ]
    
    required_dirs = [
        "core",
        "wrapper"
    ]
    
    all_passed = True
    
    for file in required_files:
        exists = Path(file).exists()
        print(f"{check_mark(exists)} {file}")
        if not exists:
            all_passed = False
    
    for dir in required_dirs:
        exists = Path(dir).is_dir()
        print(f"{check_mark(exists)} {dir}/")
        if not exists:
            all_passed = False
    
    return all_passed

def validate_api_server():
    """Check api_server.py configuration"""
    print_header("2. Validating api_server.py")
    
    try:
        with open("api_server.py", "r") as f:
            content = f.read()
        
        checks = {
            "Uses os.environ.get('PORT')": 'os.environ.get("PORT"' in content or "os.environ.get('PORT'" in content,
            "Binds to 0.0.0.0": 'host="0.0.0.0"' in content,
            "Has CORS middleware": "CORSMiddleware" in content,
            "Serves index.html at root": '@app.get("/")' in content and "index.html" in content,
            "Has /ask endpoint": '@app.post("/ask")' in content,
        }
        
        all_passed = True
        for check, passed in checks.items():
            print(f"{check_mark(passed)} {check}")
            if not passed:
                all_passed = False
        
        # Warning for hardcoded ports
        if "port=6969" in content or "port=3000" in content:
            print("⚠️  WARNING: Found potential hardcoded port!")
            print("   Make sure you're using: port = int(os.environ.get('PORT', 10000))")
        
        return all_passed
    
    except FileNotFoundError:
        print("❌ api_server.py not found!")
        return False
    except Exception as e:
        print(f"❌ Error reading api_server.py: {e}")
        return False

def validate_index_html():
    """Check index.html configuration"""
    print_header("3. Validating index.html")
    
    try:
        with open("index.html", "r") as f:
            content = f.read()
        
        checks = {
            "Uses window.location.origin": "window.location.origin" in content,
            "No hardcoded localhost": "localhost:6969" not in content and "localhost:3000" not in content,
        }
        
        all_passed = True
        for check, passed in checks.items():
            print(f"{check_mark(passed)} {check}")
            if not passed:
                all_passed = False
        
        # Check for hardcoded URLs
        if "localhost" in content:
            print("⚠️  WARNING: Found 'localhost' in index.html")
            print("   This might cause issues if not using window.location.origin")
        
        return all_passed
    
    except FileNotFoundError:
        print("❌ index.html not found!")
        return False
    except Exception as e:
        print(f"❌ Error reading index.html: {e}")
        return False

def validate_requirements():
    """Check requirements.txt"""
    print_header("4. Validating requirements.txt")
    
    try:
        with open("requirements.txt", "r") as f:
            content = f.read().lower()
        
        required_packages = [
            "fastapi",
            "uvicorn",
            "curl_cffi",
            "pydantic",
            "esprima",
            "pillow",
            "coincurve",
            "beautifulsoup4",
            "colorama"
        ]
        
        all_passed = True
        for package in required_packages:
            exists = package in content
            print(f"{check_mark(exists)} {package}")
            if not exists:
                all_passed = False
        
        return all_passed
    
    except FileNotFoundError:
        print("❌ requirements.txt not found!")
        return False
    except Exception as e:
        print(f"❌ Error reading requirements.txt: {e}")
        return False

def validate_render_yaml():
    """Check render.yaml configuration"""
    print_header("5. Validating render.yaml")
    
    try:
        with open("render.yaml", "r") as f:
            content = f.read()
        
        checks = {
            "Has web service type": "type: web" in content,
            "Has runtime": "runtime: python" in content,
            "Has buildCommand": "buildCommand:" in content and "requirements.txt" in content,
            "Has startCommand": "startCommand:" in content and "api_server.py" in content,
        }
        
        all_passed = True
        for check, passed in checks.items():
            print(f"{check_mark(passed)} {check}")
            if not passed:
                all_passed = False
        
        return all_passed
    
    except FileNotFoundError:
        print("⚠️  render.yaml not found (optional - can configure manually)")
        return True
    except Exception as e:
        print(f"⚠️  Error reading render.yaml: {e}")
        return True

def check_common_issues():
    """Check for common issues"""
    print_header("6. Checking for Common Issues")
    
    issues_found = []
    
    # Check for __pycache__
    if Path("__pycache__").exists():
        print("⚠️  __pycache__ directory found (not critical, but unnecessary)")
        issues_found.append("__pycache__")
    
    # Check for .pyc files
    pyc_files = list(Path(".").rglob("*.pyc"))
    if pyc_files:
        print(f"⚠️  Found {len(pyc_files)} .pyc files (not critical, but unnecessary)")
        issues_found.append(".pyc files")
    
    # Check file permissions
    if not os.access("api_server.py", os.R_OK):
        print("❌ api_server.py is not readable!")
        issues_found.append("unreadable files")
    
    if not issues_found:
        print("✅ No common issues found")
    
    return len(issues_found) == 0

def main():
    print("\n" + "🔍 RENDER DEPLOYMENT VALIDATOR 🔍".center(70))
    print("="*70)
    print("\nThis script checks your deployment package for common issues.")
    print("Run this from the render_deploy directory before deploying.\n")
    
    results = []
    
    results.append(("Required Files", validate_files()))
    results.append(("API Server Config", validate_api_server()))
    results.append(("Frontend Config", validate_index_html()))
    results.append(("Dependencies", validate_requirements()))
    results.append(("Render Config", validate_render_yaml()))
    results.append(("Common Issues", check_common_issues()))
    
    # Summary
    print_header("VALIDATION SUMMARY")
    
    all_passed = all(result[1] for result in results)
    
    for test, passed in results:
        print(f"{check_mark(passed)} {test}")
    
    print("\n" + "="*70)
    
    if all_passed:
        print("✅ All checks passed! Your deployment package looks good.")
        print("   You can proceed with deploying to Render.")
    else:
        print("❌ Some checks failed. Please fix the issues above before deploying.")
        print("   See COMMON_ERRORS_AND_FIXES.md for help.")
    
    print("="*70)
    print("\n💡 TIP: Test locally first:")
    print("   pip install -r requirements.txt")
    print("   PORT=10000 python api_server.py")
    print("   Then visit: http://localhost:10000\n")
    
    sys.exit(0 if all_passed else 1)

if __name__ == "__main__":
    main()
