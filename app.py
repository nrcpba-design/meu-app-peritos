import streamlit as st
from datetime import datetime, timedelta
import pandas as pd

# --- CONFIGURAÇÕES ---
USUARIOS_AUTORIZADOS = ["nrc.pba@gmail.com", "teste@gmail.com"]

# Tipos de Exame Atualizados
TIPOS_EXAME = [
    "Balística", "Veículo", "Celular Extração", "Celular Constatar", 
    "Objetos", "Outros", "Ambiental Direto", "Ambiental Indireto", 
    "Degravação", "Grafotécnico", "Indireto"
]

FERIAS_DATA = {
    "Icaro": [("2026-07-22", "2026-08-30")],
    "José": [("2026-03-15", "2026-04-07"), ("2026-07-12", "2026-07-27")],
    "Keila": [], 
    "Marlos": [("2026-09-23", "2026-10-31")],
    "Marks": [("2026-08-22", "2026-09-30")]
}

st.set_page_config(page_title="Gestão de Peritos", layout="centered")
st.title("⚖️ Distribuição de Laudos")

email_usuario = st.text_input("E-mail de acesso:")

if email_usuario in USUARIOS_AUTORIZADOS:
    aba1, aba2 = st.tabs(["📝 Novo Lançamento", "📊 Ver Fila"])
    
    with aba1:
        perito = st.selectbox("Selecione o Perito", list(FERIAS_DATA.keys()))
        tipo = st.selectbox("Tipo de Exame", TIPOS_EXAME)
        data_escolhida = st.date_input("Data do Trabalho", datetime.now())
        
        # Lógica de Férias/Quarentena
        bloqueado = False
        for inicio, fim in FERIAS_DATA[perito]:
            dt_inicio = datetime.strptime(inicio, "%Y-%m-%d").date()
            dt_fim = datetime.strptime(fim, "%Y-%m-%d").date()
            duracao = (dt_fim - dt_inicio).days
            dias_bloqueio = round(duracao * 0.33)
            dt_quarentena = dt_inicio - timedelta(days=dias_bloqueio)
            
            if dt_quarentena <= data_escolhida <= dt_fim:
                bloqueado = True
                st.error(f"🚨 BLOQUEIO: {perito} em férias/quarentena de {dt_quarentena.strftime('%d/%m')} até {dt_fim.strftime('%d/%m')}")

        if not bloqueado:
            if st.button("Confirmar Lançamento"):
                st.success("Lançado com sucesso! (Conecte a planilha para salvar)")
