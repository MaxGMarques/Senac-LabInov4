# Senac-LabInov4
Trabalho final

Briefing: Análise e Desenvolvimento de Dashboard de Tendências de Busca
Sumário Executivo
Este documento detalha o processo de análise, tratamento e visualização de um conjunto de dados sobre tendências de busca do Google nos Estados Unidos, proveniente do Kaggle. O projeto partiu de uma análise inicial das características e do potencial do dataset, evoluindo para a criação de prompts específicos para tratamento de dados, implementação de scripts em Python com as bibliotecas Pandas e KaggleHub, e culminando no desenvolvimento de um dashboard interativo completo utilizando Streamlit e Altair. O processo abordou desafios técnicos comuns, como a simplificação de código, configuração de ambiente e a correta execução de aplicações, resultando em uma ferramenta robusta para explorar picos de interesse, distribuição de categorias e a evolução temporal das buscas mais relevantes.
Foi utilizado o Copilot para fazer os prompts que foram enviados para o ChatGPT para ele fazer os códigos:

“preciso de um prompt para carregar esses dados antes”
Carregar o arquivo CSV com os dados de buscas em tendência.
- Usar a primeira linha como cabeçalho.
- Garantir que os separadores sejam vírgulas.
- Converter automaticamente colunas de datas para formato datetime.
- Exibir as primeiras 10 linhas para conferência.

“eu quero um prompt simples e resumido para realisar o tratamento dos dados do dataset”
Carregar o dataset de buscas em tendência.
- Remover duplicatas e valores nulos.
- Converter colunas de datas para formato datetime.
- Normalizar categorias (ex.: Sports, Entertainment, Technology).
- Ordenar por search_volume e increase_percentage.
- Gerar resumo com top 10 termos mais buscados e top 10 com maior crescimento.

“quero agora um prompt para gerar um dashboard no streamlit. quero tenha um gráfico com os assuntos mais pesquisados por ano, um com as porcentagens de cada categoria e outro com um gráfico de linha acompanhando o tempo de cada ano das pesquisas mais relevantes nos primeiros anos.”

Criar um dashboard em Streamlit para visualizar o dataset de buscas em tendência.
- Carregar os dados do CSV e converter colunas de datas para datetime.
- Gráfico 1: barras mostrando os assuntos mais pesquisados por ano (top 10 por volume).
- Gráfico 2: gráfico de pizza com a porcentagem de cada categoria de busca.
- Gráfico 3: gráfico de linha mostrando a evolução temporal das pesquisas mais relevantes nos primeiros anos (filtrar top termos por search_volume).
- Adicionar título e legendas claras em cada gráfico.

