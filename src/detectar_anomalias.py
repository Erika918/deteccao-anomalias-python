import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("data/transacoes.csv")

modelo = IsolationForest(
    contamination=0.02,
    random_state=42
)

df["anomalia"] = modelo.fit_predict(
    df[["valor_transacao"]]
)

df["anomalia"] = df["anomalia"].map({
    1: "Normal",
    -1: "Suspeita"
})

df.to_csv("data/transacoes_analisadas.csv", index=False)

print(df.head())