import streamlit as st
from random import randint


def nova_partida():
    st.session_state.aleatorio = randint(1, 10)
    st.session_state.tentativas = 0
    st.session_state.acertou = False


if 'aleatorio' not in st.session_state:
    nova_partida()

st.title('Jogo da adivinhação')
st.write('Instruções: tente adivinhar o número de 1 a 10 que o Python escolheu. Não há limite de tentativas.')

with st.form('formulario'):
    palpite = st.number_input('Digite um número de 1 a 10', min_value=1, max_value=10, step=1)
    enviar = st.form_submit_button('Enviar')


if enviar and not st.session_state.acertou:
    st.session_state.tentativas += 1
    if palpite < st.session_state.aleatorio:
        st.info('Muito baixo!')
    elif palpite > st.session_state.aleatorio:
        st.info('Muito alto!')
    else:
        st.session_state.acertou = True


if st.session_state.acertou:
    st.success('Acertou!')
    st.write(f'Total de tentativas: {st.session_state.tentativas}')
    st.button('Recomeçar', on_click=nova_partida)