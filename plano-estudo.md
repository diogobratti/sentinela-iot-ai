2. Cronograma completo: do Python ao especialista em aplicações
Etapa 1 — Python para desenvolvedores
Semanas 1–3
Fundamentos

Objetivo: deixar de pensar em PHP e começar a desenvolver naturalmente em Python.

Não precisa gastar muito tempo aprendendo lógica de programação novamente. Concentre-se nas particularidades da linguagem.
Conteúdo	O que estudar
Fundamentos	Tipos, variáveis, operadores, condicionais e loops
Estruturas	Listas, tuplas, dicionários e conjuntos
Funções	Parâmetros, retorno, lambdas e decorators
Orientação a objetos	Classes, herança, composição e dataclasses
Recursos avançados	Iteradores, generators e context managers
Exceções	Tratamento de erros e criação de exceções
Tipagem	Type hints, Protocol e Pydantic
Assíncrono	Async/await, asyncio e concorrência
Arquitetura	Módulos, pacotes e organização de projetos

Ferramentas que deverá conhecer:
- Python e ambientes virtuais (venv).
- pip ou uv para gerenciamento de dependências.
- VS Code ou PyCharm.
- Git e GitHub.
- Jupyter Notebook.
- pytest para testes automatizados.
- Ruff para qualidade e padronização de código.
Exercício prático: desenvolver uma API CRUD de gerenciamento de dispositivos utilizando Python, FastAPI e PostgreSQL.

Aproveite para comparar com o que você já conhece de Laravel.

Alura: Python: Inteligência Artificial Aplicada. É uma boa revisão inicial, com Python, Pandas e integração com APIs de IA. São 12 horas de conteúdo. 
Alura+1


Material complementar: Tutorial oficial do Python. 
Python 3.15.2 documentation

Etapa 2 — Matemática, estatística e ciência de dados
Semanas 4–7
Data Science

Aqui começa uma das partes mais importantes da formação.

Para trabalhar com IA de verdade, você precisa entender os dados antes de utilizar os modelos.
Conteúdo	O que estudar
NumPy	Arrays, matrizes e operações vetorizadas
Pandas	DataFrames, filtros, agrupamentos e transformação
Visualização	Matplotlib e Seaborn
Estatística	Média, mediana, variância e desvio padrão
Probabilidade	Distribuições, eventos e probabilidade condicional
Matemática	Vetores, matrizes, álgebra linear e derivadas
Dados	Limpeza, normalização e tratamento de valores ausentes
Séries temporais	Sazonalidade, tendências e autocorrelação
Bancos	SQL + Python + integração com Oracle/MySQL

Dedique especial atenção à matemática aplicada:
- Álgebra linear: fundamental para embeddings e redes neurais.
- Probabilidade: importante para modelos estatísticos.
- Derivadas e gradientes: necessários para entender o treinamento de redes neurais.
- Estatística: necessária para avaliar a qualidade dos modelos.
Exercício prático: criar um projeto Python que leia dados de um banco SQL, faça limpeza e análise estatística e produza relatórios gráficos.

Alura: Formação Python para Data Science. A formação apresenta 64 horas distribuídas em oito cursos. 
Alura

Etapa 3 — Machine Learning
Semanas 8–13
IA clássica

Esta etapa é essencial. Recomendo não pular direto para ChatGPT, agentes ou modelos generativos.

Você precisa entender como computadores aprendem a partir de dados.

3.1. Fundamentos
- O que é Inteligência Artificial.
- O que é Machine Learning.
- Aprendizado supervisionado.
- Aprendizado não supervisionado.
- Aprendizado por reforço: conceitos e aplicações.
- Treinamento, validação e teste.
- Overfitting e underfitting.
- Feature engineering.
- Data leakage.
3.2. Algoritmos
Algoritmo	Aplicação
Regressão Linear	Previsão de valores
Regressão Logística	Classificação
Decision Tree	Árvores de decisão
Random Forest	Classificação e previsão
SVM	Classificação
K-Means	Agrupamento
DBSCAN	Agrupamentos por densidade
Isolation Forest	Detecção de anomalias
Gradient Boosting	Modelos preditivos

3.3. Avaliação dos modelos
- Accuracy.
- Precision.
- Recall.
- F1-score.
- Matriz de confusão.
- ROC-AUC.
- MAE, MSE e RMSE.
- Cross-validation.
- Ajuste de hiperparâmetros.
Bibliotecas: Scikit-learn, NumPy, Pandas e Matplotlib.

Exercício prático: construir um sistema que identifique padrões anormais em dados históricos de temperatura, umidade e consumo de energia.

Alura: Formação Machine Learning na Prática. A formação atual possui 44 horas e cobre classificação, regressão, clusterização, NLP e desenvolvimento de aplicações interativas. 
Alura


Complemento: Documentação oficial Scikit-learn. 
scikit-learn 1.9.1 documentation

Etapa 4 — Deep Learning, redes neurais e NLP
Semanas 14–17
IA avançada

Agora você vai estudar como funcionam os modelos que estão por trás de muitas aplicações modernas de IA.

