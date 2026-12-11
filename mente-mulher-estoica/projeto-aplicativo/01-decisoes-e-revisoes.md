# App Mente Mulher Estoica · Esboço

Planejamento inicial do app que vai vender conteúdos estoicos. Este documento é o
mapa: conceito, telas, versão mínima (MVP), ideias de tecnologia e próximos passos.

---

## Conceito em uma frase

Um app onde mulheres em reconstrução emocional encontram, todo dia, uma reflexão
estoica curta e podem aprofundar comprando ebooks, o diário guiado e cursos.

## Para quem

Mulheres de 25 a 45 anos, muitas mães, cansadas de sobreviver no impulso, na culpa
e na comparação. Buscam autocontrole, fé, valor próprio e elegância interior.

## Promessa

Sair do impulso e da culpa, um dia de cada vez, com filosofia prática e fé.

---

## Telas principais

1. **Início (Reflexão do dia)** — a frase estoica de hoje, com espaço para registro.
2. **Diário** — histórico de reflexões e anotações da usuária.
3. **Biblioteca** — ebooks, cursos e o diário guiado, à venda ou já adquiridos.
4. **Séries** — destaque para *Bíblia e Estoicismo*.
5. **Perfil e plano** — assinatura, compras e configurações.

## MVP (primeira versão, o mínimo que já entrega valor)

- [ ] Tela de Reflexão do dia (conteúdo estático rotativo).
- [ ] Registro simples no diário (salvo no aparelho).
- [ ] Vitrine de 1 diário digital + 1 ebook, com botão de compra.
- [ ] Plano gratuito (Semente) funcionando.

> Objetivo do MVP: provar que as mulheres voltam todo dia e que compram o primeiro produto.

## Depois do MVP

- Login e sincronização entre aparelhos.
- Pagamento recorrente (plano Raiz e Rocha).
- Cursos curtos em vídeo.
- Notificação diária da reflexão.

---

## Ideias de tecnologia

Nada definido ainda. Opções, do mais simples ao mais completo:

| Caminho | Bom para | Observação |
| --- | --- | --- |
| **Site/PWA** (HTML, CSS, JS) | Começar rápido e barato, funciona no celular como app | Ótimo para o MVP. Já dá para prototipar aqui no repositório. |
| **No-code** (ex.: Glide, Softr) | Publicar sem programar | Menos controle da estética. |
| **App nativo** (Flutter, React Native) | Experiência completa nas lojas | Mais trabalho, deixar para depois de validar. |

**Recomendação:** começar como **PWA** (um site que instala no celular). É o menor
esforço para validar, e o protótipo em `prototipo-antigo/index.html` já mostra o visual.

## Estética e voz (não negociáveis)

- Preto e branco editorial, preto e dourado, tipografia serifada, muito respiro.
- Voz direta, introspectiva, firme. Sem exclamação, sem travessão, sem clichê de coach.
- Fecho em imperativo universal.

---

## Próximos passos

1. Aprovar o catálogo de produtos (`04-produtos-e-precos.md`).
2. Escolher o produto de estreia (sugestão: diário digital em PDF).
3. Evoluir o protótipo HTML para as telas do MVP.
4. Reunir o conteúdo das primeiras reflexões diárias (30 a 90 dias).

---

## Decisão de 11/12/2026

- Base escolhida: projeto do Lovable **"Mente Estoica Mulher"** (b085929e). Já tem login, Supabase, diário, biblioteca, trilhas de 21 dias e área administrativa.
- "Sabedoria Florescente" fica arquivado, para não confundir.
- Ainda não está publicado. A tela de assinatura (R$ 39/mês ou R$ 297/ano) é só demonstrativa e o botão está desligado.
- Ordem até a primeira mensalidade:
  1. Piloto de 7 dias (tarefa do Asana) com duas contas de teste: cadastro, leitura, diário e privacidade dos registros.
  2. Definir a entrega mensal que sustenta a renovação (sugestão: uma trilha temática nova por mês). Começar com um único plano mensal.
  3. Publicar e ligar a cobrança juntas, testando pagamento, renovação e cancelamento.
- Ajuste pendente: o público da página é misto. Revisar textos do app que falam só com mulheres.
- Lucidez segue como projeto separado (gratuito, sem cadastro).

