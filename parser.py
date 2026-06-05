import os
import re
from typing import List, Dict

class DialogueParser:
    """
    Parses dialogue text files and structures the text into a list of speaker lines.
    """
    
    @staticmethod
    def parse_file(file_path: str) -> List[Dict[str, str]]:
        """
        Reads a file and parses its contents into structured dialogue.
        Returns a list of dictionaries: [{"speaker": "Name", "text": "Message"}, ...]
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"The file {file_path} does not exist.")
            
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        return DialogueParser.parse_text(content)
        
    @staticmethod
    def parse_text(text: str) -> List[Dict[str, str]]:
        """
        Parses raw text into structured dialogue.
        Expects formats like "Speaker Name: message text"
        """
        structured_dialogue = []
        lines = text.strip().split('\n')
        
        current_speaker = "Unknown"
        current_text = []
        
        # Regex to detect "Speaker: Text" or "Speaker - Text"
        # Handles typical names, spaces, and standard punctuation delimiters.
        speaker_pattern = re.compile(r'^([A-ZА-Яa-zа-я0-9\s_\-]+)[:\-]\s*(.*)$')
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            match = speaker_pattern.match(line)
            if match:
                # Save previous speaker's accumulated lines if they exist
                if current_text:
                    structured_dialogue.append({
                        "speaker": current_speaker,
                        "text": " ".join(current_text)
                    })
                    
                current_speaker = match.group(1).strip()
                current_text = [match.group(2).strip()]
            else:
                # Continuation of the previous speaker's line, or if first line has no speaker
                if current_text:
                    current_text.append(line)
                else:
                    # Rare case: first line doesn't match the pattern
                    current_text.append(line)
                
        # Append the very last accumulated line
        if current_text:
            structured_dialogue.append({
                "speaker": current_speaker,
                "text": " ".join(current_text)
            })
            
        return structured_dialogue
