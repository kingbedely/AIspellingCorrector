import os
import sys
import argparse
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY")
)


def correct_text(text):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system",
                 "content": "You are a helpful assistant that corrects spelling and grammar in text."},
                {"role": "user", "content": f"Please correct the spelling and grammar in the following text: {text}"}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AI Spelling Corrector and Grammar Checker")
    parser.add_argument("text", nargs="*", help="Text to correct (if not using --input)")
    parser.add_argument("--input", "-i", help="Input file to read text from")
    parser.add_argument("--output", "-o", help="Output file to write corrected text to")

    args = parser.parse_args()

    if args.input:
        # Read from file
        try:
            with open(args.input, "r") as f:
                text = f.read().strip()
        except FileNotFoundError:
            print(f"Error: Input file '{args.input}' not found.")
            sys.exit(1)
    elif args.text:
        # Text from command line
        text = " ".join(args.text)
    else:
        # Interactive mode
        print("AI Spelling Corrector and Grammar Checker")
        print("Enter text to correct (type 'quit' or 'q' to exit):")
        while True:
            text = input("> ")
            if text.lower() == 'quit' or 'q':
                break
            corrected = correct_text(text)
            print(f"Corrected: {corrected}")
            print()
        sys.exit(0)

    # Correct the text
    corrected = correct_text(text)

    if args.output:
        # Write to file
        try:
            with open(args.output, "w") as f:
                f.write(corrected)
            print(f"Corrected text written to '{args.output}'")
        except Exception as e:
            print(f"Error writing to output file: {e}")
    else:
        # Print to console
        print(corrected)