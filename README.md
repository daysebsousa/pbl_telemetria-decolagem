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

## 🤖 Análise Assistida por IA

Com base nos dados analisados:

### Classificação dos dados:
- Temperaturas dentro da faixa segura
- Integridade estrutural preservada
- Energia suficiente para decolagem
- Pressão dos tanques em valor adequado
- Módulos críticos operando normalmente

### Possíveis riscos monitorados:
- Superaquecimento
- Falha estrutural
- Baixa autonomia energética
- Problemas em módulos críticos

---

## 🌍 Reflexão Crítica: Ética e Responsabilidade na Exploração Espacial

### Ética, Responsabilidade e Segurança Crítica

Sistemas de telemetria como este representam a materialização da responsabilidade ética na exploração espacial. Cada parâmetro verificado—temperatura, pressão, integridade estrutural—não é apenas um dado técnico, mas uma promessa de segurança. A lógica rigorosa de "Go/No-Go" reflete o compromisso fundamental com a vida humana: nenhuma ambição tecnológica justifica comprometer a segurança de quem se aventura além da Terra. A decisão automatizada de abortar a decolagem quando um critério falha exemplifica como a ética deve ser codificada nos sistemas críticos.

### Impacto Social e Confiabilidade

A exploração espacial responsável depende de sistemas confiáveis que democratizem o acesso e minimizem riscos. Tecnologias de monitoramento de telemetria beneficiam não apenas decolagens, mas também aplicações terrestres: satélites que monitoram crises climáticas, comunicações em áreas remotas, pesquisa médica. A qualidade e transparência desses sistemas determinam se o impacto será amplamente benéfico ou concentrado nas elites. Investir em análises precisas de telemetria significa investir em segurança coletiva e benefícios compartilhados.

### Sustentabilidade Energética e Tecnológica

Este projeto demonstra como a sustentabilidade tecnológica começa com eficiência. O monitoramento de autonomia energética pós-lançamento exemplifica a necessidade de otimizar recursos em vez de desperdiçá-los. Da mesma forma, reutilizar dados de telemetria para melhorias contínuas, desenvolver algoritmos mais eficientes e minimizar falhas reduz desperdício tecnológico. Para exploração espacial genuinamente sustentável, cada missão deve priorizar economia de energia, reutilização de componentes e compartilhamento de dados entre agências—transformando o espaço numa fronteira responsável.

