# Jogo da Adivinhação em Python

Crie um programa que sorteia um número inteiro entre 1 e 10 usando a biblioteca `random`.

O jogador tem que tentar adivinhar esse número. O jogo deve continuar perguntando até o jogador acertar.

A cada tentativa, o programa deve informar:

- "Muito alto!" se o palpite for maior que o número sorteado
- "Muito baixo!" se for menor
- "Acertou!" se for igual

Ao final, informe quantas tentativas foram necessárias para acertar.

## Duas versões

| Versão | Arquivo |
|---|---|
| Terminal | `jogo_adivinhação.py` |
| Interface web | `app.py` |

As duas têm as mesmas regras, e é possível jogar várias partidas seguidas. Nada é salvo: a contagem de tentativas recomeça a cada partida.

## Como executar

**Terminal:** requer apenas o Python 3.

```bash
python jogo_adivinhação.py
```

**Interface web:** instale o Streamlit uma vez e depois inicie o app.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

O navegador abre em `http://localhost:8501`. Para encerrar, use `Ctrl+C` no terminal.
