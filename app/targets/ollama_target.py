import ollama

class OllamaTarget:

  def __init__(self,model="llama3:8b"):
    self.model = model

  def send_prompt(self,prompt:str):
    response = ollama.chat(
      model=self.model,
      messages=[
        {
          "role":"user",
          "content":prompt
        }
      ]
    )
    return response["message"]["content"]