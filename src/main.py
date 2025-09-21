#!/usr/bin/env python3
"""
Gemini CLI - A modern command-line interface for Google Gemini AI.
"""
import sys
import logging
import signal
from typing import Optional

import click
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt, Confirm
from rich.live import Live
from rich.spinner import Spinner

from gemini_client import GeminiClient
from config import Config
from tts import TextToSpeech

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

console = Console()

class GeminiCLI:
    """Main CLI application class."""
    
    def __init__(self):
        self.config = Config()
        self.gemini_client: Optional[GeminiClient] = None
        self.tts: Optional[TextToSpeech] = None
        self.running = True
        
        # Setup signal handlers for graceful shutdown
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
    
    def _signal_handler(self, signum, frame):
        """Handle shutdown signals gracefully."""
        console.print("\n[yellow]Shutting down gracefully...[/yellow]")
        self.running = False
        if self.tts:
            self.tts.stop()
        sys.exit(0)
    
    def initialize(self) -> bool:
        """Initialize the CLI components."""
        # Validate configuration
        if not self.config.validate():
            return False
        
        try:
            # Initialize Gemini client
            self.gemini_client = GeminiClient(self.config.api_key)
            
            # Initialize TTS if enabled
            if self.config.enable_tts:
                self.tts = TextToSpeech(
                    rate=self.config.default_voice_rate,
                    volume=self.config.default_voice_volume
                )
            
            return True
            
        except Exception as e:
            console.print(f"[red]Failed to initialize: {e}[/red]")
            return False
    
    def show_welcome(self):
        """Display welcome message."""
        welcome_text = Text("🤖 Gemini CLI", style="bold blue")
        welcome_text.append("\n\nA modern terminal interface for Google Gemini AI")
        welcome_text.append("\n\nType 'help' for commands, 'quit' to exit")
        
        panel = Panel(welcome_text, title="Welcome", border_style="blue")
        console.print(panel)
        console.print()
    
    def show_help(self):
        """Display help information."""
        help_text = Text("Available Commands:", style="bold")
        help_text.append("\n\n")
        help_text.append("• Just type your message to chat with Gemini", style="cyan")
        help_text.append("\n• /clear - Clear conversation history", style="cyan")
        help_text.append("\n• /quiet - Toggle text-to-speech on/off", style="cyan")
        help_text.append("\n• /stream - Toggle streaming responses", style="cyan")
        help_text.append("\n• /help - Show this help message", style="cyan")
        help_text.append("\n• /quit or /exit - Exit the program", style="cyan")
        
        panel = Panel(help_text, title="Help", border_style="green")
        console.print(panel)
    
    def handle_command(self, user_input: str) -> bool:
        """
        Handle special commands.
        
        Args:
            user_input: The user's input
            
        Returns:
            True if command was handled, False if it's a regular message
        """
        command = user_input.lower().strip()
        
        if command in ['/quit', '/exit']:
            console.print("[yellow]Goodbye! 👋[/yellow]")
            self.running = False
            return True
        
        elif command == '/help':
            self.show_help()
            return True
        
        elif command == '/clear':
            self.gemini_client.clear_history()
            console.print("[green]Conversation history cleared! 🧹[/green]")
            return True
        
        elif command == '/quiet':
            if self.config.enable_tts:
                self.config.enable_tts = False
                console.print("[yellow]Text-to-speech disabled 🔇[/yellow]")
            else:
                self.config.enable_tts = True
                if not self.tts:
                    self.tts = TextToSpeech(
                        rate=self.config.default_voice_rate,
                        volume=self.config.default_voice_volume
                    )
                console.print("[green]Text-to-speech enabled 🔊[/green]")
            return True
        
        elif command == '/stream':
            self.config.stream_responses = not self.config.stream_responses
            status = "enabled" if self.config.stream_responses else "disabled"
            console.print(f"[green]Streaming responses {status} 📡[/green]")
            return True
        
        return False
    
    def chat_loop(self):
        """Main chat loop."""
        while self.running:
            try:
                # Get user input
                user_input = Prompt.ask("[bold cyan]You[/bold cyan]")
                
                if not user_input.strip():
                    continue
                
                # Handle special commands
                if user_input.startswith('/') and self.handle_command(user_input):
                    continue
                
                # Send message to Gemini
                with Live(Spinner("dots"), console=console, transient=True) as live:
                    live.update(Spinner("dots", text="Thinking..."))
                    
                    try:
                        if self.config.stream_responses:
                            response = self.gemini_client.send_message(user_input, stream=True)
                        else:
                            response = self.gemini_client.send_message(user_input, stream=False)
                            console.print(f"[bold green]Gemini[/bold green]: {response}")
                        
                        # Speak the response if TTS is enabled
                        if self.config.enable_tts and self.tts:
                            self.tts.speak(response)
                            
                    except Exception as e:
                        console.print(f"[red]Error: {e}[/red]")
                        logger.error(f"Error in chat: {e}")
                
            except KeyboardInterrupt:
                console.print("\n[yellow]Use /quit to exit gracefully[/yellow]")
            except Exception as e:
                console.print(f"[red]Unexpected error: {e}[/red]")
                logger.error(f"Unexpected error in chat loop: {e}")

@click.command()
@click.option('--api-key', help='Google Gemini API key')
@click.option('--no-tts', is_flag=True, help='Disable text-to-speech')
@click.option('--no-stream', is_flag=True, help='Disable streaming responses')
def main(api_key: Optional[str], no_tts: bool, no_stream: bool):
    """Gemini CLI - Chat with Google Gemini AI in your terminal."""
    
    cli = GeminiCLI()
    
    # Override config with command line options
    if api_key:
        cli.config.api_key = api_key
    if no_tts:
        cli.config.enable_tts = False
    if no_stream:
        cli.config.stream_responses = False
    
    # Initialize and run
    if not cli.initialize():
        sys.exit(1)
    
    try:
        cli.show_welcome()
        cli.chat_loop()
    except Exception as e:
        console.print(f"[red]Fatal error: {e}[/red]")
        logger.error(f"Fatal error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
