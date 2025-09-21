# 🤖 Gemini CLI

A modern, feature-rich command-line interface for interacting with Google Gemini AI. Chat with AI, get responses read aloud, and enjoy a beautiful terminal experience.

## ✨ Features

- **Interactive Chat**: Natural conversation with Google Gemini AI
- **Text-to-Speech**: Responses are read aloud (optional)
- **Streaming Responses**: Real-time response streaming for better UX
- **Rich Terminal UI**: Beautiful interface with colors and formatting
- **Command System**: Built-in commands for controlling the experience
- **Configuration**: Flexible configuration via environment variables
- **Cross-platform**: Works on Windows, macOS, and Linux

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd gemini-cli
pip install -r requirements.txt
```

### 2. Get Your API Key

1. Visit [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account
3. Click "Get API Key" → "Create API Key"
4. Copy your API key (free tier available!)

### 3. Set Up Environment

```bash
# Copy the example environment file
cp env.example .env

# Edit .env and add your API key
# GEMINI_API_KEY=your-actual-api-key-here
```

Or set it directly:

```bash
export GEMINI_API_KEY="your-actual-api-key-here"
```

### 4. Run the CLI

```bash
python src/main.py
```

## 📖 Usage

### Basic Chat

Just type your message and press Enter:

```
You: Hello! Can you help me write a Python function?
Gemini: Of course! I'd be happy to help you write a Python function...
```

### Available Commands

- `/help` - Show help information
- `/clear` - Clear conversation history
- `/quiet` - Toggle text-to-speech on/off
- `/stream` - Toggle streaming responses
- `/quit` or `/exit` - Exit the program

### Command Line Options

```bash
python src/main.py --help

Options:
  --api-key TEXT    Google Gemini API key
  --no-tts          Disable text-to-speech
  --no-stream       Disable streaming responses
  --help            Show this message and exit
```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```bash
# Required
GEMINI_API_KEY=your-google-gemini-api-key-here

# Optional TTS Settings
ENABLE_TTS=true
VOICE_RATE=200
VOICE_VOLUME=0.8

# Optional Response Settings
STREAM_RESPONSES=true
```

### Configuration Options

- `GEMINI_API_KEY`: Your Google Gemini API key (required)
- `ENABLE_TTS`: Enable/disable text-to-speech (default: true)
- `VOICE_RATE`: Speech rate in words per minute (default: 200)
- `VOICE_VOLUME`: Volume level 0.0-1.0 (default: 0.8)
- `STREAM_RESPONSES`: Enable streaming responses (default: true)

### Free Tier Limits

The free tier includes:
- **5 requests per minute**
- **25 requests per day**
- Uses `gemini-1.5-flash` model (fast and capable)

## 🛠️ Development

### Project Structure

```
gemini-cli/
├── src/
│   ├── main.py          # Main CLI application
│   ├── gemini_client.py # Gemini API client
│   ├── config.py        # Configuration management
│   └── tts.py          # Text-to-speech functionality
├── requirements.txt     # Python dependencies
├── setup.py            # Package setup
├── env.example         # Environment template
└── README.md           # This file
```

### Install in Development Mode

```bash
pip install -e .
```

This will install the package in editable mode and create a `gemini-cli` command.

### Dependencies

- `google-generativeai`: Google Gemini AI SDK
- `pyttsx3`: Text-to-speech engine
- `rich`: Beautiful terminal output
- `python-dotenv`: Environment variable management
- `click`: Command-line interface framework

## 🎯 Use Cases

- **Code Help**: Get assistance with programming questions
- **Learning**: Ask questions and learn new concepts
- **Writing**: Help with writing, editing, and brainstorming
- **Research**: Quick research and information gathering
- **Accessibility**: Audio responses for better accessibility
- **Terminal Productivity**: AI assistance directly in your terminal

## 🔧 Troubleshooting

### Common Issues

1. **API Key Error**
   ```
   Error: GEMINI_API_KEY environment variable not set!
   ```
   - Make sure you've set your API key in `.env` or environment variables

2. **TTS Not Working**
   - On Linux: Install `espeak` or `festival`
   - On macOS: Should work out of the box
   - On Windows: Should work out of the box

3. **Import Errors**
   ```
   ModuleNotFoundError: No module named 'google.generativeai'
   ```
   - Run `pip install -r requirements.txt`

### Getting Help

If you encounter issues:

1. Check that your API key is valid
2. Ensure all dependencies are installed
3. Check the logs for detailed error messages
4. Try running with `--no-tts` and `--no-stream` to isolate issues

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 🙏 Acknowledgments

- Google for the amazing Gemini AI
- The Python community for excellent libraries
- Rich library for beautiful terminal output
