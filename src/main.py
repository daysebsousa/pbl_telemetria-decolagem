import sys
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

def verificar_decolagem(temperatura_interna, temperatura_externa, integridade_estrutural,
                        nivel_energia, pressao_tanques, modulos):
    motivos = []

    # Verificação da temperatura interna
    if not (18 <= temperatura_interna <= 30):
        motivos.append("Temperatura interna fora da faixa segura (18°C a 30°C).")

    # Verificação da temperatura externa
    if not (-20 <= temperatura_externa <= 45):
        motivos.append("Temperatura externa fora da faixa segura (-20°C a 45°C).")

    # Verificação da integridade estrutural
    if integridade_estrutural != 1:
        motivos.append("Falha na integridade estrutural.")

    # Verificação da energia
    if nivel_energia < 70:
        motivos.append("Nível de energia abaixo do mínimo seguro (70%).")

    # Verificação da pressão dos tanques
    if not (50 <= pressao_tanques <= 120):
        motivos.append("Pressão dos tanques fora da faixa segura (50 a 120 psi).")

    # Verificação dos módulos críticos
    for nome_modulo, status in modulos.items():
        if status.upper() != "OK":
            motivos.append(f"Módulo crítico com falha: {nome_modulo}.")

    # Resultado final
    if len(motivos) == 0:
        return "PRONTO PARA DECOLAR", []
    else:
        return "DECOLAGEM ABORTADA", motivos


def calcular_autonomia(capacidade_total_kwh, carga_atual_percentual,
                       consumo_decolagem_kwh, perdas_percentual):
    energia_disponivel = capacidade_total_kwh * (carga_atual_percentual / 100)
    perdas = energia_disponivel * (perdas_percentual / 100)
    energia_liquida = energia_disponivel - perdas
    autonomia_pos_decolagem = energia_liquida - consumo_decolagem_kwh

    return {
        "energia_disponivel_kwh": energia_disponivel,
        "perdas_kwh": perdas,
        "energia_liquida_kwh": energia_liquida,
        "autonomia_pos_decolagem_kwh": autonomia_pos_decolagem
    }


# Simulação dos dados
temperatura_interna = 24
temperatura_externa = 32
integridade_estrutural = 1
nivel_energia = 85
pressao_tanques = 90

modulos = {
    "Navegação": "OK",
    "Comunicação": "OK",
    "Propulsão": "OK",
    "Refrigeração": "OK"
}

# Verificação da decolagem
resultado, motivos = verificar_decolagem(
    temperatura_interna,
    temperatura_externa,
    integridade_estrutural,
    nivel_energia,
    pressao_tanques,
    modulos
)

print("===== RESULTADO DA VERIFICAÇÃO =====")
print(resultado)

if motivos:
    print("\nMotivos do aborto:")
    for motivo in motivos:
        print("-", motivo)

# Análise energética
capacidade_total_kwh = 500
carga_atual_percentual = nivel_energia
consumo_decolagem_kwh = 120
perdas_percentual = 8

autonomia = calcular_autonomia(
    capacidade_total_kwh,
    carga_atual_percentual,
    consumo_decolagem_kwh,
    perdas_percentual
)

print("\n===== ANÁLISE ENERGÉTICA =====")
print(f"Energia disponível: {autonomia['energia_disponivel_kwh']:.2f} kWh")
print(f"Perdas energéticas: {autonomia['perdas_kwh']:.2f} kWh")
print(f"Energia líquida: {autonomia['energia_liquida_kwh']:.2f} kWh")
print(f"Autonomia após decolagem: {autonomia['autonomia_pos_decolagem_kwh']:.2f} kWh")