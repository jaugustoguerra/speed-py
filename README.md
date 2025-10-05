# Speed Test

Este é um script em Python que utiliza a biblioteca `speedtest-cli` para realizar um teste de velocidade da sua conexão de internet, medindo as velocidades de Download, Upload e o Ping.

## Funcionalidades

-   Mede a velocidade de Download em Mbps.
-   Mede a velocidade de Upload em Mbps.
-   Mede o Ping (latência) em ms.
-   Seleciona automaticamente o melhor servidor para obter resultados mais precisos.

## Como Usar

### Pré-requisitos

-   Python 3.x
-   A biblioteca `speedtest-cli`

### Instalação

1.  **Clone o repositório (ou baixe o `speed.py`):**
2.  **Instale a biblioteca `speedtest-cli`:**

    ```bash
    pip install speedtest-cli
    ```

### Execução

Para executar o teste, basta rodar o script `speed.py` no seu terminal:

```bash
python speed.py
```

O script irá exibir o andamento do teste e, ao final, apresentará os resultados de Download, Upload e Ping.

## Exemplo de Saída

```
Iniciando teste de velocidade... Isso pode levar alguns segundos.
Servidor ideal encontrado. Calculando Download...

Calculando Upload...
------------------------------------------
Resultado do Teste de Velocidade:
Download Speed: 94.32 Mbps
Upload Speed:   88.71 Mbps
Ping:           12.345 ms
------------------------------------------
```

## Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para abrir uma *issue* ou enviar um *pull request*.
