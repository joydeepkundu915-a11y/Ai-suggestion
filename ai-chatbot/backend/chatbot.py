"""
Local AI Chatbot using Hugging Face DialoGPT model.
This model is trained on conversational data and provides human-like responses.
"""

from transformers import AutoTokenizer, AutoModelForCausalLM
import torch


class ChatBot:
    """A conversational AI chatbot using DialoGPT model."""

    def __init__(self):
        self.model_name = "microsoft/DialoGPT-medium"
        self.tokenizer = None
        self.model = None
        self.chat_history_ids = None
        self.initialized = False

    def initialize(self):
        """Load the model and tokenizer."""
        if self.initialized:
            return

        print(f"Loading {self.model_name} model...")
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.model = AutoModelForCausalLM.from_pretrained(self.model_name)
        self.chat_history_ids = None
        self.initialized = True
        print("Model loaded successfully!")

    def get_response(self, user_input: str) -> str:
        """Generate a response for the given user input."""
        if not self.initialized:
            self.initialize()

        # Encode user input and append to chat history
        new_input_ids = self.tokenizer.encode(
            user_input + self.tokenizer.eos_token, 
            return_tensors="pt"
        )

        # Append to chat history
        if self.chat_history_ids is not None:
            bot_input_ids = torch.cat(
                [self.chat_history_ids, new_input_ids], 
                dim=1
            )
        else:
            bot_input_ids = new_input_ids

        # Generate response
        with torch.no_grad():
            response_ids = self.model.generate(
                bot_input_ids,
                max_length=1000,
                pad_token_id=self.tokenizer.eos_token_id,
                no_repeat_ngram_size=3,
                do_sample=True,
                top_k=50,
                top_p=0.95,
                temperature=0.7,
            )

        # Update chat history (keep last 1000 tokens for context)
        self.chat_history_ids = response_ids[:, -1000:]

        # Decode and return response
        response = self.tokenizer.decode(
            response_ids[:, bot_input_ids.shape[-1]:][0], 
            skip_special_tokens=True
        )

        return response if response else "I'm not sure how to respond to that."

    def reset(self):
        """Clear chat history and start fresh."""
        self.chat_history_ids = None


# Global chatbot instance
chatbot = ChatBot()


def get_chatbot() -> ChatBot:
    """Get the global chatbot instance."""
    return chatbot
