import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Inicialize o cliente (ele buscará a chave em OPENAI_API_KEY por padrão)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def enviar_mensagem(mensagem):
    resposta = client.chat.completions.create(
        model="gpt-4o", # Ou "gpt-3.5-turbo"
        messages=[
            {"role": "user", "content": mensagem}
        ]
    )
    return resposta.choices[0].message.content

# Exemplo de uso
print(enviar_mensagem("Olá, como você está?"))