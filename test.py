import asyncio
from autogen_core.models import UserMessage
from autogen_ext.models.ollama import OllamaChatCompletionClient

# Assuming your Ollama server is running locally on port 11434.

async def main()->None:
    ollama_model_client = OllamaChatCompletionClient(model="llama3.1",apikey="")
    print(ollama_model_client.model_info)
    response = await ollama_model_client.create([UserMessage(content="What is the capital of France?", source="user")])
    print("Response from llama3 model:")
    print(response)
    await ollama_model_client.close()

asyncio.run(main())
