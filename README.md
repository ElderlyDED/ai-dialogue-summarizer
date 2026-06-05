# AI Dialogue Summarizer

AI Dialogue Summarizer is a command-line utility built in Python that automatically analyzes text dialogues. It separates speakers, identifies roles, extracts key themes, outlines timelines, and creates action items using the power of the GitHub Models API (OpenAI GPT-4o).

## Architecture

The project consists of several core components:

1. **Parser (`parser.py`)**: Reads the input text files, cleans whitespace, and structures the text by parsing speaker names and their corresponding messages. Handles unstructured text gracefully.
2. **API Client (`api_client.py`)**: Provides a secure and robust interface to the GitHub Models API (`azure-ai-inference`). Includes built-in mechanisms for environment validation and API rate limit handling (HTTP 429).
3. **Summarizer (`summarizer.py`)**: The business logic orchestration layer. It transforms the parsed dialogue into an optimized prompt, manages context windows (truncating large dialogues if necessary), and queries the LLM for structured insights.
4. **CLI (`main.py`)**: The entry point. Handles user arguments via `argparse` and exports the generated summaries to either Markdown or JSON formats.

## Prerequisites

- Python 3.8+
- GitHub Account with access to GitHub Models

## Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd AIdioSum
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables:**
   You must set the `GITHUB_TOKEN` environment variable. You can do this by exporting it in your shell or creating a `.env` file in the root directory:
   
   ```bash
   # .env
   GITHUB_TOKEN=your_github_personal_access_token
   ```
   *Note: Ensure your token has the necessary permissions to access GitHub Models API.*

## Input Format Requirements

The tool expects a plain text file containing dialogue. For the best results, use standard formats like `Speaker Name: Text` or `Speaker Name - Text`. 

**Example `dialogue.txt`:**
```
Alice: Hi everyone, thanks for joining. Today we need to discuss the Q3 marketing budget.
Bob - I looked at the numbers, and we should allocate 20% to social media.
Alice: Agreed. Let's make that happen. Bob, please draft the updated budget plan by Friday.
```

## Usage

Run the tool using the CLI `main.py`:

```bash
python main.py path/to/dialogue.txt
```

### Advanced Arguments

- `--output`, `-o`: Specify the output file path (default: `summary.md`).
- `--format`, `-f`: Choose the export format (`markdown` or `json`).
- `--prompt`, `-p`: Override the default system prompt with your custom instructions for the AI.

**Export to JSON:**
```bash
python main.py dialogue.txt --format json --output report.json
```

**Using a custom prompt:**
```bash
python main.py dialogue.txt --prompt "Summarize this dialogue in exactly one sentence."
```

## Output Example (Markdown)

```markdown
## 1. Key Themes
- Q3 Marketing Budget allocation.
- Social media investment strategy.

## 2. Timeline
- Alice opened the meeting to discuss the budget.
- Bob proposed a 20% allocation for social media.
- Alice agreed and assigned a follow-up task.

## 3. Agreements
- Allocate 20% of the Q3 marketing budget to social media campaigns.

## 4. Action Items
- **Bob**: Draft the updated budget plan by Friday.
```
