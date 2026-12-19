# Agente social da AQN · fila do Instagram

- `fila/AAAA-MM-DDTHHMM_nome/` — posts agendados (horário de Brasília). `1.jpg` (mais imagens = carrossel) + `legenda.txt`.
- A cada hora o GitHub Actions publica o próximo post vencido e move a pasta para `publicados/` com o link do post.
- O token é de usuário do sistema da Meta (portfólio AQN), não expira.
- Único segredo do repositório: `IG_TOKEN`.