4.1. Redes neurais
- Neurônios artificiais.
- Pesos e bias.
- Funções de ativação.
- Camadas de entrada, ocultas e saída.
- Forward propagation.
- Backpropagation.
- Gradient Descent.
- Loss functions.
- Otimizadores.
- Regularização.
4.2. Deep Learning
- Redes neurais profundas.
- CNN — redes convolucionais.
- RNN.
- LSTM.
- Redes para séries temporais.
- Treinamento com GPU.
- Transfer Learning.
4.3. Processamento de Linguagem Natural (NLP)
- Tokenização.
- Normalização de textos.
- Stemming e lemmatization.
- Bag of Words.
- TF-IDF.
- N-grams.
- Classificação textual.
- Extração de entidades.
- Análise de sentimentos.
- Similaridade semântica.
Biblioteca principal: PyTorch.

Exercício: desenvolver um classificador de mensagens que identifique categorias de incidentes a partir de descrições textuais.

Material oficial: PyTorch — Learn the Basics. 
PyTorch Tutorials 2.14.0+cu130 documentation+1

Etapa 5 — IA Generativa, LLMs, RAG e agentes
Semanas 18–21
IA generativa

Esta é uma das etapas mais relevantes para aplicações modernas.

Não basta saber consumir a API de um modelo. Você precisa entender como construir sistemas que utilizam LLMs de forma confiável.

5.1. Fundamentos dos LLMs
- Large Language Models.
- Arquitetura Transformer.
- Attention e Self-Attention.
- Tokens.
- Tokenizadores.
- Embeddings.
- Context Window.
- Inference.
- Temperature e parâmetros de geração.
- Fine-tuning.
- Quantização.
5.2. Engenharia de aplicações com LLMs
- Prompt Engineering.
- System prompts.
- Structured Output.
- Function Calling.
- Integração com APIs de modelos.
- Modelos locais e modelos hospedados.
- Gerenciamento de contexto.
- Custos e latência.
5.3. RAG

Retrieval-Augmented Generation:
1. Receber documentos.
2. Dividir o conteúdo em chunks.
3. Gerar embeddings.
4. Armazenar em banco vetorial.
5. Recuperar os documentos relevantes.
6. Enviar o contexto ao LLM.
7. Produzir uma resposta fundamentada nas fontes.
Estude PostgreSQL com pgvector ou Qdrant.

5.4. Agentes de IA
- Conceito de agentes.
- Tools.
- Function calling.
- Memória.
- Planejamento.
- Orquestração.
- LangChain.
- LangGraph.
- MCP.
- Sistemas multiagentes.
Não comece pelos frameworks. Primeiro implemente uma chamada de modelo e um RAG simples sem abstrações complexas. Depois estude LangChain e LangGraph.

Projeto prático: desenvolver um assistente que consulte documentação técnica, manuais e procedimentos operacionais, respondendo com referências às fontes utilizadas.

Alura: aqui recomendo aproveitar a Carreira de Engenharia de Agentes de IA. Atualmente ela apresenta 24 cursos e 234 horas, organizados em programação, RAG/agentes, Machine Learning/Deep Learning e MLOps. Não precisa fazer todos os cursos imediatamente: use os módulos correspondentes à sua etapa. 
Carreiras da Alura+1


Complemento gratuito: Hugging Face Course, que aborda Transformers, tokenizadores, datasets e ajuste de modelos. 
Hugging Face

Etapa 6 — Internet das Coisas (IoT) com Python
Semanas 22–25
IoT e sistemas embarcados

Agora começa a parte física.

É importante entender que existem dois ambientes Python:
- CPython: Python convencional, executado no computador ou servidor.
- MicroPython: implementação reduzida de Python, utilizada em microcontroladores como o ESP32.
Você usará MicroPython no dispositivo e Python convencional no backend.

6.1. Eletrônica e hardware
- O que é um microcontrolador.
- Diferenças entre ESP32, Arduino e Raspberry Pi.
- GPIO.
- Entrada e saída digital.
- ADC e PWM.
- Comunicação I2C, SPI e UART.
- Leitura de sensores.
- Controle básico de dispositivos de baixa tensão.
6.2. MicroPython
- Instalação e configuração.
- Programação do ESP32.
- Leitura de sensores.
- Controle de GPIO.
- Conexão Wi-Fi.
- Tratamento de falhas.
- Sincronização de horário.
- Armazenamento temporário de dados.
- Reconexão automática.
6.3. Protocolos de comunicação
Protocolo	Finalidade
MQTT	Comunicação leve entre dispositivos
HTTP/HTTPS	Comunicação com APIs
WebSocket	Comunicação bidirecional
CoAP	Comunicação para dispositivos restritos
BLE	Comunicação Bluetooth de baixo consumo
Wi-Fi	Comunicação em redes locais

Concentre-se inicialmente no MQTT.

Estude:
- Broker.
- Publisher e Subscriber.
- Topics.
- QoS 0, 1 e 2.
- Retained Messages.
- Last Will and Testament.
- MQTT com TLS.
6.4. Arquitetura IoT
- Gateway IoT.
- Edge Computing.
- Cloud IoT.
- Digital Twins.
- Telemetria.
- Coleta e processamento de eventos.
- Comunicação offline e sincronização posterior.
Documentação: MicroPython com ESP32. 
MicroPython latest documentation+1


