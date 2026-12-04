# Colete dados de mídia social automaticamente

O MediaCrawler coleta automaticamente postagens e comentários de usuários em plataformas populares de mídia social chinesa por meio de web scraping. Esta ferramenta baseada em Python oferece uma infraestrutura abrangente de rastreamento de dados para análise de conteúdo e processos de coleta de dados.

- ★ 72.186
- Python
- GitHub Trending · 2026-06-26

## Atualizações

- **4 de dezembro de 2026:** Estrelas 69,437 → 72,186, repositório arquivado, desenvolvimento encerrado.
- **1 de novembro de 2026:** Estrelas 65,953 → 69,437.
- **29 de setembro de 2026:** Estrelas 62,789 → 65,953.
- **18 de agosto de 2026:** Estrelas 59,631 → 62,789.

## O que você ganha

- Extraindo postagens e comentários de plataformas populares
- Login fácil com automação do navegador
- Suporta gravação em vários formatos de dados

## Instalação

**Instalando dependências**

```
# 进入项目目录
cd MediaCrawler

# 使用 uv sync 命令来保证 python 版本和相关依赖包的一致性
uv sync
```

**Instalação do driver do scanner**

```
# 仅在标准 Playwright 模式下需要安装浏览器驱动
uv run playwright install
```

## Execução

**Iniciar extração de dados**

```
# 在 config/base_config.py 查看配置项目功能，写的有中文注释

# 从配置文件中读取关键词搜索相关的帖子并爬取帖子信息与评论
uv run main.py --platform xhs --lt qrcode --type search

# 从配置文件中读取指定的帖子ID列表获取指定帖子的信息与评论信息
uv run main.py --platform xhs --lt qrcode --type detail

# 打开对应APP扫二维码登录

# 其他平台爬虫使用示例，执行下面的命令查看
uv run main.py --help
```

## Se você não programa

Cole isto no seu agente (Claude Code · Codex · Antigravity)

Quero extrair dados de uma plataforma de mídia social especificada usando a ferramenta MediaCrawler. Deixe-me verificar as configurações no arquivo config/base_config.py e explicar passo a passo como devo configurar o comando uv run main.py para coletar informações de postagem e comentários fazendo pesquisa por palavra-chave para a plataforma xhs.

Repositório: https://github.com/NanmiCoder/MediaCrawler. Baseie-se nas instruções oficiais no arquivo README deste repositório para a instalação e execução.

Antes de começar, verifique em qual sistema operacional estamos e se as ferramentas necessárias (ex: Python, Node.js, Git, Docker) estão instaladas. Instale as que faltarem passo a passo de acordo com este sistema.

Crie uma pasta nova e vazia para trabalhar. Não toque em arquivos fora desta pasta e não exclua nada. Antes de executar cada comando, diga o que você vai fazer em uma frase.

Diga-me o que devo ver na tela ao final de cada etapa. Se ocorrer um erro, colarei a mensagem de erro para você exatamente como ela é, e vamos corrigi-la juntos.

## Termos relacionados do glossário

- [Scraping](https://trescout.com/pt/dictionary/scraping/)
- [Web Scraping](https://trescout.com/pt/dictionary/web-scraping/)
- [Artificial Intelligence](https://trescout.com/pt/dictionary/artificial-intelligence/)

- **Para quem é:** É adequado para pesquisadores e analistas de dados que desejam coletar dados de plataformas de mídia social.

## Links

- [Repositório no GitHub →](https://github.com/NanmiCoder/MediaCrawler)
- [Ler em turco →](https://trescout.com/discover/mediacrawler/)

A TreScout não desenvolveu esta ferramenta · nós a encontramos nas tendências do GitHub e a apresentamos. Esta página descreve o repositório em 2026-06-26: A contagem de estrelas e o nosso texto são daquele dia, o repositório pode ter mudado desde então. Consulte o link do repositório para ver o estado atual. O texto de apresentação foi preparado com IA a partir da própria documentação do repositório e esta página foi **traduzida automaticamente** do original em turco · a versão turca é a que vale.

---
Fonte: TreScout Descobrir · https://trescout.com/pt/discover/mediacrawler/
