import streamlit as st

# Configuração da Página
st.set_page_config(page_title="Hub de Prospecção High-Ticket", page_icon="🚀", layout="wide")

# --- HERO SECTION (Cabeçalho) ---
st.markdown("<h1 style='text-align: center;'>🚀 O Ecossistema Definitivo de Prospecção High-Ticket</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: gray;'>Transforme horas de pesquisa manual em segundos de execução inteligente com Inteligência Artificial.</h4>", unsafe_allow_html=True)
st.write("")
st.write("")

# --- O PODER DO ECOSSISTEMA (Visão Geral) ---
with st.container(border=True):
    st.subheader("Tríade da Conversão: O que acontece quando você junta as 3 ferramentas?")
    st.markdown("""
    Ferramentas isoladas geram produtividade. **Ferramentas conectadas geram previsibilidade.** O verdadeiro poder deste Hub não está em usar uma ferramenta de cada vez, mas no **Efeito Cascata**:
    1. **Atração:** Você usa a *Máquina de Leads* para mapear uma empresa inteira no LinkedIn e descobrir quem são os decisores.
    2. **Abordagem:** Você pega o @arroba desses decisores e joga no *Qualificador Insta* para a IA validar se eles têm dinheiro para pagar o seu ticket e já gerar a mensagem perfeita de abordagem.
    3. **Fechamento:** O lead respondeu e marcou a reunião de R$ 40.000? Você não vai para a call no escuro. Minutos antes, você roda o *Dossiê ABM* e entra na sala virtual sabendo os gargalos da empresa e os concorrentes dela, se posicionando como um **Consultor Estratégico** e não como um vendedor desesperado.
    """)

st.divider()

# --- AS 3 FERRAMENTAS (Cards com colunas) ---
st.header("🛠️ Suas Ferramentas de Guerra")
st.write("")

col1, col2, col3 = st.columns(3)

# FERRAMENTA 1: B2Scraper LinkedIn
with col1:
    with st.container(border=True):
        st.markdown("### 💼 Máquina de Leads Pro")
        st.caption("Foco: Extração de Dados e Geração de E-mails")
        st.markdown("""
        **O Problema:** Pagar caro no LinkedIn Sales Navigator ou passar horas copiando e colando nomes no Excel.  
        **A Solução:** Um robô que varre o Google e extrai as lideranças de qualquer empresa em minutos.
        
        **🔥 Potencial Isolado:**
        - Criar listas de cold e-mail gigantescas sem custo por lead.
        - Adivinhar o e-mail corporativo exato do decisor.
        - Filtrar organogramas inteiros de empresas alvo (só diretores, só RH, etc).
        """)
        st.write("")
        st.link_button("Acessar B2Scraper LinkedIn ➡️", "https://b2scraper.streamlit.app/", use_container_width=True)

# FERRAMENTA 2: Qualificador Insta
with col2:
    with st.container(border=True):
        st.markdown("### 📸 Qualificador Instagram")
        st.caption("Foco: Validação de ICP e Copywriting")
        st.markdown("""
        **O Problema:** Mandar DM genérica para perfis que não têm o perfil ideal (ICP) ou que não têm dinheiro para comprar.  
        **A Solução:** A IA lê a bio do Instagram por você, diz se é qualificado ou não, e escreve a DM perfeita.
        
        **🔥 Potencial Isolado:**
        - Escalar abordagens no Instagram (onde a atenção é maior que no LinkedIn).
        - Economizar tempo descartando perfis irrelevantes automaticamente.
        - Aumentar a taxa de resposta usando copywriting altamente contextualizado.
        """)
        st.write("")
        st.link_button("Acessar Qualificador Insta ➡️", "https://b2scraperinsta.streamlit.app/", use_container_width=True)

# FERRAMENTA 3: Dossiê ABM
with col3:
    with st.container(border=True):
        st.markdown("### 🕵️ Dossiê ABM (Raio-X)")
        st.caption("Foco: Inteligência de Mercado pré-reunião")
        st.markdown("""
        **O Problema:** Chegar na reunião perguntando "então, me conta o que a sua empresa faz?". Isso mata a autoridade na hora.  
        **A Solução:** Um relatório gerado em 10 segundos com as dores, notícias e concorrentes do lead.
        
        **🔥 Potencial Isolado:**
        - Dominar a reunião logo nos primeiros 5 minutos.
        - Quebrar o gelo citando uma notícia recente da empresa do prospect.
        - Aumentar drasticamente a taxa de conversão (Win-Rate) em propostas de High-Ticket (R$ 25k a R$ 40k).
        """)
        st.write("")
        st.link_button("Acessar Dossiê ABM ➡️", "https://b2scraperweb.streamlit.app/", use_container_width=True)

# --- RODAPÉ ---
st.divider()
st.markdown("<p style='text-align: center; color: gray;'>Desenvolvido por Renê Denófrio Manzano para operações de vendas de alta performance. ⚡</p>", unsafe_allow_html=True)
