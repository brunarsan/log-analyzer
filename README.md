# Log Analyzer

Script em Python para leitura e análise de arquivos de log, simulando uma rotina
de monitoramento de sistemas atividade que faço no dia a dia como Helpdesk
Analyst / IT Support.

## O que o script faz

- Lê um arquivo de log linha por linha
- Identifica o nível de cada evento (INFO, WARNING, ERROR, CRITICAL)
- Conta quantas ocorrências existem de cada nível
- Lista todos os eventos de ERROR e CRITICAL, com data, hora e mensagem
- Gera um resumo final no terminal

## Por que fiz esse projeto

No meu trabalho atual, uma das minhas responsabilidades é o monitoramento e
verificação de logs do sistema para garantir estabilidade e segurança
operacional. Esse script é uma versão simplificada e automatizada dessa
análise, que hoje faço manualmente e é também meu primeiro passo estudando
Python aplicado a problemas reais do meu trabalho.

## Como rodar

bash
python log_analyzer.py


O script já vem com um arquivo de exemplo (sample_log.txt) para teste.
Para analisar outro arquivo, basta trocar o valor da variável
NOME_ARQUIVO_LOG no início do log_analyzer.py.

## Exemplo de saída


==================================================
RESUMO DA ANÁLISE DE LOG
==================================================
Total de eventos lidos: 15

Ocorrências por nível:
  INFO       7
  WARNING    3
  ERROR      4
  CRITICAL   1

Eventos de ERROR / CRITICAL encontrados:
  [2026-07-01 08:22:09] ERROR: Falha ao conectar com banco de dados SQL
  ...
==================================================


## Próximos passos

- Exportar o resumo para um arquivo .csv
- Adicionar filtro por intervalo de datas
- Ler logs diretamente de múltiplos arquivos de uma pasta

## Tecnologias utilizadas

Python 3 · Expressões regulares (re) · collections.Counter