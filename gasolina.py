import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

dados = pd.read_csv("gasolina.csv")

sns.set_theme(style="whitegrid")
plt.figure(figsize=(8, 5))
grafico = sns.lineplot(
    x="dia",
    y="venda",
    data=dados,
    marker="o",
    linewidth=2,
    color="#2C7BB6",
    label="Preço médio"
)

plt.title("Variação do preço da gasolina em São Paulo (Julho/2021)", fontsize=12, fontweight="bold")
plt.xlabel("Dia do mês", fontsize=10)
plt.ylabel("Preço de venda (R$)", fontsize=10)
plt.legend(title="Legenda")
plt.tight_layout()

plt.savefig("gasolina.png")

plt.show()
