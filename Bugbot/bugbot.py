import argparse
import sys
from llm_engine import generate_response

def main():
    parser = argparse.ArgumentParser(description="BUGBOT – AI Debugging Assistant (Offline LLM)")
    parser.add_argument("input", nargs="?", help="(Optional) Error log file to analyze")
    parser.add_argument("-o", "--output", help="Optional output file to save the analysis")

    args = parser.parse_args()

    # Read input
    if args.input:
        print(f"📄 Reading input from file: {args.input}")
        with open(args.input, "r") as f:
            error_text = f.read()
    else:
        print("\n📝 Paste your error message or stack trace.")
        print("   Press Ctrl+Z then Enter (Windows) or Ctrl+D (Linux/macOS) to finish:\n")
        error_text = sys.stdin.read()

    if not error_text.strip():
        print("⚠️  No input received. Exiting.")
        sys.exit(0)

    print("✅ Input received:")
    print("----------------------------")
    print(error_text)
    print("----------------------------")

    # Call the LLM engine
    print("\n🤖 Generating response...\n")
    response = generate_response(error_text)

    # Output result
    print("🔍 BUGBOT Analysis:\n")
    print(response)

if __name__ == "__main__":
    main()
