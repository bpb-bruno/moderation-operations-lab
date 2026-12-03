# Moderation Operations Lab

Um projeto analítico simulado para operações de moderação de conteúdo, que combina um dashboard escuro interativo, conjuntos de dados prontos para Power BI, KPIs operacionais, métricas de qualidade, monitoramento de risco e governança de taxonomia.

> **Projeto de portfólio — todos os números são simulados.** Este repositório não contém conteúdo real de moderação, dados pessoais nem informação proprietária de empresa.

![Status](https://img.shields.io/badge/status-estudo%20de%20caso%20de%20portfolio-blue)
![Foco](https://img.shields.io/badge/foco-analise%20de%20moderacao%20%7C%20risco%20%7C%20governanca-green)
![Tecnologias](https://img.shields.io/badge/tecnologias-power%20bi%20%7C%20dax%20%7C%20javascript%20%7C%20csv-orange)
[![Dados](https://img.shields.io/badge/dados-sinteticos%20%7C%20seguros%20para%20privacidade-purple)](#dados-e-privacidade)

Versão em inglês: [English](README.md)

## Por que este projeto existe

Moderação de conteúdo não é apenas um problema de classificação. É também um sistema operacional que precisa equilibrar vazão, custo, concordância entre revisores, capacidade de escalonamento, risco de política e qualidade da taxonomia.

Este projeto demonstra como transformar essas dimensões em um fluxo analítico explicável e reutilizável, adequado a portfólios orientados a BI, engenharia de IA e governança.

![Dashboard de visão geral das operações](screens/1_Operations_Overview.jpg)

## Principais capacidades

- Visão geral das operações com volume de decisões, taxa de escalonamento, tempo de tratamento e taxa de violação de SLA.
- Análise de vazão e de custo por categoria.
- Monitoramento de qualidade com concordância observada, kappa de Cohen, alfa de Krippendorff e sobrescritas de QA.
- Monitoramento de conteúdo sensível e risco, incluindo casos graves não detectados e erro ponderado por severidade.
- Diagnóstico de taxonomia usando pureza de cluster e análise de clusters ambíguos.
- Dashboard interativo e responsivo, construído com HTML, CSS e JavaScript puros.
- Conjuntos de dados CSV preparados para importação no Power BI.
- Medidas DAX para KPIs de moderação de conteúdo sensível.
- Exemplos anonimizados de sobrescrita que nunca exibem o conteúdo moderado.

## Estrutura do repositório

```text
.
├── README.md
├── README.pt-BR.md
├── LICENSE
├── .gitignore
├── dashboard/
│   ├── README.md
│   ├── package.json
│   ├── server.js
│   └── public/
│       ├── index.html
│       └── routes.json
├── data/
│   ├── README.txt
│   └── bi_csv/
│       ├── Overview_KPIs.csv
│       ├── Weekly_Throughput.csv
│       ├── Escalation_Category.csv
│       ├── Pressure_Points.csv
│       ├── Cost_KPIs.csv
│       ├── Handling_Time.csv
│       ├── Efficiency_Frontier.csv
│       ├── Quality_KPIs.csv
│       ├── Agreement_Category.csv
│       ├── Risk_KPIs.csv
│       ├── Missed_Severe_Weekly.csv
│       ├── Override_Log.csv
│       ├── Taxonomy_KPIs.csv
│       ├── Cluster_Purity.csv
│       ├── Ambiguous_Clusters.csv
│       ├── Taxonomy_Changes.csv
│       └── Data_Dictionary.csv
├── docs/
│   ├── PROJECT_ARCHITECTURE.md
│   ├── POWER_BI_IMPORT.md
│   ├── DATA_MODEL_CONTRACT.md
│   ├── TODO.md
│   └── TODO_original_pt-BR.md
├── powerbi/
│   ├── README.md
│   └── dax/
│       └── Sensitive_Content_Moderation_Measures.dax
└── tools/
    ├── build_bi_workbook.py
    └── requirements.txt
```

## Executar o dashboard localmente

O dashboard não possui dependências externas de execução.

```bash
cd dashboard
npm start
```

Depois abra `http://localhost:3000` no navegador.

Alternativamente:

```bash
node dashboard/server.js
```

O dashboard contém cinco seções:

1. Visão geral das operações
2. Vazão e custo
3. Qualidade e concordância
4. Conteúdo sensível e risco
5. Lacunas de taxonomia

A interface escura segue uma linguagem visual de sala de controle: fundo grafite, painéis analíticos pretos, cartões de KPI claros, navegação roxa e cores de severidade para comunicar risco.

![Dashboard de vazão e custo](screens/2_Throughput_and_Cost.jpg)

## Usar os conjuntos de dados no Power BI

1. Baixe ou clone o repositório.
2. Abra o Power BI Desktop.
3. Escolha **Obter dados > Texto/CSV**.
4. Importe os CSVs de `data/bi_csv/`.
5. Leia `Data_Dictionary.csv` antes de construir visuais.
6. Use `docs/POWER_BI_IMPORT.md` para as páginas de relatório e relacionamentos recomendados.
7. Use o arquivo DAX em `powerbi/dax/` depois de criar ou mapear a tabela transacional de moderação.

Os arquivos CSV atuais estão separados intencionalmente por assunto analítico. Eles representam os dados simulados do dashboard e não substituem uma tabela fato de produção.

## DAX para moderação de conteúdo sensível

O repositório inclui medidas reutilizáveis em:

```text
powerbi/dax/Sensitive_Content_Moderation_Measures.dax
```

As medidas pressupõem uma tabela transacional chamada `ModerationDecisions`, com campos como `DecisionID`, `DecisionDate`, `Severity`, `ExpectedDecision`, `FinalDecision`, `IsEscalated`, `IsOverride` e `HandlingSeconds`. Renomeie a tabela ou as colunas no DAX caso o seu modelo no Power BI use nomes diferentes.

A medida principal é a **Taxa de Conteúdo Grave Não Detectado**:

```text
casos graves não detectados / casos de conteúdo sensível
```

onde conteúdo sensível significa severidade `High` ou `Critical`, e um caso não detectado é uma violação esperada que foi finalizada como `No Violation`.

![Dashboard de lacunas de taxonomia](screens/4_Taxonomy_Gaps.jpg)

## Dados e privacidade

Todos os valores são simulados para fins de portfólio. O projeto não expõe o conteúdo dos itens moderados. Os exemplos de sobrescrita contêm apenas identificadores sintéticos, hashes abreviados e rótulos.

Não conecte esta demonstração diretamente a dados de moderação de produção sem adicionar controles de acesso, segurança em nível de linha, regras de retenção, revisão de privacidade, registro de auditoria e um processo documentado de classificação de dados.

## Reprodutibilidade

`tools/build_bi_workbook.py` é mantido como gerador reproduzível da versão em pasta de trabalho dos dados simulados. O pacote de CSVs é a entrada recomendada para o Power BI, porque é simples, portátil e fácil de inspecionar no controle de versão.

## Apresentação sugerida no GitHub

- Adicione uma captura de tela do dashboard em `assets/` e referencie-a no topo deste README.
- Adicione um GIF curto ou uma gravação de tela apenas se demonstrar a navegação por abas ou a filtragem.
- Mantenha a descrição do conjunto de dados visível, para que os leitores não confundam números sintéticos com resultados operacionais reais.
- Fixe o repositório no perfil se este projeto fizer parte do seu portfólio de dados para IA e governança.

## Licença

Este projeto é distribuído sob a Licença MIT. Consulte `LICENSE`.

## Autor

Bruno P. Brito

Profissional generalista de dados com foco em engenharia analítica, governança de dados, Power BI, modelagem semântica, qualidade de dados e soluções de apoio à decisão.
