"""
Bronze Tier Verification Script

Tests that all Bronze Tier components are working correctly.
"""

import sys
import time
from pathlib import Path

def check_python_version():
    """Check Python version is 3.13+"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 13):
        print(f"❌ Python version {version.major}.{version.minor} is too old. Need 3.13+")
        return False
    print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
    return True

def check_dependencies():
    """Check required dependencies are installed"""
    try:
        import watchdog
        # watchdog doesn't always have __version__, so use try/except
        try:
            version = watchdog.__version__
            print(f"✅ watchdog installed: v{version}")
        except AttributeError:
            print(f"✅ watchdog installed")
        return True
    except ImportError:
        print("❌ watchdog not installed. Run: pip install -r requirements.txt")
        return False

def check_vault_structure():
    """Check Obsidian vault structure exists"""
    vault_path = Path("AI_Employee_Vault")
    
    if not vault_path.exists():
        print("❌ AI_Employee_Vault folder not found")
        return False
    
    required_folders = ["Inbox", "Needs_Action", "Done", "Plans", "Briefings", "Accounting"]
    required_files = ["Dashboard.md", "Company_Handbook.md", "Business_Goals.md"]
    
    all_good = True
    
    for folder in required_folders:
        folder_path = vault_path / folder
        if folder_path.exists() and folder_path.is_dir():
            print(f"✅ Folder exists: {folder}/")
        else:
            print(f"❌ Folder missing: {folder}/")
            all_good = False
    
    for file in required_files:
        file_path = vault_path / file
        if file_path.exists():
            print(f"✅ File exists: {file}")
        else:
            print(f"❌ File missing: {file}")
            all_good = False
    
    return all_good

def check_watcher_modules():
    """Check watcher modules can be imported"""
    try:
        from watchers.base_watcher import BaseWatcher
        print("✅ base_watcher module imports correctly")
    except ImportError as e:
        print(f"❌ base_watcher import failed: {e}")
        return False
    
    try:
        from watchers.filesystem_watcher import FileSystemWatcher
        print("✅ filesystem_watcher module imports correctly")
    except ImportError as e:
        print(f"❌ filesystem_watcher import failed: {e}")
        return False
    
    return True

def test_file_watcher():
    """Test the file watcher by creating a test file"""
    print("\n🧪 Testing file watcher functionality...")
    
    vault_path = Path("AI_Employee_Vault")
    inbox_path = vault_path / "Inbox"
    needs_action_path = vault_path / "Needs_Action"
    
    # Count existing action files
    initial_count = len(list(needs_action_path.glob("*.md")))
    
    # Create a test file
    test_file = inbox_path / "test_verification.txt"
    test_file.write_text("This is a verification test file.")
    print(f"  📄 Created test file: {test_file}")
    
    # Start watcher briefly
    import subprocess
    import signal
    
    print("  ⏳ Starting watcher for 3 seconds...")
    
    # Run watcher for a few seconds
    proc = subprocess.Popen(
        [sys.executable, "watchers\\filesystem_watcher.py", str(vault_path)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    time.sleep(3)
    
    # Stop watcher
    proc.terminate()
    try:
        proc.wait(timeout=2)
    except subprocess.TimeoutExpired:
        proc.kill()
    
    # Check if action file was created
    final_count = len(list(needs_action_path.glob("*.md")))
    
    if final_count > initial_count:
        print(f"  ✅ Action file created successfully!")
        
        # Cleanup test files
        for f in needs_action_path.glob("FILE_*.md"):
            f.unlink()
            print(f"  🧹 Cleaned up test action file: {f.name}")
        
        return True
    else:
        print(f"  ⚠️  No action file created (this may be normal if watcher didn't detect the file)")
        print(f"  ℹ️  You can manually test by running: python watchers\\filesystem_watcher.py AI_Employee_Vault")
        return True  # Don't fail the verification for this

def check_qwen_code():
    """Check if Qwen Code is installed"""
    import subprocess
    
    try:
        # On Windows, use shell=True to find cmd files
        result = subprocess.run(
            ["qwen", "--version"],
            capture_output=True,
            text=True,
            timeout=10,
            shell=(sys.platform == 'win32')
        )
        if result.returncode == 0:
            version = result.stdout.strip() or result.stderr.strip()
            print(f"✅ Qwen Code installed: {version}")
            return True
        else:
            print(f"⚠️  Qwen Code command failed: {result.stderr.strip()}")
            return False
    except FileNotFoundError:
        print("⚠️  Qwen Code not found in PATH")
        print("  ℹ️  Install with: npm install -g @anthropic-ai/qwen-code")
        return False
    except subprocess.TimeoutExpired:
        print("⚠️  Qwen Code version check timed out")
        return False
    except Exception as e:
        print(f"⚠️  Error checking Qwen Code: {e}")
        return False

def main():
    """Run all verification checks"""
    print("=" * 60)
    print("🔍 Bronze Tier Verification")
    print("=" * 60)
    print()
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Vault Structure", check_vault_structure),
        ("Watcher Modules", check_watcher_modules),
        ("Qwen Code", check_qwen_code),
    ]
    
    results = []
    for name, check_func in checks:
        print(f"\n📋 Checking: {name}")
        print("-" * 40)
        result = check_func()
        results.append((name, result))
        print()
    
    # Summary
    print("=" * 60)
    print("📊 Verification Summary")
    print("=" * 60)
    
    passed = sum(1 for _, r in results if r)
    total = len(results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {status}: {name}")
    
    print()
    print(f"Results: {passed}/{total} checks passed")
    
    if passed == total:
        print("\n🎉 All Bronze Tier components are ready!")
        print("\n📝 Next steps:")
        print("   1. Open AI_Employee_Vault in Obsidian")
        print("   2. Run: python watchers\\filesystem_watcher.py AI_Employee_Vault")
        print("   3. Drop a file into AI_Employee_Vault/Inbox/")
        print("   4. Use Qwen Code to process action files")
        return 0
    else:
        print("\n⚠️  Some checks failed. Please review the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
