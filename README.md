# JSON Beautifier CLI

A fast and simple command-line tool to format, validate, and beautify JSON data.

## Features

- ✨ Pretty-print JSON with customizable indentation
- 🔍 Validate JSON syntax and show helpful error messages
- 📦 Minify JSON (remove whitespace)
- 🎨 Colorized output for better readability
- 📂 Process files or stdin
- 🚀 Zero dependencies (pure Python)

## Installation

```bash
# Clone the repository
git clone https://github.com/technicalanalysis00005-cell/json-beautifier.git
cd json-beautifier

# Make executable
chmod +x jsonb.py
```

## Usage

### Beautify JSON from file
```bash
./jsonb.py input.json
```

### Beautify JSON from stdin
```bash
echo '{"name":"John","age":30}' | ./jsonb.py
```

### Minify JSON
```bash
./jsonb.py --minify input.json
```

### Custom indentation
```bash
./jsonb.py --indent 2 input.json
```

### Save to file
```bash
./jsonb.py input.json --output output.json
```

## Examples

**Input:**
```json
{"name":"Alice","age":25,"hobbies":["reading","coding"],"address":{"city":"NYC","zip":"10001"}}
```

**Output (beautified):**
```json
{
    "name": "Alice",
    "age": 25,
    "hobbies": [
        "reading",
        "coding"
    ],
    "address": {
        "city": "NYC",
        "zip": "10001"
    }
}
```

## License

MIT License - feel free to use this tool in your projects!

## Contributing

Pull requests are welcome! Feel free to submit issues for bugs or feature requests.
