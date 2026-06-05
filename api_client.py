import os
import logging
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage
from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import AzureError, HttpResponseError
from dotenv import load_dotenv

# Load environment variables from .env if present
load_dotenv()

# Setup basic logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)

class GitHubAIClient:
    """
    Client for interacting with GitHub Models API using Azure AI Inference.
    """
    
    def __init__(self, model_name: str = "openai/gpt-4o"):
        self.endpoint = "https://models.github.ai/inference"
        self.model = model_name
        
        token = os.environ.get("GITHUB_TOKEN")
        if not token:
            logger.error("GITHUB_TOKEN environment variable is not set.")
            raise ValueError("Environment variable GITHUB_TOKEN is not set. Please set it to proceed.")
            
        self.client = ChatCompletionsClient(
            endpoint=self.endpoint,
            credential=AzureKeyCredential(token)
        )
        logger.info(f"Initialized GitHubAIClient with model '{self.model}'.")

    def analyze_text(self, system_prompt: str, user_text: str) -> str:
        """
        Sends system prompt and user text to the LLM and returns the response content.
        """
        logger.info("Sending request to GitHub Models API...")
        try:
            response = self.client.complete(
                messages=[
                    SystemMessage(content=system_prompt),
                    UserMessage(content=user_text),
                ],
                model=self.model,
                temperature=0.3,
                max_tokens=2048
            )
            logger.info("Successfully received response from API.")
            return response.choices[0].message.content
        except HttpResponseError as e:
            if e.status_code == 429:
                logger.error("API Rate limit exceeded (429). Please wait before making more requests.")
            else:
                logger.error(f"HTTP Error during API call: {e.status_code} - {e.reason}")
            raise
        except AzureError as e:
            logger.error(f"API Request failed due to AzureError: {e}")
            raise
        except Exception as e:
            logger.error(f"An unexpected error occurred during API call: {e}")
            raise
