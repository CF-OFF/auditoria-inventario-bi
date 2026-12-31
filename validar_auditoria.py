import pandas as pd

df = pd.read_csv("auditoria_inventario_ficticia.csv")
print("Linhas:", len(df))
print("Duplicatas exatas:", df.duplicated().sum())
print("Nulos por coluna:\n", df.isna().sum())
print("Pendente_Revisao:", (df["status_tolerancia"] == "Pendente_Revisao").sum())
top5 = df.assign(abs_val=df["valor_divergencia"].abs()).sort_values("abs_val", ascending=False)
print("Top 5 valor_divergencia abs:\n", top5[["sku", "data_auditoria", "status_tolerancia", "abs_val"]].head(5))