## Revisão do código no Lovable (11/12/2026, só leitura)

**O que está bom**
- Diário, favoritos e progresso: cada conta só lê e grava os próprios registros (regras de acesso do banco ativas).
- Leitura só aparece publicada se tiver autor e obra preenchidos. Livro só é publicado com direito autoral resolvido.
- 7 leituras com fonte (Epicteto, Sêneca, Marco Aurélio, Musônio Rufo), cada uma com "o que isto não significa" e aviso de cuidado.
- 4 trilhas de 21 dias (Reconstrução, Limites sem culpa, Autodomínio, Do impulso à direção). Dias 1 a 7 grátis, 8 a 21 premium.

**O que bloqueia a cobrança (corrigir antes de vender)**
1. A pessoa consegue se dar acesso premium sozinha. A regra "Own subscription waitlist update" deixa a conta alterar qualquer campo da própria assinatura, inclusive status e access_level. Só o sistema de pagamento deveria mudar esses campos.
2. O conteúdo premium não está protegido no banco. Leituras e dias de trilha publicados são lidos por qualquer pessoa, até sem login, mesmo marcados como premium. Hoje o bloqueio é só visual.
3. O diário também fica guardado no aparelho. Em celular ou computador compartilhado, outra pessoa pode ler. Avisar na tela e oferecer "apagar dados deste aparelho" ao sair.

**Ajustes de conteúdo**
- Textos falam só com mulheres ("calada", "pronta", "filha, mãe", "defeito feminino"). Revisar para o público misto, mantendo Musônio Rufo como origem histórica.
- Referências científicas: espaço reservado vazio. Preencher com estudos verificados antes de publicar.
- Cortar travessões dos textos.

## Concorrentes (lista colada pela Simone em 11/12/2026, resultado de busca do Google com IA, não verificado)

| App | O que oferece |
|---|---|
| Stoic (getstoic.com) | Diário guiado com IA, saúde mental, iOS e web. Em inglês |
| Roots | Lição de filosofia de 2 a 3 min por dia, vários pensadores |
| Stoicus | Frases e exercícios, Android |
| Memento Mori: Caminho Estoico | Diário, metas, citações, chatbot com estoicos (4,6, 1.635 avaliações) |
| Estoicismo: Frases e Sabedoria | Frase do dia, widgets, quizzes, IA (4,4, 8.744 avaliações) |
| Estoicismo (App Store) | Áudios e reflexões diárias |

**O que todos já fazem:** frase do dia, diário, citações. Isso não diferencia.

**Diferencial possível do nosso app:**
1. Autoria e voz da Simone (educadora, desenvolvimento humano), não banco de frases genérico.
2. Fonte verificada em cada citação e a parte "o que isto não significa" (contra estoicismo como repressão).
3. Trilhas temáticas sobre relações, limites, impulso e reconstrução, ligadas aos temas que mais engajam no Instagram.
4. Comunidade que já existe: a página e o grupo levam as primeiras assinantes.
5. Em português, pensado para o Brasil.

**O que não copiar:** chatbot que "fala como Marco Aurélio" (risco de inventar citação), quiz raso.
**Próximo passo:** baixar 2 deles (Memento Mori e Estoicismo: Frases e Sabedoria) e anotar o que irrita e o que prende.

## Ideia da Simone (11/12/2026): registros do dia + relatório da noite

Base estoica: o exame da noite de Sêneca (De Ira, livro III, 36): ao fim do dia, perguntar que mal curei hoje, a que vício resisti, em que estou melhor.

**Durante o dia (registro rápido, 1 toque + frase curta opcional)**
- Pausei antes de reagir
- Separei o que depende de mim do que não depende
- Mantive um limite
- Descrevi o fato sem julgamento
- Agi pelo impulso (sem culpa: é dado, não nota)
- Gratidão / algo bom

**Na hora escolhida pela pessoa (ex.: 21 h): relatório do dia**
- Quantos registros de cada tipo e em que horário.
- O que se repetiu na semana (ex.: impulso sempre à noite).
- As 3 perguntas de Sêneca, com espaço para responder.
- Uma frase de fecho com fonte.
- Sem pontuação, sem ranking, sem "você falhou".

