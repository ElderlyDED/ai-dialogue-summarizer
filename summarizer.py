import logging
from typing import List, Dict
from api_client import GitHubAIClient
from parser import DialogueParser

logger = logging.getLogger(__name__)

# Approximate conversion: 1 token ~ 4 characters
# Setting a conservative limit for 128k context window (e.g., 300,000 characters)
# For standard gpt-4o we might want to restrict to 100,000 chars just to be safe.
MAX_CHARS = 100000 

class DialogueSummarizer:
    """
    Orchestrates the parsing of dialogue files and coordinates with the AI API
    to generate structured summaries and insights.
    """
    
    def __init__(self, model_name: str = "openai/gpt-4o"):
        self.api_client = GitHubAIClient(model_name=model_name)
        
    def summarize(self, file_path: str, custom_prompt: str = None) -> str:
        """
        Parses dialogue from a file, structures it, and sends it to the LLM for summarization.
        """
        logger.info(f"Starting summarization process for: {file_path}")
        
        # 1. Parse text
        try:
            structured_dialogue = DialogueParser.parse_file(file_path)
        except Exception as e:
            logger.error(f"Error while reading or parsing the file: {e}")
            raise
            
        if not structured_dialogue:
            logger.warning("Parsed dialogue is empty.")
            raise ValueError("The provided dialogue file is empty or could not be parsed.")
            
        # 2. Format for AI
        formatted_dialogue = self._format_for_ai(structured_dialogue)
        
        # Check context length to avoid huge payload errors
        if len(formatted_dialogue) > MAX_CHARS:
            logger.warning(f"Dialogue is too long ({len(formatted_dialogue)} chars). Truncating to {MAX_CHARS} chars.")
            formatted_dialogue = formatted_dialogue[:MAX_CHARS] + "\n... [TRUNCATED DUE TO LENGTH]"
            
        # 3. Determine prompt
        system_prompt = custom_prompt if custom_prompt else self._get_default_system_prompt()
        
        # 4. Call AI
        logger.info("Requesting summary from AI model...")
        summary = self.api_client.analyze_text(
            system_prompt=system_prompt,
            user_text=formatted_dialogue
        )
        return summary

    def _format_for_ai(self, dialogue: List[Dict[str, str]]) -> str:
        """
        Converts the structured dictionary representation back into a clear format
        optimized for LLM processing.
        """
        formatted = []
        for entry in dialogue:
            speaker = entry.get("speaker", "Unknown")
            text = entry.get("text", "")
            formatted.append(f"[{speaker}]: {text}")
            
        return "\n".join(formatted)
        
    def _get_default_system_prompt(self) -> str:
        """
        Returns the default system prompt instructing the model on how to analyze the dialogue.
        """
        return (
            "You are an expert business analyst and dialogue summarizer. "
            "Your task is to analyze the provided dialogue and output a structured summary. "
            "Please format your response using Markdown and include the following sections:\n\n"
            "## 1. Key Themes\n"
            "Outline 2-3 main topics discussed in the conversation.\n\n"
            "## 2. Timeline\n"
            "Provide a brief sequential overview of how the discussion unfolded.\n\n"
            "## 3. Agreements\n"
            "List any decisions made or points agreed upon by the participants.\n\n"
            "## 4. Action Items\n"
            "Specify tasks assigned or implied, broken down by speaker."
        )
