# Jarvis - LiveKit + Gemini Realtime AI Assistant

A powerful, voice-activated AI assistant built using the [LiveKit Agents framework](https://github.com/livekit/agents) and Google's Gemini Realtime API (`gemini-2.0-flash-live-001`). Jarvis is designed to be a strategic partner, acting as an inspiring, intelligent, and conversational English partner and mentor.

## Features
- **Real-time Voice Conversation**: Low-latency bidirectional audio streaming using LiveKit and Gemini's Live API.
- **Dynamic Personality**: Configured with a confident, professional, and slightly futuristic personality via custom system instructions.
- **Background Noise Cancellation**: Integrates `livekit-plugins-noise-cancellation` for clean audio input.
- **Environment Driven**: Securely uses `.env` variables for all API keys and secrets.

## Tech Stack
- Python 3.10+
- LiveKit Agents (`livekit-agents`)
- LiveKit Google Plugin (`livekit-plugins-google`)
- Gemini 2.0 Flash Live API (`v1alpha` endpoint)

## Folder Structure
```text
.
├── agent.py               # Main application entry point and agent configuration
├── guid.py                # System instructions and personality prompts
├── requirements.txt       # Python dependencies
├── .env.example           # Example environment variables file
└── .gitignore             # Standard Python gitignore
```

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/jarvis-assistant.git
   cd jarvis-assistant
   ```

2. **Create a virtual environment (recommended):**
   - **Windows:**
     ```powershell
     python -m venv venv
     .\venv\Scripts\activate
     ```
   - **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Environment Variables

This project requires API keys from Google and LiveKit.

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
2. Fill in the `.env` file with your credentials:
   - `GOOGLE_API_KEY`: Get from [Google AI Studio](https://aistudio.google.com/apikey).
   - `LIVEKIT_URL`, `LIVEKIT_API_KEY`, `LIVEKIT_API_SECRET`: Get from your [LiveKit Cloud Project](https://cloud.livekit.io/).

*Note: Never commit your `.env` file to version control.*

## Running Locally

1. Start the LiveKit agent in console/dev mode:
   ```bash
   python agent.py console
   ```
2. The console mode will allow you to interact with the agent using your microphone or text. Press `[Ctrl+B]` to toggle between Text/Audio mode, and `[Q]` to quit.

## Troubleshooting

- **ConnectionClosedError (1008)**: If you receive a policy violation error related to `bidiGenerateContent`, ensure that your Google API key has the Gemini API enabled and that you are using a supported model (e.g., `gemini-2.0-flash-live-001`) with the `v1alpha` API version.
- **Audio Issues**: Ensure your microphone permissions are granted in the terminal.

## License

Distributed under the MIT License. See `LICENSE` for more information.
