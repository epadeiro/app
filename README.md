# Aplicação de Prognósticos de IA

Esta aplicação simples utiliza regressão linear (via `scikit-learn`) para prever valores futuros de uma série numérica.

## Instalação

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Uso

Forneça os valores históricos e o número de passos futuros a prever:

```bash
python forecast_app.py 1 2 3 4 5 --steps 2
```

O programa exibirá os valores previstos para os próximos passos.
