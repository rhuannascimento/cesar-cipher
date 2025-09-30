# Cifra de César - Exercício de Segurança em Sistemas de Computação

Este repositório contém a implementação de um exercício da disciplina **Segurança em Sistemas de Computação** da UFJF.

## Enunciado

### 1) Exercício com Cifra de César
Implementar um algoritmo da cifra de César, em qualquer linguagem. O deslocamento (chave k) pode variar de 1 a N. Pode contemplar somente a encriptação (a decriptação não é obrigatória).

### 2) Criptoanálise por Frequência de Letras
Implementar uma criptoanálise com relação à ocorrência de letras do exercício anterior.

## Implementação

### Arquivos
- `cesar.py`: Implementação principal com a cifra de César e análise de frequências
- `reference.txt`: Texto de referência em inglês (trecho de "Alice no País das Maravilhas") para análise de frequências
- `README.md`: Este arquivo de documentação

### Abordagem Utilizada

#### 1. Cifra de César
A implementação da cifra de César foi feita com as seguintes características:
- **Função `cesar_cipher(text, shift)`**: Realiza o deslocamento de caracteres
- Preserva a capitalização original das letras
- Mantém caracteres não alfabéticos inalterados
- Utiliza aritmética modular para "envolver" o alfabeto (Z + 1 = A)

#### 2. Criptoanálise por Frequência
A quebra da cifra utiliza análise estatística baseada na frequência de letras:

**Metodologia:**
1. **Cálculo de frequências**: Para cada possível chave (1-25), decripta o texto e calcula a frequência de cada letra
2. **Texto de referência**: Utiliza um texto em inglês para estabelecer as frequências esperadas das letras
3. **Teste qui-quadrado**: Compara as frequências observadas com as esperadas usando a distância qui-quadrado

4. **Seleção da melhor chave**: A chave que resulta no menor valor de qui-quadrado é considerada a mais provável

### Como Executar

```bash
python cesar.py
```
