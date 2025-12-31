import streamlit as st
from datetime import datetime, timedelta
import pandas as pd

# --- CONFIGURAÇÕES DO GESTOR E ACESSO ---
USUARIOS_AUTORIZADOS = ["nrc.pba@gmail.com", "teste@gmail.com"]

# --- DADOS DOS PERITOS E FÉRIAS ---
# Formato: Nome: (Início, Fim)
FERIAS_DATA = {
    "Icaro": [("2026-07-22", "2026-08-30")],
    "José": [("2026-03-15", "2026-04-07"), ("2026-07-12", "2026-07-27")],
    "Keila": [], # Adicione as datas conforme a planilha original
    "Marlos": [("2026-09-23", "2026-10-31")],
    "Marks": [("2026-08-22", "2026-09-30")]
}

def calcular_quarentena(data_inicio_f):
    # Regra: 30 dias de férias = 10 de bloqueio. Proporcional: 33% do período.
    # Aqui usaremos uma lógica simplificada para o cálculo antecipado
    return 10 # Padrão de 10 dias, pode ser ajustado conforme a duração das férias no código

# --- INTERFACE DO APP ---
st.title("⚖️ Sistema de Distribuição de Laudos")

# Simulação de Login Simples (Para teste gratuito)
email_usuario = st.text_input("Digite seu e-mail para acessar:")

if email_usuario in USUARIOS_AUTORIZADOS:
    st.success(f"Logado como: {email_usuario}")
    
    aba1, aba2 = st.tabs(["Lançar Trabalho", "Status da Fila"])
    
    with aba1:
        perito = st.selectbox("Selecione o Perito", list(FERIAS_DATA.keys()))
        tipo = st.selectbox("Tipo de Exame", ["Balística", "Veículo", "Celular Extração", "Outros"])
        data_escolhida = st.date_input("Data do Trabalho", datetime.now())
        qtd = st.number_input("Quantidade de lançamentos", min_value=1, value=1)

        # Verificação de Férias e Quarentena
        bloqueado = False
        data_formatada = data_escolhida.strftime("%Y-%m-%d")
        
        for inicio, fim in FERIAS_DATA[perito]:
            dt_inicio = datetime.strptime(inicio, "%Y-%m-%d").date()
            dt_fim = datetime.strptime(fim, "%Y-%m-%d").date()
            
            # Cálculo da Quarentena Proporcional (10 dias para 30 de férias)
            duracao_ferias = (dt_fim - dt_inicio).days
            dias_bloqueio = round(duracao_ferias * 0.33)
            dt_quarentena = dt_inicio - timedelta(days=dias_bloqueio)
            
            if dt_quarentena <= data_escolhida <= dt_fim:
                bloqueado = True
                msg_erro = f"BLOQUEADO: O perito {perito} estará em férias/quarentena de {dt_quarentena} até {dt_fim}."

        if bloqueado:
            st.error(msg_erro)
        else:
            if st.button("Confirmar Lançamento"):
                st.balloons()
                st.success(f"Trabalho de {tipo} lançado para {perito} com sucesso!")
                # Aqui o código enviaria para o Google Sheets (configuração de API necessária)

    with aba2:
        st.subheader("Carga de Trabalho Atual")
        # Simulação de dados para visualização
        dados_exemplo = pd.DataFrame({
            'Perito': ['Icaro', 'José', 'Keila', 'Marks', 'Marlos'],
            'Trabalhos': [5, 2, 3, 5, 1]
        })
        st.bar_chart(dados_exemplo.set_index('Perito'))
        st.info("O perito com mais trabalhos na modalidade fica travado até a equalização.")

else:
    if email_usuario:
        st.warning("Usuário não autorizado.")
