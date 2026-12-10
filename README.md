# pardronizacao_integracao
Repositório para padronização e integração sobre GitHub

# 📘 Guia Prático: Como Usar Git e GitHub no Nosso Dia a Dia

**Setor:** Inovação e Cibersistemas para Automação  
**Para quem é este guia:** Técnicos, engenheiros e aprendizes atuando nas bancadas do chão de fábrica ou em trabalho remoto.

---

## 👋 Por que criamos este guia?

Quem já trabalhou em projetos de automação sabe o quanto é frustrante perder horas de programação porque alguém salvou um arquivo por cima do outro na bancada, ou ficar perdido entre várias versões enviadas por e-mail (`projeto_final_v2_agora_vai.zip`).

Com o crescimento dos nossos projetos de digitalização industrial — com pessoas trabalhando ao mesmo tempo na fábrica e à distância — precisamos de um jeito seguro e organizado de juntar o trabalho de todo mundo. Este guia é o nosso passo a passo oficial para você configurar suas ferramentas e colaborar sem dor de cabeça.

---

## 🧠 Entendendo o Básico (Sem Complicação)

Antes de sair clicando nos botões, vale alinhar quatro ideias simples sobre como nosso fluxo funciona:

* **Controle de Versão Distribuído:** Diferente de uma pasta comum na rede onde só uma pessoa mexe por vez, aqui cada integrante tem uma cópia completa do projeto e de todo o histórico no próprio computador. Você pode programar offline na bancada e sincronizar tudo depois.
* **Git vs. GitHub:** Muita gente confunde os dois, mas a diferença é simples:
  * O **Git** é o programa que roda "por baixo do capô" no seu computador, registrando cada alteração que você faz.
  * O **GitHub** é o site na nuvem onde guardamos o repositório oficial da equipe, revisamos códigos e compartilhamos entregas entre diferentes plantas.
* **Nossas Ferramentas de Trabalho:**
  * **GitHub Desktop:** É o programa visual que usamos para gerenciar o Git sem precisar decorar comandos difíceis de tela preta (terminal).
  * **VS Code:** É o nosso editor padrão para escrever códigos, scripts e documentações.

---

## ⚙️ Passo 1: Preparando o Ambiente pela Primeira Vez

> *(Dica para o grupo: insiram aqui um print da tela de Options > Accounts, Git e Integrations)*

Sentou na bancada ou abriu o notebook remoto pela primeira vez? Faça esta configuração rápida antes de começar:

1. **Conecte sua conta do GitHub:**
   * Abra o **GitHub Desktop**.
   * Vá no menu superior em **File > Options** (se estiver no Mac, **GitHub Desktop > Settings**).
   * Na aba **Accounts**, clique em **Sign in** ao lado de GitHub.com e faça o login pelo navegador.
2. **Assine suas alterações e defina a branch principal:**
   * Ainda nessa janela, clique na aba **Git**.
   * Coloque seu **nome completo** em *Name* e o **mesmo e-mail da sua conta do GitHub** em *Email*. É isso que garante que a equipe saiba quem fez cada ajuste no projeto.
   * Em *Default branch name for new repositories*, deixe marcada a opção `main`.
3. **Conecte o VS Code:**
   * Vá até a aba **Integrations**.
   * Em *External Editor*, escolha **Visual Studio Code** e clique em **Save**. Pronto, agora os dois programas conversam entre si!

---

## 🚀 Passo 2: Criando e Publicando um Projeto

> *(Dica para o grupo: insiram aqui prints da criação do repositório e do botão "Publish repository")*

### 1. Criando a pasta do projeto no seu computador (Repositório Local)

1. No GitHub Desktop, clique em **File > New repository...** (ou aperte `Ctrl + N`).
2. Preencha os dados com atenção:
   * **Name:** Dê um nome direto e sem espaços ou acentos (ex: `automacao-esteira-01`).
   * **Description:** Explique em uma frase para que serve o projeto.
   * **Local Path:** Escolha onde a pasta vai ficar salva no computador.
   * **Initialize this repository with a README:** Deixe essa caixinha marcada.
   * **Git Ignore:** Selecione a linguagem do seu projeto (ex: `Python`, `C++`) para que o Git ignore arquivos temporários que não precisam ir para a nuvem.
