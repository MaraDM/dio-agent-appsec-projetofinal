# Laboratório

Código de estudo, só para rodar na sua máquina.

- `app_vulneravel.py`: login com SQL Injection proposital. Peça ao agente para analisá-lo.
- `app_corrigido.py`: versão com consulta parametrizada e senha com hash. Peça uma nova varredura para validar.

Os dois usam um `lab.db` local com a tabela `users`. O corrigido espera a coluna `senha_hash`; crie o banco de teste com dados fictícios.