**Decisões técnicas sugeridas**
- Relatório montado por regras simples, sem IA no início: mais barato e o diário não sai da conta da pessoa.
- Lembrete da noite: notificação só depois de publicar como app instalável (PWA).
- Recurso pago (premium) depois dos 7 dias grátis.

## Referência: app de @duelos_filosoficos (prints enviados pela Simone, 11/12/2026)

"O Minuto de Filosofia para Não Filósofos", gratuito no Google Play, divulgado em Reels com filósofos feitos por IA (com aviso "cenas criadas com apoio de IA").

| Recurso deles | Levar para o nosso? |
|---|---|
| Reflexão diária no horário que a pessoa escolhe | Sim. Casa com o relatório da noite |
| Glossário: palavra difícil em dourado, toca e vê o significado com exemplo | **Sim, prioridade.** Combina com a Simone educadora (linguagem simples, inclusão) |
| Gerador de card com a frase (1:1, 4:5, 9:16; tema escuro ou dourado), para baixar e postar | **Sim.** A seguidora posta e divulga o app de graça. Usar o padrão 056 e assinatura da página |
| 102 perfis de filósofos | Em versão menor: só estoicos (Zenão, Epicteto, Sêneca, Marco Aurélio, Musônio Rufo, Hiérocles) + mulheres estoicas |
| 74 vertentes filosóficas | Não. Foco é estoicismo aplicado |
| Favoritos, pastas e busca | Favoritos já existe. Busca depois |
| Divulgação com filósofo de IA falando | Possível, sempre com o aviso de IA e sem inventar citação |

Diferença que fica nossa: trilhas de 21 dias, diário com exame da noite, "o que isto não significa" e a voz autoral da Simone. Eles são enciclopédia; o nosso é prática.
Crédito: ideia observada em @duelos_filosoficos. Não copiar textos nem visual.

## Confirmado em 11/12/2026
- O app que a Simone está criando é este mesmo (Lovable "Mente Estoica Mulher", b085929e). A outra análise colada por ela confere com a minha.
- Conferido no código: a Biblioteca pública não lê a tabela de livros. Só o painel da autora (admin) usa "books". Ebook cadastrado não aparece para o público.
- Cuidado: o livro é cadastrado com um link de arquivo (file_url). Se for link aberto, quem tiver o link baixa o ebook pago sem assinar. Guardar os ebooks em armazenamento privado e liberar só para assinantes.
- Primeiro teste antes de subir o acervo: cadastrar 1 ebook no painel, ver na Biblioteca e abrir no celular.

## Pedido enviado ao Lovable (11/12/2026)
Itens 1 e 4 da lista única (`00-o-que-falta.md`), juntos porque mexem em quem acessa o quê:
1. Assinatura: a pessoa só altera "lista de espera"; plano e status só por admin ou pagamento.
2. Conteúdo premium protegido no banco (não só na tela).
3. E-books na Biblioteca, com arquivo em armazenamento privado e link temporário.
Em paralelo: Simone revisa o livro. Teste do caminho completo com o Diário de 30 dias.

## Conferência do Lovable (11/12/2026, noite)
- Outro assistente (ChatGPT) já tinha pedido ao Lovable um reforço de segurança. Resultado: arquivo `docs/phase1-hardening.sql`, **ainda não aplicado** porque o Lovable Cloud (banco) está pausado.
- O que esse arquivo resolve: a pessoa não consegue mais se dar plano pago (trigger que bloqueia mudança de plano para quem não é admin). Diário, favoritos e progresso seguem só da dona.
- O que ele **não** resolve: conteúdo premium continua aberto (leituras e dias de trilha publicados são lidos sem checar assinatura); livro premium não aparece para assinante (só livros "compartilháveis"); não há armazenamento privado para os ebooks.
- O pedido do Claude (bloqueio premium + ebooks em armazenamento privado) está na fila, posição 1, com a fila pausada.
- Para andar: Simone reativa o Lovable Cloud e libera a fila no editor.
- Manuscrito do livro: PDF de 22 páginas gerado no ChatGPT ("Ebook_Mente_Mulher_Estoica_Manuscrito.pdf"). O link "sandbox:" só abre lá; precisa ser baixado e anexado aqui.
