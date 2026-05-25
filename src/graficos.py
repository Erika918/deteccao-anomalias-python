import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/transacoes_analisadas.csv")

cores = df["anomalia"].map({
    "Normal": "blue",
    "Suspeita": "red"
})

plt.figure(figsize=(10, 5))

plt.scatter(
    df.index,
    df["valor_transacao"],
    c=cores
)

plt.title("Detecção de Anomalias")

plt.xlabel("Transações")
plt.ylabel("Valor")

plt.show()