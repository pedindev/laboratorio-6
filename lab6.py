import re
from transformers import AutoTokenizer
from fpdf import FPDF

# Corpus inicial
vocab = {
    'l o w </w>': 5,
    'l o w e r </w>': 2,
    'n e w e s t </w>': 6,
    'w i d e s t </w>': 3
}

def get_stats(vocab):
    # Conta a frequencia de pares adjacentes
    pairs = {}
    for word, freq in vocab.items():
        symbols = word.split()
        for i in range(len(symbols) - 1):
            pair = (symbols[i], symbols[i+1])
            pairs[pair] = pairs.get(pair, 0) + freq
    return pairs

def merge_vocab(pair, v_in):
    # Funde o par mais frequente no vocabulario
    v_out = {}
    bigram = re.escape(' '.join(pair))
    p = re.compile(r'(?<!\S)' + bigram + r'(?!\S)')
    for word in v_in:
        w_out = p.sub(''.join(pair), word)
        v_out[w_out] = v_in[word]
    return v_out

# Lista para guardar os textos que irao para o PDF
linhas_pdf = []

linhas_pdf.append("Laboratorio 6 - Tokenizador BPE e WordPiece")
linhas_pdf.append("-" * 50)

# Loop BPE (5 iteracoes)
linhas_pdf.append("Treinamento BPE (5 Iteracoes):")
for i in range(5):
    pairs = get_stats(vocab)
    if not pairs:
        break
    best = max(pairs, key=pairs.get)
    vocab = merge_vocab(best, vocab)
    
    linhas_pdf.append(f"Iteracao {i+1} | Par fundido: {best} (Freq: {pairs[best]})")
    linhas_pdf.append(f"Vocab: {vocab}")
    linhas_pdf.append("")

# Teste WordPiece
linhas_pdf.append("-" * 50)
linhas_pdf.append("Teste WordPiece (BERT):")
tokenizer = AutoTokenizer.from_pretrained("bert-base-multilingual-cased")
frase = "Os hiper-parâmetros do transformer são inconstitucionalmente difíceis de ajustar."
tokens = tokenizer.tokenize(frase)

linhas_pdf.append(f"Frase original: {frase}")
linhas_pdf.append(f"Tokens gerados: {tokens}")

# Mostra no terminal
for linha in linhas_pdf:
    print(linha)

# Gera o arquivo PDF
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=10)

for linha in linhas_pdf:
    # Tratamento simples para evitar erros de encoding no FPDF basico
    texto_tratado = linha.encode('latin-1', 'replace').decode('latin-1')
    pdf.multi_cell(0, 8, txt=texto_tratado)

pdf.output("relatorio_lab6.pdf")
print("\nArquivo 'relatorio_lab6.pdf' gerado com sucesso!")