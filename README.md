4.1. Como funcionaria
Imagine uma sala técnica, laboratório ou ambiente de infraestrutura que precisa manter condições ambientais adequadas.

Você instala sensores capazes de coletar:
- Temperatura.
- Umidade.
- Luminosidade.
- Outros indicadores ambientais, conforme os sensores utilizados.
Os dados são enviados para uma aplicação central, que analisa os valores e identifica situações fora do comportamento esperado.

4.4. Desenvolvimento em etapas
1. MVP 1 — Simulação de dispositivos
   
   Crie um programa Python que simule sensores, gere dados e publique mensagens MQTT.
   
   Você aprende Python, MQTT, estrutura de mensagens e comunicação entre sistemas.
2. MVP 2 — Dispositivo físico
   
   Integre um ESP32 com um sensor de temperatura e umidade.
   
   O dispositivo deve coletar dados, identificar falhas de conexão e transmitir os valores ao servidor.
3. MVP 3 — Backend e dashboard
   
   Desenvolva o backend FastAPI, persista os dados no PostgreSQL e construa um dashboard com histórico e gráficos.
4. MVP 4 — Machine Learning
   
   Treine um modelo para identificar anomalias nos dados.
   
   Comece com Isolation Forest e compare o resultado com regras estatísticas simples. Avalie falsos positivos e falsos negativos.
5. MVP 5 — Inteligência Artificial Generativa
   
   Crie um assistente que consulte documentos técnicos e explique os eventos identificados.
   
   Por exemplo: "Quais são as possíveis causas dessa anomalia e o que a documentação recomenda verificar?"
   
   O assistente será somente consultivo, sem controle direto dos dispositivos.
6. MVP 6 — Segurança e produção
   
   Implemente autenticação, controle de acesso por dispositivo, MQTT protegido, monitoramento, testes automatizados, Docker e documentação de segurança.

4.5 Seu README precisa apresentar:
- Problema que o projeto resolve.
- Arquitetura e diagrama.
- Tecnologias utilizadas e justificativas.
- Fotos do dispositivo físico.
- Capturas de tela do dashboard.
- Demonstração em vídeo.
- Métricas de desempenho do modelo.
- Testes automatizados.
- Modelo de ameaças e medidas de proteção.
- Instruções para reproduzir o ambiente.
