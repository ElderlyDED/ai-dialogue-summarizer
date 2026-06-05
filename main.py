import argparse
import json
import os
import sys
from summarizer import DialogueSummarizer

def save_output(content: str, output_file: str, format_type: str):
    """
    Saves the generated content to a file in the specified format.
    """
    try:
        if format_type == 'json':
            # Wrap the markdown content into a structured JSON
            data = {"summary": content}
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
        else:
            # Default to Markdown / plain text
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(content)
    except Exception as e:
        print(f"Error writing to output file {output_file}: {e}", file=sys.stderr)
        raise

def main():
    parser = argparse.ArgumentParser(
        description="AI Dialogue Summarizer - Analyze dialogues and extract insights using GitHub Models API."
    )
    parser.add_argument("input", help="Path to the input dialogue text file")
    parser.add_argument("--output", "-o", help="Path to save the output report", default="summary.md")
    parser.add_argument(
        "--format", "-f", 
        choices=["markdown", "json"], 
        default="markdown", 
        help="Export format (default: markdown)"
    )
    parser.add_argument(
        "--prompt", "-p", 
        help="Custom system prompt for the AI to override the default analysis instructions", 
        default=None
    )
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input):
        print(f"Error: Input file '{args.input}' not found.", file=sys.stderr)
        sys.exit(1)
        
    print(f"Processing dialogue from: {args.input}")
    print(f"Export format: {args.format}")
    
    try:
        summarizer = DialogueSummarizer()
        result = summarizer.summarize(file_path=args.input, custom_prompt=args.prompt)
        
        save_output(result, args.output, args.format)
        print(f"\nSuccess! Summary saved to {args.output}")
    except ValueError as ve:
        print(f"Configuration/Validation Error: {ve}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Failed to generate summary: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
