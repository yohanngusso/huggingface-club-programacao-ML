# Comparativo de Modelos: GPT-2 Small vs. GPT-2 XL

Este repositório contém o código fonte desenvolvido para o seminário final do Clube de Algoritmos (2025). O projeto demonstra na prática o trade-off entre tamanho do modelo, latência (tempo de resposta) e qualidade de geração de texto em Inteligência Artificial.

## Sobre o Projeto

O objetivo deste experimento é comparar duas versões da família GPT-2 disponíveis na plataforma Hugging Face, ilustrando como a quantidade de parâmetros impacta diretamente o custo computacional e a capacidade cognitiva dos modelos.

Foram comparados os seguintes modelos:

### 1. GPT-2 Small
- **Parâmetros:** 124 Milhões (0.1B)
- **Camadas (Layers):** 12
- **Tamanho aproximado:** 500 MB
- **Características:** Alta velocidade, baixo consumo de memória, ideal para tarefas simples e dispositivos com recursos limitados.

### 2. GPT-2 XL (Extra Large)
- **Parâmetros:** 1.5 Bilhões (1.5B)
- **Camadas (Layers):** 48
- **Tamanho aproximado:** 6 GB
- **Características:** Alta coerência textual, maior capacidade de raciocínio e abstração, porém com alto custo computacional e latência elevada.

## Tecnologias Utilizadas

- **Linguagem:** Python 3
- **Bibliotecas:** Transformers (Hugging Face), PyTorch
- **Ambiente de Execução:** Google Colab / Jupyter Notebook

## Pré-requisitos

Para garantir que todas as dependências estejam na versão correta, este projeto utiliza um arquivo de requisitos.

1. Certifique-se de ter o Python instalado.
2. Instale as bibliotecas executando o seguinte comando no terminal:

```bash
pip install -r requirements.txt