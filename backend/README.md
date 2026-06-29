# AI Spelling Corrector and Grammar Checker

This is a simple Python application that uses Groq's Llama model (free tier) to correct spelling and grammar in text.

## Requirements

- Python 3.6+
- Groq API key

## Installation

1. Clone or download this repository.
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```
3. Get a Groq API key from [Groq Console](https://console.groq.com/).
4. Create a `.env` file in the project directory and add your API key:
   ```
   GROQ_API_KEY=your_actual_api_key_here
   ```

## Usage

### Interactive Mode
Run the script without arguments for an interactive session:
```
python main.py
```
Enter the text you want to correct. Type 'quit' to exit.

### Command Line Mode
Run with text as arguments for direct output:
```
python main.py "I have a apple."
```

### File Input/Output Mode
Read from a file and optionally write to another file:
```
python main.py --input input.txt --output output.txt
```
- `--input` or `-i`: Specify the input file containing text to correct.
- `--output` or `-o`: Specify the output file to save the corrected text. If omitted, prints to console.

Examples:
```
# Correct text from command line
python main.py "I have a apple."

# Correct text from file and print to console
python main.py --input mytext.txt

# Correct text from file and save to another file
python main.py -i input.txt -o corrected.txt
```

## Notes

- The free tier from Groq has rate limits, but it's sufficient for testing.
- The model used is llama-3.1-8b-instant. You can change it in the code if needed (check Groq docs for available models).