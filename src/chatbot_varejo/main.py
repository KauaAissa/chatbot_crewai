#!/usr/bin/env python
import warnings
from chatbot_varejo.crew import ChatbotVarejo

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run():
    """
    Roda o chatbot de varejo no modo interativo (console).
    """
    chatbot = ChatbotVarejo().crew()
    print("=== Chatbot CrewAI - CRUD Varejo ===")
    print("Digite 'sair' para encerrar.\n")

    while True:
        mensagem = input("Cliente: ")
        if mensagem.lower() in ["sair", "exit", "quit"]:
            print("Encerrando chatbot. Até logo!")
            break

        try:
            resultado = chatbot.kickoff(inputs={"mensagem_cliente": mensagem})
            print("Bot:", resultado)
        except Exception as e:
            print("Erro ao processar a mensagem:", str(e))

if __name__ == "__main__":
    run()
