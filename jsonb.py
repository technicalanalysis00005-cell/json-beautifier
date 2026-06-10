#!/usr/bin/env python3
"""
JSON Beautifier CLI - Format, validate, and beautify JSON data
"""

import sys
import json
import argparse
from pathlib import Path


class Colors:
    """ANSI color codes for terminal output"""
    RESET = '\033[0m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'


def colorize_json(json_str, use_color=True):
    """Add color to JSON output for better readability"""
    if not use_color or not sys.stdout.isatty():
        return json_str
    
    # Simple colorization
    json_str = json_str.replace('"', f'{Colors.YELLOW}"{Colors.RESET}')
    json_str = json_str.replace(':', f'{Colors.CYAN}:{Colors.RESET}')
    json_str = json_str.replace('true', f'{Colors.GREEN}true{Colors.RESET}')
    json_str = json_str.replace('false', f'{Colors.RED}false{Colors.RESET}')
    json_str = json_str.replace('null', f'{Colors.MAGENTA}null{Colors.RESET}')
    
    return json_str


def beautify_json(data, indent=4, minify=False, color=True):
    """Format JSON data with options"""
    try:
        if minify:
            result = json.dumps(data, separators=(',', ':'), ensure_ascii=False)
        else:
            result = json.dumps(data, indent=indent, ensure_ascii=False, sort_keys=False)
        
        if color and not minify:
            result = colorize_json(result, use_color=True)
        
        return result
    except Exception as e:
        raise ValueError(f"Failed to format JSON: {e}")


def validate_and_parse(json_str):
    """Validate and parse JSON string"""
    try:
        data = json.loads(json_str)
        return data, None
    except json.JSONDecodeError as e:
        error_msg = f"{Colors.RED}✗ JSON Syntax Error{Colors.RESET}\n"
        error_msg += f"  Line {e.lineno}, Column {e.colno}\n"
        error_msg += f"  {e.msg}\n"
        
        # Show context
        lines = json_str.split('\n')
        if 0 <= e.lineno - 1 < len(lines):
            error_line = lines[e.lineno - 1]
            error_msg += f"\n  {error_line}\n"
            error_msg += f"  {' ' * (e.colno - 1)}^\n"
        
        return None, error_msg


def main():
    parser = argparse.ArgumentParser(
        description='JSON Beautifier - Format, validate, and beautify JSON data',
        epilog='Example: echo \'{"name":"John"}\' | %(prog)s'
    )
    
    parser.add_argument(
        'input',
        nargs='?',
        type=str,
        help='Input JSON file (or stdin if omitted)'
    )
    
    parser.add_argument(
        '-o', '--output',
        type=str,
        help='Output file (default: stdout)'
    )
    
    parser.add_argument(
        '-i', '--indent',
        type=int,
        default=4,
        help='Indentation spaces (default: 4)'
    )
    
    parser.add_argument(
        '-m', '--minify',
        action='store_true',
        help='Minify JSON (remove whitespace)'
    )
    
    parser.add_argument(
        '--no-color',
        action='store_true',
        help='Disable colored output'
    )
    
    parser.add_argument(
        '-v', '--validate',
        action='store_true',
        help='Only validate JSON without formatting'
    )
    
    args = parser.parse_args()
    
    # Read input
    try:
        if args.input:
            input_path = Path(args.input)
            if not input_path.exists():
                print(f"{Colors.RED}✗ Error: File '{args.input}' not found{Colors.RESET}", file=sys.stderr)
                sys.exit(1)
            json_str = input_path.read_text(encoding='utf-8')
        else:
            if sys.stdin.isatty():
                print(f"{Colors.YELLOW}Reading from stdin... (Ctrl+D to finish){Colors.RESET}", file=sys.stderr)
            json_str = sys.stdin.read()
        
        if not json_str.strip():
            print(f"{Colors.RED}✗ Error: Empty input{Colors.RESET}", file=sys.stderr)
            sys.exit(1)
    
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Aborted{Colors.RESET}", file=sys.stderr)
        sys.exit(130)
    except Exception as e:
        print(f"{Colors.RED}✗ Error reading input: {e}{Colors.RESET}", file=sys.stderr)
        sys.exit(1)
    
    # Parse and validate
    data, error = validate_and_parse(json_str)
    
    if error:
        print(error, file=sys.stderr)
        sys.exit(1)
    
    # Validate-only mode
    if args.validate:
        print(f"{Colors.GREEN}✓ Valid JSON{Colors.RESET}")
        sys.exit(0)
    
    # Format JSON
    try:
        formatted = beautify_json(
            data,
            indent=args.indent,
            minify=args.minify,
            color=not args.no_color
        )
        
        # Output
        if args.output:
            output_path = Path(args.output)
            output_path.write_text(formatted + '\n', encoding='utf-8')
            print(f"{Colors.GREEN}✓ Saved to {args.output}{Colors.RESET}", file=sys.stderr)
        else:
            print(formatted)
    
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.RESET}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
