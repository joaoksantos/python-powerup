# Automação de Cadastro de Produtos

## Descrição
Script de automação para cadastrar produtos em massa em um sistema web de gestão de estoque.

## Requisitos
- Python 3.x
- PyAutoGUI
- Pandas

## Instalação
```bash
pip install pyautogui pandas
```

## Arquivos
- **codigo.py**: Script principal de automação
- **auxiliar.py**: Script auxiliar para obter coordenadas de clique
- **produtos.csv**: Base de dados com os produtos a cadastrar

## Como usar
1. Edite o arquivo `codigo.py` com suas credenciais de login
2. Configure o arquivo `produtos.csv` com os dados dos produtos
3. Execute o script: `python codigo.py`

## Estrutura do CSV
O arquivo `produtos.csv` deve conter as colunas:
- `codigo`: Código do produto
- `marca`: Marca do produto
- `tipo`: Tipo de produto
- `categoria`: Categoria do produto
- `preco_unitario`: Preço unitário
- `custo`: Custo do produto
- `obs`: Observações (opcional)

## Nota
O script usa automação de mouse e teclado, portanto evite movimentar o mouse durante a execução.
