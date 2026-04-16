# AI Support Ticket Classifier

## Overview
This is a simple Python application that uses AI to:
- Classify support tickets
- Assign a priority level
- Generate a draft response

## How it works
The user enters a support ticket description, and the AI returns:
- Category
- Priority (low, medium, high)
- Draft reply

## Example

**Input:**
Forklift won’t start after battery change

**Output:**
Category: Equipment Issue  
Priority: High  
Draft Reply: It sounds like there may be an issue with the battery connection...

## How to run

1. Navigate to the project folder:
```bash
cd ai_ticket_classifier
```

2. Activate virtual environment:
```bash
source ../venv/bin/activate
```

3. Set your API key:
```bash
export OPENAI_API_KEY="your_api_key"
```
	 
4. Run the application:
```bash
python3 app.py
```

Requirements

See requirements.txt

Notes

This is a learning project demonstrating basic AI integration using Python and OpenAI.