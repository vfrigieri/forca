import random

PALAVRAS = [
    "python", "abacaxi", "computador", "futebol", "girafa",
    "teclado", "montanha", "biblioteca", "chocolate", "foguete",
    "elefante", "guitarra", "cachorro", "borboleta", "vulcao",
]

FORCA = [
    """
       ------
       |    |
       |
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    ---------
    """,
]

MAX_ERROS = len(FORCA) - 1


def escolher_palavra():
    return random.choice(PALAVRAS)


def mostrar_palavra(palavra, letras_certas):
    return " ".join(letra if letra in letras_certas else "_" for letra in palavra)


def jogar():
    palavra = escolher_palavra()
    letras_certas = set()
    letras_erradas = set()
    erros = 0

    print("Bem-vindo ao Jogo da Forca!\n")

    while erros < MAX_ERROS:
        print(FORCA[erros])
        print("Palavra:", mostrar_palavra(palavra, letras_certas))
        print("Letras erradas:", ", ".join(sorted(letras_erradas)) or "nenhuma")

        if all(letra in letras_certas for letra in palavra):
            print("\nParabéns! Você acertou a palavra:", palavra)
            return

        chute = input("\nDigite uma letra: ").strip().lower()

        if len(chute) != 1 or not chute.isalpha():
            print("Digite apenas uma letra válida.\n")
            continue

        if chute in letras_certas or chute in letras_erradas:
            print("Você já tentou essa letra.\n")
            continue

        if chute in palavra:
            letras_certas.add(chute)
            print("Boa! Letra certa.\n")
        else:
            letras_erradas.add(chute)
            erros += 1
            print("Letra errada!\n")

    print(FORCA[erros])
    print(f"Game over! A palavra era: {palavra}")


if __name__ == "__main__":
    jogar()