3. Clique em **Create repository**. Por enquanto, o projeto existe só na sua máquina.

### 2. Enviando para a nuvem (Repositório Remoto)

1. Na barra superior do GitHub Desktop, clique em **Publish repository**.
2. Confira o nome e a descrição.
3. Deixe marcada a opção **Keep this code private** para proteger os projetos internos da fábrica (ou desmarque se for um repositório público de estudo).
4. Clique em **Publish repository**. Pronto! Agora seu computador e o GitHub estão conectados.

### 3. Escrevendo o manual inicial (`README.md`)

Todo projeto precisa de uma "capa" explicando o que ele faz para quem abrir no GitHub.

1. No GitHub Desktop, clique no botão **Open in Visual Studio Code**.
2. No VS Code, abra o arquivo **`README.md`**.
3. Escreva um resumo usando **Markdown** (linguagem simples de formatação) contendo:
   * `# Nome do Projeto`
   * `## O que este projeto resolve`
   * `## Quem faz parte da equipe`
   * `## Como rodar ou testar na bancada`
4. Salve o arquivo (`Ctrl + S`).

---

## 🔄 Passo 3: O Ciclo do Dia a Dia (Salvar e Sincronizar)

> *(Dica para o grupo: insiram aqui um print da aba "Changes" mostrando as linhas verdes e o botão "Commit to main")*

Sempre que você editar um código ou atualizar o `README.md` no VS Code, siga estes três passos no GitHub Desktop:

1. **Confira o que mudou (Changes):** Ao voltar para o GitHub Desktop, os arquivos alterados aparecem na coluna da esquerda (**Changes**). Clicando neles, você vê em **verde** o que entrou de novo e em **vermelho** o que foi apagado.
2. **Crie um ponto de salvamento (Commit):**
   * No canto inferior esquerdo, preença o campo **Summary** com um resumo curto do que você fez (ex: `docs: adiciona instruções de teste no README`).
   * Se precisar explicar melhor, use o campo **Description** logo abaixo.
   * Clique no botão azul **Commit to main**. Isso salva a versão no histórico do seu computador.
3. **Mande para a equipe (Push):**
   * Para que o resto do time veja sua atualização, clique em **Push origin** na barra superior.

---

## 🤝 Passo 4: Trabalhando em Equipe sem Conflitos

Quando tem mais gente mexendo no mesmo projeto, o segredo é não alterar o código principal (`main`) diretamente.

1. **Antes de começar o turno:** Clique sempre em **Fetch origin** (e depois **Pull origin**, se aparecer) para puxar o que os colegas fizeram enquanto você estava fora.
2. **Crie sua própria linha de trabalho (Branch):** Clique em **Current branch > New branch**, dê um nome para a sua tarefa (ex: `feature/leitura-sensor`) e clique em **Create branch**. Assim você testa suas ideias com liberdade, sem risco de quebrar o código que já funciona.
3. **Peça revisão antes de juntar (Pull Request):** Terminou sua tarefa e clicou em **Push origin**? Clique em **Preview Pull Request** (ou **Create Pull Request**). O navegador vai abrir no GitHub para você chamar um colega da equipe para revisar seu código e clicar em **Merge** (unir tudo na `main`).

---

## 💡 Dicas de Ouro da Nossa Equipe

* **Não acumule trabalho:** Faça *commits* pequenos sempre que terminar uma etapa lógica. É muito mais fácil voltar atrás se algo der errado.
* **Use etiquetas nas mensagens de commit:** Isso ajuda todo mundo a bater o olho no histórico e entender o que foi feito:
  * `feat:` quando criar algo novo;
  * `fix:` quando corrigir um problema;
  * `docs:` quando mexer só em textos ou no `README.md`.
* **Bancada compartilhada:** Terminou seu horário no computador do chão de fábrica? Nunca vá embora sem dar **Push origin** (para não deixar seu código preso na máquina) e lembre-se de sair da sua conta no GitHub Desktop e no navegador.