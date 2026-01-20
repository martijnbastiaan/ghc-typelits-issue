#!/usr/bin/env python3
"""
Test script to check compatibility of different ghc-typelits-natnormalise versions.
Runs cabal build with different version constraints and reports success/failure.
"""

import subprocess
import sys

# Versions to test
VERSIONS = [
    "0.7.10",
    "0.7.11",
    "0.7.12",
    "0.8.0",
    "0.8.1",
    "0.9.0",
    "0.9.1",
    "0.9.2",
    "0.9.3",
]

def test_version(version):
    """Test a specific version of ghc-typelits-natnormalise."""
    cmd = [
        "cabal", "build", "all",
        f"--constraint=ghc-typelits-natnormalise=={version}"
    ]
    
    print(f"Testing version {version}...", flush=True)
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=300  # 5 minute timeout
        )
        
        # If failed, print "Could not deduce" errors
        if result.returncode != 0:
            error_lines = []
            for line in (result.stdout + result.stderr).splitlines():
                if "Could not deduce" in line:
                    error_lines.append(line)
            
            if error_lines:
                print(f"  Errors for version {version}:")
                for line in error_lines:
                    print(f"    {line.strip()}")
        
            return result.returncode == 0, error_lines
        else:
            return True, []
    except subprocess.TimeoutExpired:
        print(f"  Timeout for version {version}", flush=True)
        return False, ["Timeout"]
    except Exception as e:
        print(f"  Error testing version {version}: {e}", flush=True)
        return False, [str(e)]

def main():
    """Run tests and generate markdown table."""
    print("Testing ghc-typelits-natnormalise versions...")
    print("=" * 60)
    
    results = {}
    errors = {}
    
    for version in VERSIONS:
        success, error_lines = test_version(version)
        results[version] = success
        errors[version] = error_lines
        status = "✓ SUCCESS" if success else "✗ FAILED"
        print(f"  {version}: {status}")
        print()
    
    # Generate markdown table
    print("\n" + "=" * 60)
    print("RESULTS - Markdown Table:")
    print("=" * 60)
    print()
    print("| Version | Status | Error |")
    print("|---------|--------|-------|")
    
    for version in VERSIONS:
        status = "✓ Works" if results[version] else "✗ Fails"
        error_msg = errors[version][0] if errors[version] else ""
        if error_msg and len(error_msg) > 80:
            error_msg = error_msg[:77] + "..."
        print(f"| {version} | {status} | {error_msg} |")
    
    print()
    
    # Summary
    working = sum(1 for v in results.values() if v)
    total = len(results)
    print(f"Summary: {working}/{total} versions work")
    
    return 0 if all(results.values()) else 1

if __name__ == "__main__":
    sys.exit(main())
