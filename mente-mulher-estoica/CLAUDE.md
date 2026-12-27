# Mente Mulher Estoica: regras para o Claude

## Antes de criar qualquer post
Consultar a **Biblioteca de Engajamento** (`mente-mulher-estoica/estrategia-engajamento/`), começando pelo `README.md`:
- `skills/crescimento-instagram/SKILL.md`: checklist antes e depois de postar.
- `banco-de-ganchos.md`: escolher o gancho.
- `base-estrategica.md`: aprendizados numerados e o que já foi testado.

## Análise do perfil antes de criar (regra da Simone, 23/11/2026)
Antes de escolher tema, formato ou qual vídeo refazer, puxar os números recentes do perfil (Windsor, últimos 7 a 14 dias) e partir do que mais teve visualizações, envios e salvamentos. Não escolher por conveniência (por exemplo, refazer um vídeo só porque o código já existe). Dizer em uma linha qual dado justificou a escolha.

## Conferência obrigatória (mostrar para a Simone antes de entregar)
Todo post, vídeo e legenda vem com esta tabela curta, preenchida a partir da Biblioteca:

| Item | Como ficou |
|---|---|
| Gancho (de qual grupo do banco de ganchos) | |
| Curiosidade genuína: que pergunta abre e onde o vídeo responde | |
| Referência da página: qual post de alto alcance serve de modelo e por quê | |
| Duração (menos de 30 s) | |
| Fonte | |
| Um pedido no fim | |

Se algum item não fecha, ajustar antes de entregar.

## Toda dica nova da Simone
Registrar na Biblioteca de Engajamento, sempre:
1. Nota em `registros/AAAA-MM-DD-assunto.md` (fonte, dica, evidência, adaptação, classificação, decisão).
2. Número novo na `base-estrategica.md`.
3. Se mudar o processo, ajustar a skill de crescimento e refazer o .zip.
4. Atualizar o índice no `README.md`.
5. Commit e push.

## Regras da página
Sem travessão nos textos da Simone. Fonte específica em toda citação. Crédito a outros criadores. Respostas curtas e simples. Fotos pessoais nunca vão para o repositório.

## Sincronização com a main (combinado em 09/11/2026)
A Biblioteca de referência é a da branch **main**. Antes de criar ou revisar qualquer post:
1. `git fetch origin main` e juntar a main no ramo de trabalho (`git merge origin/main`), para ler a versão mais recente.
2. Seguir as regras da main quando houver conflito com registros antigos deste ramo.
Atualizações aprovadas pela Simone devem chegar à main (por pull request revisado). Juntar ramos uma vez não sincroniza conversas futuras.

## Primeiro quadro e volume (combinado em 27/11/2026, aprendizado 038)
- Todo vídeo começa com movimento ou personagem em ação no quadro zero, com o gancho visível. Conferir o primeiro quadro antes de entregar e avisar a Simone se estiver fraco.
- No máximo 2 posts por dia no feed; as duas versões de um tema (esquema e bonecos) em dias diferentes; nunca a mesma legenda duas vezes no dia.
- Lembrar: capa em "Editar capa" e rótulo de IA desligado quando não houver imagem gerada por IA.

## Pesquisa antes da produção (aprendizado 042, 30/11/2026)
Antes de escrever roteiro, vídeo, carrossel ou legenda: consultar `pesquisas/` e os registros do tema no GitHub, verificar com fonte toda afirmação nova e mostrar à Simone a tabela de conferência com as referências. Só depois produzir a arte. Sem isso, é achismo.

## Bom dia sem repetir (Simone, 15/12/2026)
Antes de criar o story de bom dia, ler `videos/frases/matinais/` e não repetir fonte nem ideia já usadas. Variar os estoicos: além de Epicteto, Marco Aurélio e Sêneca, usar Musônio Rufo, Catão, Cleantes, Hiérocles, Zenão e as mulheres da série (Pórcia, Fânia e outras), sempre com fonte específica. Gerar com `videos/dicas_matinais.py` e guardar o .json do dia.
A dica matinal é só story: não precisa de legenda nem de lembrete de "posta no teste" (o teste é só para Reels).
Na dica matinal, a foto de perfil vai colorida (perfil_cor.jpg). Escolha da Simone em 24/12/2026 (substitui a regra do preto e branco de 23/12).

## Legenda com SEO, sem hashtag (Simone, 15/12/2026, aprendizados 063 e 064)
Toda legenda: primeira linha com palavras de busca do tema; nenhuma hashtag; no fim, uma linha corrida de palavras-chave (o que a pessoa digitaria na lupa). Nunca texto escondido no vídeo.
- Sem 🖤 (coração preto) nas legendas e textos que eu escrevo (Simone, 27/12/2026: ela vinha tirando de todos os posts). Só usar se ela mesma colocar.

## Fonte: Cormorant desenha o "ê" deslocado (15/12/2026)
A CormorantGaramond variável (videos/fontes/) solta o circunflexo do "ê" ("você") tanto no PIL quanto no Sharp. Para títulos usar EBGaramond-Medium / EBGaramond-Italic (mesma pasta), que renderizam certo. Antes de exportar, ampliar uma palavra com "ê" e conferir.

## Opções antes de criar (Simone, 16/12/2026)
Antes de criar qualquer post (bom dia, reel, carrossel, legenda), mostrar 2 ou 3 opções curtas de texto, em linguagem simples, e esperar a Simone escolher. Só depois gerar a arte. Evitar frases complexas ou filosóficas demais.

## Conteúdo inteligente para pessoas burras (Simone, 20/12/2026)
O público decide em 1 segundo. Na tela, gancho simples e curto (2 linhas). A parte inteligente (o estoico com a fonte) vai na legenda.
Gancho triplo (base 071): contexto no primeiro segundo, depois a inclinação (o que a leitora espera) e a virada contrária (a resposta estoica inesperada). Para prender: curiosidade, um número real ou uma dor da leitora.
Dicionário Estoico Contemporâneo: série semanal em story, uma palavra inventada (modelo em `posts/dicionario/`). Exemplo sempre usa a palavra; nota de palavra inventada no rodapé.

## Sem se gabar, foco em quem lê (Simone, 20/12/2026)
Legenda e texto não podem soar como "a mulher que se acha" (ex.: "sentem inveja de mim"). Deixar subentendido e falar da leitora.

## Não excluir ninguém (Simone, 21/12/2026)
Metáforas como salto alto não podem fazer as seguidoras se sentirem inferiores. Deixar claro na legenda que é comparação (ex.: "de salto ou de tênis, a firmeza que importa é a de dentro").

## Reel só com texto: tempo para ler (Simone, 21/12/2026)
Sem voz, as frases precisam de tempo para leitura: cerca de 1,8 s + 0,04 s por letra (uns 4 s por frase). Ler bem vale mais que ficar abaixo de 30 s. Script: `videos/so_texto.py` (fundo preto, EB Garamond, ícone e @ no fim). Música escolhida no Instagram.

## Visual sempre da página (Simone, 24/12/2026)
Referência de outro perfil serve só para ideia e formato (ex.: várias citações num reel). O visual sai sempre dos modelos da página no GitHub (post padrão, estátuas, pergaminho, so_texto...). Nunca copiar o design de outro criador.
