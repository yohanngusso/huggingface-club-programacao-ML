from transformers import pipeline
import time
import logging

# Desativa avisos de sistema para o terminal ficar limpo
logging.getLogger("transformers").setLevel(logging.ERROR)

# --- CONFIGURACAO ---
prompt_inicial = "The future of Artificial Intelligence will depend on"
qtd_novas_palavras = 40 

print("PROMPT ESCOLHIDO:", prompt_inicial)
print("-" * 60)

# TESTE 1: GPT-2 SMALL (0.1B Params)

print("\n[1/2] Carregando GPT-2 SMALL...")
pipe_small = pipeline("text-generation", model="openai-community/gpt2")

print("Gerando texto com GPT-2 SMALL...")
start_time = time.time()

resultado_small = pipe_small(prompt_inicial, max_new_tokens=qtd_novas_palavras, num_return_sequences=1, pad_token_id=50256)

end_time = time.time()
tempo_small = end_time - start_time

# Calculo de minutos e segundos
mins_small = int(tempo_small // 60)
segs_small = tempo_small % 60

print(f"TEMPO DE RESPOSTA: {tempo_small:.2f} segundos ({mins_small}m {segs_small:.0f}s)")
print(f"TEXTO GERADO:\n{resultado_small[0]['generated_text']}")
print("-" * 60)


# TESTE 2: GPT-2 XL (1.5B Params)

print("\n[2/2] Carregando GPT-2 XL...")
print("(Aguarde o download do modelo maior...)")
pipe_xl = pipeline("text-generation", model="openai-community/gpt2-xl")

print("Gerando texto com GPT-2 XL...")
start_time = time.time()

resultado_xl = pipe_xl(prompt_inicial, max_new_tokens=qtd_novas_palavras, num_return_sequences=1, pad_token_id=50256)

end_time = time.time()
tempo_xl = end_time - start_time

# Calculo de minutos e segundos
mins_xl = int(tempo_xl // 60)
segs_xl = tempo_xl % 60

print(f"TEMPO DE RESPOSTA: {tempo_xl:.2f} segundos ({mins_xl}m {segs_xl:.0f}s)")
print(f"TEXTO GERADO:\n{resultado_xl[0]['generated_text']}")
print("-" * 60)

# RESUMO FINAL
print("\nRESUMO DA COMPARACAO:")
print(f"SMALL (0.1B): {tempo_small:.2f}s")
print(f"XL    (1.5B): {tempo_xl:.2f}s  <-- ({mins_xl} minutos e {segs_xl:.0f} segundos)")

fator = tempo_xl / tempo_small if tempo_small > 0 else 0
print(f"DIFERENCA: O XL foi {fator:.1f} vezes mais lento.")