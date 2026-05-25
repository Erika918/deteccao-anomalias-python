import pandas as pd
import numpy as np

np.random.seed(42)

transacoes_normais = np.random.normal(200, 50, 1000)

transacoes_suspeitas = np.random.normal(1500, 300, 20)

valores = np.concatenate([transacoes_normais, transacoes_suspeitas])

df = pd.DataFrame({
    "valor_transacao": valores
})

df.to_csv("data/transacoes.csv", index=False)

print("Dados gerados com sucesso!")