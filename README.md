# 🚚 Problema do Caixeiro Viajante - Algoritmo 2-Opt

Uma aplicação web interativa desenvolvida em Streamlit para resolver o Problema do Caixeiro Viajante (PCV) usando o algoritmo de otimização 2-Opt.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📋 Sobre o Projeto

O **Problema do Caixeiro Viajante** é um dos problemas clássicos da ciência da computação e otimização combinatória. Esta aplicação oferece uma interface visual intuitiva para:

- 🎯 **Resolver instâncias do PCV** com 4 a 20 cidades
- 📊 **Visualizar rotas** inicial e otimizada lado a lado
- 📈 **Comparar resultados** com métricas de performance
- 🔍 **Entender o algoritmo** 2-Opt através de explicações interativas

## ✨ Funcionalidades

### 🎮 Interface Interativa
- **Configuração flexível** do número de cidades (4-20)
- **Seed para reprodutibilidade** dos experimentos
- **Geração automática** de problemas aleatórios
- **Visualização em tempo real** dos resultados

### 📊 Métricas e Análises
- **Estatísticas do problema**: número de rotas possíveis, distância média
- **Resultados da otimização**: custos inicial/otimizado, percentual de melhoria
- **Sequências detalhadas**: rotas completas de visitação
- **Estimativa de tempo** de execução

### 🎨 Design Responsivo
- **Layout horizontal otimizado** para melhor visualização
- **Containers estilizados** com hover effects
- **Cores semânticas** para diferentes tipos de informação
- **Interface limpa** sem necessidade de scroll

## 🚀 Como Executar

### Pré-requisitos
```bash
Python 3.8+
pip (gerenciador de pacotes Python)
```

### Instalação
1. **Clone ou baixe** os arquivos do projeto
2. **Instale as dependências**:
```bash
pip install streamlit numpy matplotlib
```

### Execução
```bash
streamlit run app_pcv.py
```

A aplicação será aberta automaticamente no seu navegador em `http://localhost:8501`

## 🎯 Como Usar

### 1. **Configuração**
- Ajuste o **número de cidades** no slider (4-20)
- Defina uma **seed** para reproduzir resultados
- Use **"Gerar Novo Problema"** para criar novas instâncias

### 2. **Execução**
- Clique em **"🚀 RESOLVER PROBLEMA DO CAIXEIRO VIAJANTE"**
- Aguarde o processamento do algoritmo 2-Opt
- Visualize os resultados automaticamente

### 3. **Análise**
- Compare as **rotas inicial e otimizada** nos gráficos
- Verifique as **métricas de melhoria** obtidas
- Analise as **sequências de visitação** detalhadas

## 🧠 Sobre o Algoritmo 2-Opt

### Como Funciona
1. **Início**: Começa com uma rota inicial aleatória
2. **Busca Local**: Testa trocas de segmentos da rota
3. **Seleção**: Mantém apenas melhorias que reduzem o custo
4. **Iteração**: Repete até não encontrar mais melhorias

### Vantagens
- ✅ **Rápido e eficiente** para problemas de tamanho médio
- ✅ **Sempre melhora** a solução inicial
- ✅ **Simples de implementar** e entender
- ✅ **Boa qualidade** de soluções na prática

### Limitações
- ⚠️ **Ótimo local**: pode não encontrar a melhor solução global
- ⚠️ **Dependente da rota inicial**: diferentes pontos de partida podem gerar resultados diferentes

## 📊 Complexidade

- **Tempo**: O(n²) por iteração
- **Espaço**: O(n) para armazenar a rota
- **Convergência**: Geralmente rápida (poucos segundos para até 15 cidades)

## 🛠️ Tecnologias Utilizadas

- **[Streamlit](https://streamlit.io/)**: Framework para aplicações web em Python
- **[NumPy](https://numpy.org/)**: Computação numérica e arrays
- **[Matplotlib](https://matplotlib.org/)**: Visualização de gráficos
- **[Python](https://python.org/)**: Linguagem de programação

## 📁 Estrutura do Projeto

```
Seminario/
├── app_pcv.py          # Aplicação principal
├── README.md           # Este arquivo
└── requirements.txt    # Dependências (opcional)
```

## 🎓 Aplicações Educacionais

Esta ferramenta é ideal para:

- **Estudantes** de Ciência da Computação e Engenharia
- **Professores** de Algoritmos e Otimização
- **Pesquisadores** em Otimização Combinatória
- **Profissionais** interessados em logística e roteamento

## 📈 Exemplos de Uso

### Problema Pequeno (8 cidades)
- **Rotas possíveis**: ~2.500
- **Tempo de execução**: < 1 segundo
- **Melhoria típica**: 10-25%

### Problema Médio (15 cidades)
- **Rotas possíveis**: ~43 bilhões
- **Tempo de execução**: 1-5 segundos
- **Melhoria típica**: 15-35%

## 🤝 Contribuições

Contribuições são bem-vindas! Algumas ideias para melhorias:

- 🔄 **Outros algoritmos**: Implementar Simulated Annealing, Genetic Algorithm
- 📊 **Mais métricas**: Tempo de execução, número de iterações
- 🎨 **Visualizações**: Animação do processo de otimização
- 📱 **Responsividade**: Melhor suporte para dispositivos móveis

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 👨‍💻 Autor

Desenvolvido como ferramenta educacional para demonstração do algoritmo 2-Opt aplicado ao Problema do Caixeiro Viajante.

---

**🎯 Experimente diferentes configurações e descubra como o algoritmo 2-Opt pode otimizar rotas de forma eficiente!**