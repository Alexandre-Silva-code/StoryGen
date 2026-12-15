# StoryGen — Gerador de Histórias com GLC

Projeto 2 da disciplina de Linguagens Formais e Computabilidade (LFC) — UFPB.

## Objetivo

Gerar histórias automaticamente utilizando Gramáticas Livres de Contexto (GLC), demonstrando regras de produção, derivação mais à esquerda e árvores de derivação.

## Funcionalidades

- Geração de histórias de fantasia, aventura, terror e romance.
- Personalização de personagens e lugares.
- Exibição das regras de produção, dos passos da derivação e da árvore correspondente.
- Cópia da história gerada.

## Tecnologias e pré-requisitos

- Python 3.9 ou superior (recomenda-se Python 3.11 ou 3.12).
- Flask 3.x, instalado via pip.
- HTML, CSS e JavaScript.
- Git (para clonar o repositório) e um navegador web.

## Instalação e execução

Baixe o repositório pelo botão **Code > Download ZIP** do GitHub e extraia-o, ou copie a URL HTTPS em **Code** e execute `git clone URL_DO_REPOSITORIO`, substituindo o marcador pela URL copiada. Abra o terminal na pasta que contém `main.py`.

### macOS e Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Acesse [http://127.0.0.1:5000](http://127.0.0.1:5000) no navegador. Para encerrar o servidor, pressione `Ctrl+C` no terminal.

### Compilação

Python não exige compilação manual para executar este projeto. Opcionalmente, verifique a sintaxe dos arquivos com:

```bash
python -m compileall main.py gramatica.py gerador.py test_storygen.py
```

No Windows, substitua `python` por `.\.venv\Scripts\python.exe` nos comandos adicionais.

## Como utilizar

1. Selecione um gênero.
2. Informe um personagem e um lugar, se desejar.
3. Gere a história.
4. Observe a gramática, a sequência de derivações e a árvore.
5. Copie a história ou gere outra narrativa.

## Fundamentação teórica

Uma GLC pode ser representada por G = (V, Σ, P, S), em que V é o conjunto de não terminais, Σ é o conjunto de terminais, P é o conjunto de produções e S é o símbolo inicial.

A estrutura básica é:

```text
S → I C A R
I → Era uma vez P, que vivia em L.
P → um mago | uma princesa | um cavaleiro
L → um reino distante | uma floresta encantada | um castelo
C → Certo dia, Problema.
A → Diante disso, Acao.
R → No final, Final.
```

I representa a introdução; C, o conflito; A, a aventura; R, a resolução. Problema, Acao e Final possuem produções específicas de cada gênero. No código, os não terminais são delimitados por `<` e `>`.

O motor mantém uma fronteira de nós, encontra o primeiro não terminal da esquerda, sorteia uma produção e substitui o nó pelos símbolos da produção. A cada expansão registra a forma sentencial e os filhos na árvore. Quando não restam não terminais, concatena os terminais para obter a história. O limite padrão de 500 iterações protege contra expansões sem término. A personalização substitui as produções de personagem e lugar.

## Estrutura do projeto

```text
StoryGen/
├── main.py             # Servidor Flask e validação das entradas
├── gramatica.py        # Gramáticas dos quatro gêneros
├── gerador.py          # Motor de derivação e árvore
├── test_storygen.py    # Testes automatizados
├── requirements.txt    # Dependências
├── README.md           # Documentação
├── .gitignore          # Arquivos ignorados pelo Git
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## API

- `GET /`: interface web.
- `POST /gerar`: recebe JSON com `genero` e, opcionalmente, `personagem` e `lugar`. Retorna história, passos, árvore e gramática. Entradas inválidas recebem HTTP 400 nos casos tratados pelo servidor.

Exemplo de corpo JSON:

```json
{"genero":"fantasia","personagem":"um cavaleiro","lugar":"um castelo"}
```

## Testes

Após instalar as dependências, execute:

```bash
python -m unittest -v
```

Os testes verificam os quatro gêneros, a correspondência entre história, derivação e folhas da árvore, a personalização e as rotas HTTP.

## Solução de problemas

- `ModuleNotFoundError: No module named 'flask'`: instale as dependências no mesmo ambiente Python usado para executar o programa.
- Porta 5000 ocupada: encerre o processo que utiliza a porta ou execute `python -m flask --app main run --port 5001` e acesse `http://127.0.0.1:5001`.
- Arquivo `main.py` não encontrado: confirme que o terminal está na raiz do projeto.

## Uso de inteligência artificial

O código inicial e a documentação foram desenvolvidos com auxílio do ChatGPT. A geração das histórias não utiliza LLMs: é realizada por meio de regras de produção e escolhas aleatórias. O uso de IA no desenvolvimento deve ser explicado no vídeo de apresentação, conforme o enunciado da disciplina.

## Versão 2

O seletor de tamanho permite histórias curtas, médias e longas, com título e parágrafos. Cada gênero tem um enredo temático coerente; produções alternativas variam a narração. A API `/gerar` aceita o campo opcional `tamanho` (`curta`, `media`, `longa`). O motor de derivação continua o mesmo.
