# 🚀 Análise de Telemetria para Decolagem

## Sobre o Projeto

Este projeto simula um sistema de verificação de segurança para a decolagem de uma nave, utilizando dados de telemetria para tomar uma decisão de "Go/No-Go". O algoritmo principal, implementado em Python, avalia múltiplos parâmetros críticos para garantir que todas as condições estejam dentro dos limites seguros antes de autorizar o lançamento.

Além da verificação de segurança, o sistema realiza uma análise da autonomia energética, calculando a energia restante após a decolagem.

## Funcionalidades

-   **Verificação de Segurança (Go/No-Go):** Analisa os dados dos sensores e módulos para aprovar ou abortar a decolagem.
-   **Análise de Autonomia Energética:** Calcula a energia disponível, as perdas estimadas e a autonomia restante pós-lançamento.
-   **Relatório Detalhado:** Em caso de falha, o sistema informa exatamente quais critérios não foram atendidos.

## Tecnologias Utilizadas

-   **Python:** Linguagem principal para a lógica do simulador.
-   **Jupyter Notebook:** Utilizado para a análise exploratória e documentação do processo.

## Regras de Verificação

Para que a decolagem seja autorizada, todos os seguintes critérios devem ser atendidos:

| Parâmetro                 | Condição de Sucesso                               |
| ------------------------- | ------------------------------------------------- |
| **Temperatura Interna**   | Entre 18°C e 30°C                                 |
| **Temperatura Externa**   | Entre -20°C e 45°C                                |
| **Integridade Estrutural**| Deve ser igual a `1` (OK)                         |
| **Nível de Energia**      | Mínimo de 70%                                     |
| **Pressão dos Tanques**   | Entre 50 psi e 120 psi                            |
| **Status dos Módulos**    | Todos devem reportar "OK"                         |

## 🚀 Como Executar

### Pré-requisitos

-   Python 3 instalado no sistema.

### Execução

1.  Clone ou faça o download deste repositório.
2.  Abra um terminal na pasta raiz do projeto.
3.  Execute o script principal com o seguinte comando:

    ```bash
    python src/main.py
    ```

4.  Para garantir a exibição correta de caracteres especiais (como `°C`) no terminal do Windows, você pode usar:
    ```bash
    python -X utf8 src/main.py
    ```

## 📊 Resultados da Simulação

O script `main.py` está configurado para simular diferentes cenários. Abaixo estão os resultados para um cenário de sucesso e um de falha.

### Cenário Aprovado (Pronto para Decolar)

![Resultado aprovado](assets/resultado_ok.png)

### Cenário com Falha (Decolagem Abortada)

![Resultado com falha](assets/resultado_falha.png)

## Pseudocódigo do algoritmo

```bash
INÍCIO

Receber temperatura_interna
Receber temperatura_externa
Receber integridade_estrutural
Receber nivel_energia
Receber pressao_tanques
Receber status_navegacao
Receber status_comunicacao
Receber status_propulsao
Receber status_refrigeracao

Se temperatura_interna < 18 ou temperatura_interna > 30
    Exibir "DECOLAGEM ABORTADA"
Senão se temperatura_externa < -20 ou temperatura_externa > 45
    Exibir "DECOLAGEM ABORTADA"
Senão se integridade_estrutural != 1
    Exibir "DECOLAGEM ABORTADA"
Senão se nivel_energia < 70
    Exibir "DECOLAGEM ABORTADA"
Senão se pressao_tanques < 50 ou pressao_tanques > 120
    Exibir "DECOLAGEM ABORTADA"
Senão se status_navegacao != "OK"
    Exibir "DECOLAGEM ABORTADA"
Senão se status_comunicacao != "OK"
    Exibir "DECOLAGEM ABORTADA"
Senão se status_propulsao != "OK"
    Exibir "DECOLAGEM ABORTADA"
Senão se status_refrigeracao != "OK"
    Exibir "DECOLAGEM ABORTADA"
Senão
    Exibir "PRONTO PARA DECOLAR"

FIM
```

## Lógica em fluxograma

```bash
Início
  ↓
Ler dados da telemetria
  ↓
Temperatura interna está segura?
  ├─ Não → Abortar
  └─ Sim
       ↓
Temperatura externa está segura?
  ├─ Não → Abortar
  └─ Sim
       ↓
Integridade estrutural = 1?
  ├─ Não → Abortar
  └─ Sim
       ↓
Energia >= 70%?
  ├─ Não → Abortar
  └─ Sim
       ↓
Pressão dos tanques está segura?
  ├─ Não → Abortar
  └─ Sim
       ↓
Todos os módulos estão OK?
  ├─ Não → Abortar
  └─ Sim
       ↓
Pronto para decolar
```
