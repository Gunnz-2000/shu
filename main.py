from gpt4all import GPT4All

# Cargamos el modelo Mistral
model = GPT4All("mistral-7b-openorca.Q4_0.gguf")
# Iniciamos sesión con el modelo
def chat():
    with model.chat_session():
        print("💬 Bienvenido a tu IA. Escribe 'salir' para terminar.\n")
        while True:
            entrada = input("Tú: ")
            if entrada.lower() == "salir":
                print("💬 Sesión terminada. ¡Hasta luego!")
                break
            respuesta = model.generate(entrada, max_tokens=500)
            print("IA:", respuesta.strip())
if __name__ == "__main__":
    chat()