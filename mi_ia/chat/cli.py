import sys
from mi_ia.chat.chat_engine import responder

def main():
    if len(sys.argv) < 2:
        print('Uso: miia "mensaje"')
        return

    texto = " ".join(sys.argv[1:])
    out = responder(texto)
    print(out)

if __name__ == "__main__":
    main()
