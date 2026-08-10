from openai import APIConnectionError, APIStatusError, RateLimitError

from .openai_client import client


def run_chatbot():
    print("AI Chatbot is ready!")
    print("Type 'exit' to quit.")
    
    while True:
        user_message = input("You: ").strip()
        
        if user_message.lower() == "exit":
            print("Goodbye!")
            break
        
        if not user_message:
            print("AI: Please enter a message.")
            continue
        
        try:
            response = client.responses.create(
                model="gpt-5-mini",
                input=user_message
                
            )
            
            print("AI:", response.output_text)
            
        except RateLimitError:
            print("AI: The API is currently unavalibale because the account has no available credits.")
            
        except APIConnectionError:
            print("AI: Cloud not connect to the OpenAI API. Please check your internet connection.")
            
        except APIStatusError as error:
            print(f"AI: OpenAI API error ({error.status_code}).")
            
        except Exception as error:
            print(f"AI: Unexpected error: {error}")
            
            
    if __name__ == "__main__":
        run_chatbot()