#base_agent
import json
import re
from abc import ABC, abstractmethod
from typing import Any, Dict
import google.generativeai as genai


class BaseAgent(ABC):
    """Base class for all agents"""

    # Token limits for Gemini models
    MAX_INPUT_TOKENS = 1000000  # Gemini 2.5 has 1M token context
    MAX_OUTPUT_TOKENS = 8192

    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.model = genai.GenerativeModel('models/gemini-2.5-flash')
        print(f" {name} initialized")

    def estimate_tokens(self, text: str) -> int:

        return len(text) // 4 #This is the common rule for AI model

    def validate_input_size(self, text: str, name: str = "input"):
        """Check if input is within token limits"""
        tokens = self.estimate_tokens(text)
        if tokens > self.MAX_INPUT_TOKENS:
            raise ValueError(
                f"{name} is too long ({tokens} tokens). "
                f"Maximum is {self.MAX_INPUT_TOKENS} tokens. "
                f"Please shorten your text."
            )
        return tokens

    def _extract_json(self, text: str) -> Dict[str, Any]:
        """Extract JSON from response"""
        # Remove markdown code blocks
        text = re.sub(r'```json\s*', '', text)
        text = re.sub(r'```\s*', '', text)

        # Find JSON object
        start = text.find('{')
        end = text.rfind('}') + 1

        if start != -1 and end > start:
            json_str = text[start:end]
            return json.loads(json_str)

        raise ValueError("No JSON found in response")

    def call_gemini(self, prompt: str) -> Dict[str, Any]:
        """Call Gemini and return JSON"""
        response = self.model.generate_content(prompt)
        return self._extract_json(response.text)

    @abstractmethod
    def process(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        #Process inputs and return outputs
        #each subclass must implement it.
        pass

    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """Run the agent"""
        return self.process(inputs)