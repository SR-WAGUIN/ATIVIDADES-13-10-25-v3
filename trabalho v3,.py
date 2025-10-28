import os
import csv

BASE_DIR = os.path.dirname(__file__)
DATA_DIR = os.path.join(BASE_DIR, "data")

FILMES = os.path.join(DATA_DIR, "filmes.csv")
AVALIACAO = os.path.join(DATA_DIR, "filmes_avaliacao.csv")
INDICACAO = os.path.join(DATA_DIR, "filmes_indicacao.csv")


def avaliar_filmes():
    filmes = []
    with open(FILMES, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            filmes.append(row)

    for filme in filmes:
        while True:
            try:
                nota = float(input(f"Digite a nota (0 a 10) para '{filme['Título']}': "))
                if 0 <= nota <= 10:
                    filme["Nota"] = nota
                    break
                else:
                    print("⚠️  A nota deve estar entre 0 e 10.")
            except ValueError:
                print("⚠️  Digite um número válido.")

    with open(AVALIACAO, "w", newline='', encoding="utf-8") as csvfile:
        fieldnames = ["Ano", "Título", "Nota"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(filmes)

    print(f"\n✅ Avaliações salvas em '{AVALIACAO}'.")


def gerar_indicacoes():
    filmes = []
    with open(AVALIACAO, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            row["Nota"] = float(row["Nota"])
            filmes.append(row)

    top5 = sorted(filmes, key=lambda x: (-x["Nota"], x["Título"]))[:5]

    with open(INDICACAO, "w", newline='', encoding="utf-8") as csvfile:
        fieldnames = ["Ano", "Título", "Nota"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(top5)

    print(f"✅ Top 5 filmes salvos em '{INDICACAO}'.")


def mostrar_top_filmes():
    filmes = []
    with open(INDICACAO, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            row["Nota"] = float(row["Nota"])
            filmes.append(row)

    filmes.sort(key=lambda x: x["Nota"], reverse=True)

    print("\n🎥 TOP FILMES RECOMENDADOS 🎥")
    print("-" * 45)
    for filme in filmes:
        print(f"{filme['Título']} ({filme['Ano']}) — Nota: {filme['Nota']}")
    print("-" * 45)


if __name__ == "__main__":
    print("=== Sistema de Avaliação de Filmes ===")
    avaliar_filmes()
    gerar_indicacoes()
    mostrar_top_filmes()

