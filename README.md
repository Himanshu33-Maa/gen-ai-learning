# Local AI Chatbot

A simple Generative AI chatbot built using Python, Ollama, and Llama 3.2.

## Features

- Accepts user questions through the terminal
- Uses Llama 3.2 as the local LLM
- Generates AI responses locally
- No external LLM API required

## Tech Stack

- Python
- Ollama
- Llama 3.2

## Architecture

User
  ↓
Python Application
  ↓
Ollama
  ↓
Llama 3.2
  ↓
AI Response

## How to Run

### 1. Install Ollama

Install Ollama and download the Llama 3.2 model.

```bash
ollama pull llama3.2