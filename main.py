import segno
import os

# === Configurações Iniciais ===
url = 'https://admin.nucleodafe.com.br/auth/signup'
output_folder = 'qr_codes_versoes'

# Cria a pasta de saída se não existir
os.makedirs(output_folder, exist_ok=True)

print(f"Gerando QR Codes para: {url}...")
print("-" * 40)

# 1. Cria o objeto QR Code base uma única vez.
# Usamos error='H' (High) para máxima redundância, ideal para ambientes externos ou grandes telas.
qr = segno.make(url, error='H')

# === Paleta de Cores Extraída da Arte ===
palette = {
    'branco': '#FFFFFF',              # Para contraste máximo
    'preto': '#1d2434'                # Para contraste máximo
}

# === Definição das Combinações (Nome do arquivo, Cor de Fundo, Cor dos Módulos) ===
# A regra de ouro para LED é: ALTO CONTRASTE.
# O primeiro elemento da tupla é a cor de fundo (light), o segundo é a cor dos pontos (dark).
combinations = [
    # Combinação 1: A sugestão original (Vibrante e integrada)
    ('preto_e_branco', palette['preto'], palette['branco']),

    # Combinação 2: Invertida, mais quente (Fundo amarelo do banner, pontos azuis escuros)
    ('branco_e_preto', palette['branco'], palette['preto']),
]

for name, bg_color, module_color in combinations:
    filename = os.path.join(output_folder, f"{name}.svg")
    qr.save(
        filename,
        scale=20,
        light=bg_color,   # Cor do fundo
        dark=module_color # Cor dos pontos
    )
    print(f"[OK] Gerado: {filename} (Fundo: {bg_color} | Pontos: {module_color})")

print("-" * 40)
print(f"Concluído! Verifique a pasta '{output_folder}' para escolher a melhor versão.")