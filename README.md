# Laboratório 6: Tokenizador BPE e WordPiece
Pedro Augusto da Silva Figueiredo

## Descrição
Implementação do algoritmo Byte Pair Encoding (BPE) do zero para otimização de vocabulário e teste prático com o tokenizador WordPiece.
*Citação de Integridade Acadêmica: O uso da biblioteca `re` e das expressões regulares (lookaround) foi gerado com auxílio de IA e revisado por Pedro Augusto para garantir a substituição correta de strings na fusão.*

Partes geradas/complementadas com IA, revisadas por Pedro Augusto.
### 1. Motor BPE (Contagem e Fusão)
- **Frequências:** A função `get_stats` calcula a ocorrência absoluta de todos os pares adjacentes no corpus.
- **Merge:** A função `merge_vocab` usa Regex para unir exclusivamente os pares isolados mais frequentes.
- **Treinamento:** O laço de repetição (5 iterações) atualiza o vocabulário até formar morfemas úteis, como o token `est</w>`.

### 2. Integração WordPiece (BERT)
- Utiliza o `bert-base-multilingual-cased` da biblioteca Transformers.
- Segmenta a frase de teste, evidenciando o particionamento morfológico em produção.

### Análise Teórica: OOV e o Prefixo `##`
Os sinais `##` indicam que o subword é a continuação de uma palavra (um sufixo ou radical), não o início de uma nova. Essa técnica resolve o problema de palavras fora do vocabulário (*Out of Vocabulary* - OOV). Em vez de descartar uma palavra inédita usando o token de erro `<UNK>`, o modelo a fragmenta em pedaços conhecidos, mantendo o processamento semântico intacto.

## Dependências
```bash
pip install transformers fpdf
