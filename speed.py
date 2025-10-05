import speedtest as st
import time

def Speed_Test():
    """
    Realiza o teste de velocidade de internet (Download, Upload e Ping) 
    e imprime os resultados em Mbps e milissegundos.
    """
    print("Iniciando teste de velocidade... Isso pode levar alguns segundos.")
    
    try:
        # Cria o objeto de teste
        test = st.Speedtest()
        
        # Seleciona o melhor servidor para resultados mais precisos
        test.get_best_server()
        print("Servidor ideal encontrado. Calculando Download...")
        
        # Teste de Download (retorna em bits/segundo)
        down_speed_bps = test.download()
        # Converte para Mbps e arredonda para 2 casas decimais
        down_speed_mbps = round(down_speed_bps / 10**6, 2)
        
        print("\nCalculando Upload...")
        
        # Teste de Upload (retorna em bits/segundo)
        up_speed_bps = test.upload()
        # Converte para Mbps e arredonda para 2 casas decimais
        up_speed_mbps = round(up_speed_bps / 10**6, 2)
        
        # Pega o Ping (Latência)
        ping = test.results.ping
        
        print("------------------------------------------")
        print("Resultado do Teste de Velocidade:")
        print(f"Download Speed: {down_speed_mbps} Mbps")
        print(f"Upload Speed:   {up_speed_mbps} Mbps")
        print(f"Ping:           {ping} ms")
        print("------------------------------------------")
        
    except Exception as e:
        print(f"\nOcorreu um erro durante o teste: {e}")

# Chamada da função para iniciar o teste
if __name__ == "__main__":
    Speed_Test()