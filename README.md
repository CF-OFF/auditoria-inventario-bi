# Auditoria de Inventário, Acuracidade e Divergências (Físico vs. Sistêmico)

Base 100% fictícia (248 linhas, 8 duplicatas propositais, 5 Pendente_Revisao) para portfólio de transição para Dados/BI.
- Regra de acuracidade: 1 - |valor_divergencia| / valor_total_sistema; Pendente_Revisao conta como falha.
- Tolerância ABC: A = 0%, B = 2%, C = 5%.
- Fluxo: Excel/CSV -> PostgreSQL/Supabase -> Power BI (estrela + DAX) -> Python (validar_auditoria.py).
## Dashboard
![Dashboard Power BI](dashboard.png.jpeg)