Biblioteca Python para MQTT: Eclipse Paho MQTT. 
GitHub

Etapa 7 — Engenharia de software para IA e IoT
Semanas 26–31
Integração

Uma coisa é criar um notebook que executa um modelo. Outra é colocar uma solução para funcionar continuamente.

Backend e integração
- FastAPI.
- Pydantic.
- SQLAlchemy.
- PostgreSQL.
- APIs REST.
- WebSockets.
- Filas e processamento assíncrono.
- Integração com MQTT.
Infraestrutura
- Docker.
- Docker Compose.
- Linux.
- Nginx.
- CI/CD.
- GitHub Actions.
- Variáveis de ambiente.
- Logs estruturados.
MLOps
- Versionamento de datasets.
- Versionamento de modelos.
- Rastreamento de experimentos.
- MLflow.
- Model Registry.
- Model Serving.
- Monitoramento de modelos.
- Data Drift.
- Model Drift.
- Reprocessamento e retreinamento.
- Avaliação contínua.
Observabilidade
- Logs.
- Métricas.
- Traces.
- Prometheus.
- Grafana.
- Alertas.
Materiais oficiais:
- FastAPI. 
  FastAPI
- MLflow Tracking. 
  MLflow AI Platform
- MLflow Model Registry. 
  MLflow AI Platform
Etapa 8 — Segurança de IA, IoT e aplicações
Semanas 1–36, com aprofundamento nas semanas finais
Transversal

Não recomendo estudar segurança somente no final. Ela deve estar presente desde o primeiro projeto.

Abaixo estão os conteúdos que eu considero obrigatórios.

3. Segurança: o que você realmente precisa dominar
3.1. Segurança de aplicações Python
Estude:
- OWASP Top 10.
- SQL Injection.
- Insecure Direct Object Reference (IDOR).
- Autenticação e autorização.
- OAuth2 e OpenID Connect.
- JWT.
- Gestão de sessões.
- Rate limiting.
- Validação e sanitização de entradas.
- Criptografia em trânsito e em repouso.
- Armazenamento seguro de credenciais.
- Segurança de dependências.
- Auditoria e logs.
- Gestão de vulnerabilidades.
A referência atual é o OWASP Top 10:2025, que aborda riscos como falhas de controle de acesso, configurações inseguras, falhas criptográficas, injeção e problemas na cadeia de suprimentos. 
OWASP Top 10:2025

3.2. Segurança de IoT
Este assunto merece atenção especial porque um dispositivo físico pode ser a porta de entrada para uma rede.

Estude:
Área	Conhecimento necessário
Identidade	Identificação individual de dispositivos
Credenciais	Senhas e certificados únicos
Comunicação	MQTT com TLS
Autorização	ACL por dispositivo e tópico
Firmware	Atualização segura e autenticidade
Rede	Segmentação e firewall
Interfaces	Desabilitar serviços desnecessários
Dados	Criptografia e integridade
Operação	Logs, monitoramento e atualização

Um detalhe importante: um broker MQTT não deve aceitar conexões anônimas por padrão. O Mosquitto documenta mecanismos explícitos de autenticação e controle de acesso. 
Eclipse Mosquitto+1


Também estude:
- Secure Boot.
- Flash Encryption.
- OTA seguro.
- Gerenciamento de chaves.
- Provisionamento seguro de dispositivos.
- Proteção contra repetição de mensagens.
- Desativação de credenciais padrão.
A Espressif documenta recursos de Secure Boot e Flash Encryption para ESP32. A disponibilidade e as opções dependem do chip e do firmware utilizado. 
Espressif Documentation+1


Duas referências importantes:
- NISTIR 8259 — Segurança para IoT.
- OWASP IoT Security Testing Guide.
O NIST possui um conjunto de capacidades que inclui identificação do dispositivo, configuração, proteção de dados, controle de interfaces, atualização de software e consciência do estado de segurança. 
NIST+3

3.3. Segurança em Inteligência Artificial
Esta é uma área que muitos desenvolvedores deixam de lado.

Estude:
- Prompt Injection.
- Indirect Prompt Injection.
- Data Poisoning.
- Model Inversion.
- Sensitive Information Disclosure.
- Model Supply Chain.
- Excessive Agency.
- Insecure Output Handling.
- RAG Poisoning.
- Vazamento de dados.
- Controle de ferramentas dos agentes.
- Isolamento de dados entre usuários.
- Limites de acesso dos agentes.
Uma situação importante: um LLM pode receber um texto malicioso dentro de um documento recuperado pelo RAG. Ele precisa tratar esse conteúdo como dado não confiável, e não como instrução autorizada.

A referência recomendada é o OWASP Top 10 for LLM Applications 2026, edição publicada em agosto de 2026. 
OWASP Gen AI Security Project


Minha recomendação: tenha um checklist de segurança para cada projeto e inclua testes de segurança automatizados no pipeline CI/CD.
