import streamlit as st
from random import randint
from pathlib import Path

st.set_page_config(page_title='Jogo da adivinhação', page_icon='🎯')
st.html(Path('estilo.css'))


def nova_partida():
    st.session_state.tela = 'jogo'
    st.session_state.aleatorio = randint(1, 10)
    st.session_state.tentativas = 0
    st.session_state.acertou = False


def recusar():
    st.session_state.tela = 'recusa'


def encerrar():
    st.session_state.tela = 'fim'


if 'tela' not in st.session_state:
    st.session_state.tela = 'inicio'

st.title('Jogo da adivinhação', text_alignment='center')

if st.session_state.tela == 'inicio':
    st.write('Instruções: tente adivinhar o número de 1 a 10 que o Python escolheu. Não há limite de tentativas.')
    st.write('Deseja começar a jogar?')
    col1, col2 = st.columns(2)
    col1.button('Sim', on_click=nova_partida, type='primary', width='stretch')
    col2.button('Não', on_click=recusar, width='stretch')
elif st.session_state.tela == 'jogo':
    with st.form('formulario'):
        palpite = st.number_input('Digite um número de 1 a 10', min_value=1, max_value=10, step=1)
        enviar = st.form_submit_button('Enviar', type='primary')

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
        st.write('Deseja jogar novamente?')
        col1, col2 = st.columns(2)
        col1.button('Sim', on_click=nova_partida, type='primary', width='stretch')
        col2.button('Não', on_click=encerrar, width='stretch')
elif st.session_state.tela == 'recusa':
    st.info('Uma pena. Esperamos que volte em breve!')
elif st.session_state.tela == 'fim':
    st.info('Obrigado por jogar o JOGO DA ADIVINHAÇÃO. Até mais!')
