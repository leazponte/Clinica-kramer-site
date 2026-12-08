# Site da Clínica Kramer Saúde Integrada

Site estático (HTML, CSS e JavaScript, sem dependências) em português, pronto para a Cloudflare.

## Estrutura

- `public/` é o site publicado: `index.html`, `especialidades.html`, `equipe.html`, `sobre.html`, `contato.html`, `404.html` e `assets/`.
- `scripts/build.py` gera as páginas HTML. Cabeçalho, rodapé, dados da clínica e textos ficam nele. Depois de editar, rode `python3 scripts/build.py`.
- `wrangler.jsonc` publica a pasta `public/` como Worker com arquivos estáticos.

## Publicar na Cloudflare

Opção recomendada (deploy automático a cada push):

1. No painel da Cloudflare: **Workers & Pages → Create → Pages → Connect to Git**.
2. Escolha este repositório.
3. Build command: deixe em branco. Build output directory: `public`.
4. Save and Deploy. O site sai em `https://<nome>.pages.dev`.

Pela linha de comando: `npx wrangler deploy` (usa o `wrangler.jsonc`).

## Antes do lançamento (a prévia usa dados de exemplo)

- Horários, duração e formato da primeira consulta são exemplos: confirmar com a clínica (em `scripts/build.py`).
- Minibiografia da Dra. Lorena é um rascunho: precisa da aprovação dela.
- Incluir o RQE da Dra. Lorena para citar a especialidade (exigência do CFM).
- Agendamento: hoje o formulário abre o WhatsApp com a mensagem pronta. Trocar ou somar a agenda online da clínica quando definida.
- Remover `noindex` das páginas e trocar o `public/robots.txt` para liberar o Google; configurar o domínio.
- Fontes: a prévia usa Tenor Sans e Montserrat (Google Fonts) no lugar de Carla Sans e Proxima Nova.
