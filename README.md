# Sistema de Cadastro de Alunos (C + Python)

Este projeto é um sistema de cadastro de alunos com backend em C e interface gráfica em Python (Tkinter). O objetivo é demonstrar integração entre linguagens, onde o C gerencia os dados e o Python serve apenas como interface visual.

## Funcionalidades
- Cadastro de alunos com Nome, NPI, NP2 e PIM
- Cálculo automático da média e status (Aprovado/Reprovado)
- Interface gráfica amigável (Tkinter)
- Backend em C responsável por ler e gravar os dados em `alunos.txt`
- Compartilhamento de dados entre C e Python via arquivo

## Como usar

### 1. Compilar o backend em C
```bash
gcc cadastro_aluno.c -o cadastro_aluno
```

### 2. Executar a interface Python
```bash
python3 interface_aluno.py
```

### 3. Usar o sistema
- Cadastre alunos pela interface gráfica.
- Os dados são salvos em `alunos.txt`.
- Você pode rodar o programa em C para visualizar ou manipular os mesmos dados pelo terminal:

```bash
./cadastro_aluno
```

## Estrutura dos arquivos
- `cadastro_aluno.c`: Backend em C, manipula o arquivo de alunos.
- `interface_aluno.py`: Interface gráfica em Python.
- `alunos.txt`: Arquivo de dados compartilhado.

## Requisitos
- Python 3 com Tkinter instalado
- GCC (para compilar o C)

## Observações
- O Python não faz cálculos, apenas envia e lê dados do arquivo.
- O C pode ser usado para processar, validar ou manipular os dados.

---

Projeto acadêmico para integração de linguagens e sistemas.
