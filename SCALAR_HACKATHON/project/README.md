# AI Work Assistant Environment

This project is a simple OpenEnv-style reinforcement learning environment for assistant tasks. It includes three task types:

- `email_triage`
- `data_cleaning`
- `customer_support`

The environment returns a task observation, accepts an action, and uses a simple deterministic grader to calculate reward. The `inference.py` script uses the OpenAI client to choose actions step by step.

## How to Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python inference.py
```

## Set the API Key

The script reads the OpenAI API key from the `OPENAI_API_KEY` environment variable.

PowerShell:

```powershell
$env:OPENAI_API_KEY="your_api_key_here"
python inference.py
```

Command Prompt:

```cmd
set OPENAI_API_KEY=your_api_key_here
python inference.py
```

## Run With Docker

Build the Docker image:

```bash
docker build -t ai-work-env .
```

Run the container:

```bash
docker run --rm -e OPENAI_API_KEY=your_api_key_here ai-work-env
```
