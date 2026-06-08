# RuleBot — Rule-Based AI Chatbot

A simple Python chatbot that matches user input against a dictionary of predefined rules and returns the corresponding response.

## Description

RuleBot uses dictionary-driven logic to handle conversations. When you type a message, it normalizes your input (lowercase + trim whitespace) and looks it up in a rules table. If no match is found, it replies with a fallback message prompting you to type `help`.

**Supported inputs:**

| Input | Example |
|-------|---------|
| Greetings | `hello`, `hi`, `hey` |
| Identity | `what is your name`, `who are you` |
| Status | `how are you` |
| Capabilities | `what can you do`, `help` |
| Farewell | `bye`, `goodbye` |
| Exit | `exit`, `quit` |

No external libraries required — pure Python 3.

> Project 1 of the DecodeLabs AI Industrial Training Kit (Batch 2026)

## How to Run

**Prerequisites:** Python 3 installed (no `pip install` needed)

```bash
python chatbot.py
```

The chatbot will start immediately. Type any supported phrase and press Enter. To stop, type `exit` or `quit`.
