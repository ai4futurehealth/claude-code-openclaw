#!/usr/bin/env python3
"""
Browser Test Runner for Claude Code
Automated browser testing framework using Claude Code's Chrome integration.

Usage:
    python browser_test_runner.py --url http://localhost:3000 --tests tests.json
    python browser_test_runner.py --url http://localhost:3000 --quick-check
"""

import argparse
import json
import subprocess
import sys
from datetime import datetime


def run_claude_command(prompt: str, timeout: int = 60) -> dict:
    """Execute a Claude Code command and return the result."""
    try:
        result = subprocess.run(
            ["claude", "--chrome", "-p", prompt],
            capture_output=True,
            text=True,
            timeout=timeout
        )
        return {
            "success": result.returncode == 0,
            "output": result.stdout,
            "error": result.stderr
        }
    except subprocess.TimeoutExpired:
        return {"success": False, "output": "", "error": "Command timed out"}
    except FileNotFoundError:
        return {"success": False, "output": "", "error": "Claude Code not installed"}


def quick_health_check(url: str) -> dict:
    """Perform a quick health check on a URL."""
    print(f"🔍 Quick health check for {url}")
    
    tests = [
        {
            "name": "Page loads",
            "prompt": f"Open {url} and tell me if it loads successfully"
        },
        {
            "name": "No console errors",
            "prompt": f"Check if there are any JavaScript errors in the console on {url}"
        },
        {
            "name": "Basic interaction",
            "prompt": f"On {url}, check if the page is interactive (can click on elements)"
        }
    ]
    
    results = []
    for test in tests:
        print(f"  Running: {test['name']}...")
        result = run_claude_command(test["prompt"])
        results.append({
            "name": test["name"],
            "passed": result["success"],
            "output": result["output"][:200] if result["output"] else result["error"]
        })
    
    return {"tests": results, "passed": all(r["passed"] for r in results)}


def run_test_suite(url: str, tests_file: str) -> dict:
    """Run a full test suite from a JSON file."""
    print(f"🧪 Running test suite for {url}")
    
    try:
        with open(tests_file, 'r') as f:
            test_config = json.load(f)
    except FileNotFoundError:
        print(f"❌ Test file not found: {tests_file}")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"❌ Invalid JSON in test file: {tests_file}")
        sys.exit(1)
    
    results = []
    for test in test_config.get("tests", []):
        print(f"  Running: {test['name']}...")
        
        # Replace {url} placeholder in prompt
        prompt = test["prompt"].replace("{url}", url)
        
        result = run_claude_command(prompt, test.get("timeout", 60))
        
        passed = result["success"]
        if test.get("expect"):
            passed = passed and test["expect"].lower() in result["output"].lower()
        
        results.append({
            "name": test["name"],
            "passed": passed,
            "output": result["output"][:500] if result["output"] else result["error"]
        })
        
        if not passed and test.get("critical", False):
            print(f"  ❌ Critical test failed: {test['name']}")
            break
    
    return {
        "tests": results,
        "passed": all(r["passed"] for r in results),
        "total": len(results),
        "passed_count": sum(1 for r in results if r["passed"])
    }


def print_results(results: dict):
    """Print test results in a readable format."""
    print("\n" + "=" * 50)
    print("📊 Test Results")
    print("=" * 50)
    
    for test in results["tests"]:
        status = "✅" if test["passed"] else "❌"
        print(f"{status} {test['name']}")
        if not test["passed"]:
            print(f"   Output: {test['output'][:100]}...")
    
    print("=" * 50)
    if "total" in results:
        print(f"Passed: {results['passed_count']}/{results['total']}")
    print(f"Overall: {'✅ PASSED' if results['passed'] else '❌ FAILED'}")


def main():
    parser = argparse.ArgumentParser(
        description="Browser test runner using Claude Code"
    )
    parser.add_argument(
        "--url", 
        required=True, 
        help="Base URL to test"
    )
    parser.add_argument(
        "--tests", 
        help="JSON file containing test definitions"
    )
    parser.add_argument(
        "--quick-check", 
        action="store_true",
        help="Run quick health check only"
    )
    parser.add_argument(
        "--output", 
        help="Output file for results (JSON)"
    )
    
    args = parser.parse_args()
    
    print(f"🚀 Claude Code Browser Test Runner")
    print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"🌐 Target: {args.url}")
    print()
    
    if args.quick_check:
        results = quick_health_check(args.url)
    elif args.tests:
        results = run_test_suite(args.url, args.tests)
    else:
        print("❌ Please specify --tests or --quick-check")
        sys.exit(1)
    
    print_results(results)
    
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\n📁 Results saved to: {args.output}")
    
    sys.exit(0 if results["passed"] else 1)


if __name__ == "__main__":
    main()