1. Análise e Estrutura do Dataset
A fase inicial do projeto concentrou-se em compreender a natureza do dataset trending_searches_in_us.csv, identificando sua estrutura e os insights potenciais.
1.1. Estrutura e Conteúdo
Uma análise preliminar revelou que o dataset contém informações detalhadas sobre as buscas que estiveram em alta nos EUA. A estrutura de dados identificada inclui as seguintes colunas:
Coluna	Descrição	Exemplo
query	O termo de busca pesquisado.	earthquake san jose, iPhone 15
start_date / end_date	Período de tempo em que a busca esteve ativa.	2025-11-27 20:50:00+00:00
active	Indica se a tendência ainda está em curso (True/False).	True
search_volume	Volume relativo de buscas.	50000, 2000
increase_percentage	Crescimento percentual em relação ao período anterior.	1000, 900
categories	Classificação temática da busca.	Esportes, Clima, Tecnologia, Entretenimento
trend_breakdown	Termos de busca relacionados ou associados.	chicago bears, bears vs eagles
1.2. Insights Iniciais e Temas Centrais
A análise de um trecho dos dados permitiu a extração de insights imediatos, revelando uma diversidade de temas que capturam o interesse público:
•	Eventos Climáticos: Termos como earthquake san jose e winter storm warning demonstraram volumes de busca massivos (até 1.000.000) e picos de crescimento explosivos, indicando o impacto imediato de fenômenos naturais.
•	Esportes: Uma forte presença de jogadores e times da NFL (Micah Parsons, Detroit Lions) foi observada, diretamente correlacionada com os jogos do feriado de Ação de Graças (Thanksgiving).
•	Entretenimento: Celebridades como Angelina Jolie, Dolly Parton e Mariah Carey apareceram em associação com eventos televisivos e musicais.
•	Tecnologia e Consumo: Buscas por iPhone 15, PS5 e Oura Ring Black Friday sinalizaram interesse em lançamentos de produtos e promoções sazonais.
•	Cultura e Sociedade: Termos como Gen Z years e inflation refund checks mostraram uma mistura de curiosidade demográfica com preocupações econômicas.
A correlação temporal com o feriado de Thanksgiving foi um insight chave, conectando diversas categorias de busca a um único evento cultural.
2. Processo de Tratamento e Análise de Dados
Para viabilizar a análise, foram desenvolvidos prompts e scripts específicos para carregar, limpar e processar os dados de forma eficiente.
2.1. Definição de Prompts para Automação
Foram criados prompts diretos e resumidos para orientar as tarefas de programação:
•	Prompt de Carregamento:
•	Prompt de Tratamento:
2.2. Implementação com Python, Pandas e KaggleHub
Os prompts foram traduzidos em um script Python consolidado que realiza um pipeline completo de ponta a ponta:
1.	Download Automático: Utiliza a biblioteca kagglehub para baixar a versão mais recente do dataset adrianjuliusaluoch/daily-google-search-trends-us diretamente do Kaggle.
2.	Carregamento com Pandas: Carrega o arquivo CSV em um DataFrame do Pandas, configurando corretamente o cabeçalho, separador e a conversão de datas.
3.	Limpeza e Padronização:
o	Remove valores nulos (dropna()) e registros duplicados (drop_duplicates()).
o	Converte colunas contendo "date" em seu nome para o formato datetime.
o	Normaliza a coluna categories para um formato padronizado (ex.: str.title()).
4.	Análise Preliminar:
o	Ordena o dataset por volume de busca e por crescimento percentual.
o	Gera e exibe os "Top 10" termos por volume e por crescimento.
3. Desenvolvimento do Dashboard Interativo com Streamlit
O objetivo final foi criar uma ferramenta de visualização interativa para explorar os dados tratados.
3.1. Requisitos e Prompt do Dashboard
O desenvolvimento foi guiado por um prompt claro que definia as funcionalidades visuais essenciais:
Criar um dashboard em Streamlit para visualizar o dataset de buscas em tendência.
•	Carregar os dados do CSV e converter colunas de datas para datetime.
•	Gráfico 1: barras mostrando os assuntos mais pesquisados por ano (top 10 por volume).
•	Gráfico 2: gráfico de pizza com a porcentagem de cada categoria de busca.
•	Gráfico 3: gráfico de linha mostrando a evolução temporal das pesquisas mais relevantes nos primeiros anos (filtrar top termos por search_volume).
•	Adicionar título e legendas claras em cada gráfico.
3.2. Estrutura e Funcionalidades do Dashboard
O script final unifica o pipeline de dados com a interface do Streamlit, resultando em um dashboard com as seguintes características:
•	Carregamento de Dados Otimizado: A função load_data() é decorada com @st.cache_data para garantir que o download e o tratamento pesado dos dados ocorram apenas uma vez.
•	Layout Amplo: A página é configurada com st.set_page_config(layout="wide") para melhor aproveitamento do espaço.
•	Visualizações Implementadas:
1.	Top 10 Tópicos por Ano: Um gráfico de barras (mark_bar) que exibe os 10 termos mais pesquisados para um ano selecionado através de um st.selectbox.
2.	Distribuição de Categorias: Um gráfico de pizza (mark_arc) que mostra a participação percentual de cada categoria no volume total de buscas.
3.	Evolução Temporal: Um gráfico de linha (mark_line) que permite visualizar a variação do volume de busca ao longo do tempo para os termos mais relevantes, selecionáveis via st.multiselect.
•	Aprimoramentos Adicionais: Versões posteriores do dashboard incluíram funcionalidades avançadas como:
o	Filtros interativos por categoria (st.multiselect) e por palavra-chave (st.text_input).
o	Botão para download dos dados filtrados em formato CSV (st.download_button).
o	Detecção automática e exibição de "picos" de busca (buscas com crescimento percentual superior a 300%).
4. Desafios Técnicos e Soluções
Durante o desenvolvimento, foram encontrados e solucionados diversos desafios técnicos:
•	Configuração de Ambiente: Foi necessário instruir sobre a instalação dos pacotes Python requeridos (pandas, streamlit, altair, kagglehub) através do comando pip install.
•	Gerenciamento de Arquivos: O erro File does not exist: app.py foi resolvido orientando a criação do arquivo app.py no diretório correto a partir do qual o comando streamlit run estava sendo executado.
•	Comando de Execução: O erro missing ScriptRunContext foi identificado como resultado da execução do script com python app.py em vez do comando correto, streamlit run app.py, que inicia o servidor do Streamlit. A solução foi reforçar o uso do comando adequado para iniciar a aplicação.
•	Simplificação de Código: O projeto nasceu da necessidade de simplificar um código inicialmente complexo. A abordagem de criar prompts claros e desenvolver scripts modulares foi fundamental para alcançar esse objetivo.
