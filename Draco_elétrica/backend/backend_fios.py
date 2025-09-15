# Tabela de dados para fios de cobre. Valores são aproximados e para referência.
# Fontes: Padrões de engenharia elétrica.
# - resistance_ohm_per_km: Resistência em Ohms por quilômetro.
# - max_amps_chassis: Ampacidade máxima segura para fiação em chassis (fios ao ar livre,
#   uma boa aproximação para aeromodelos), evitando superaquecimento.
AWG_DATA = {
    22: {"resistance_ohm_per_km": 52.96, "max_amps_chassis": 7.0},
    20: {"resistance_ohm_per_km": 33.31, "max_amps_chassis": 11.0},
    18: {"resistance_ohm_per_km": 20.95, "max_amps_chassis": 16.0},
    16: {"resistance_ohm_per_km": 13.19, "max_amps_chassis": 22.0},
    14: {"resistance_ohm_per_km": 8.28, "max_amps_chassis": 32.0},
    12: {"resistance_ohm_per_km": 5.21, "max_amps_chassis": 41.0},
    10: {"resistance_ohm_per_km": 3.28, "max_amps_chassis": 55.0},
}

def recommend_wire_gauge(max_current_amps: float, wire_length_meters: float, 
                         system_voltage: float, max_voltage_drop_percent: float = 3.0) -> dict:
    """
    Recomenda a bitola de fio (AWG) apropriada com base em critérios de segurança e performance.

    Args:
        max_current_amps (float): A corrente máxima que passará pelo fio.
        wire_length_meters (float): O comprimento do trecho do fio (ida apenas).
        system_voltage (float): A tensão do sistema (ex: 14.8V para 4S LiPo).
        max_voltage_drop_percent (float): A máxima queda de tensão aceitável (padrão 3%).

    Returns:
        dict: Um dicionário com a recomendação e os dados calculados, ou uma mensagem de erro.
    """
    if max_current_amps <= 0 or wire_length_meters <= 0:
        return {"error": "Corrente e comprimento devem ser maiores que zero."}

    # A corrente passa pelo fio de ida e de volta, então o comprimento total é 2x.
    total_wire_length_m = wire_length_meters * 2
    max_allowable_drop_v = system_voltage * (max_voltage_drop_percent / 100.0)
    
    # Itera da bitola mais fina (maior AWG) para a mais grossa (menor AWG)
    # para encontrar o fio mais leve e fino que atenda aos requisitos.
    sorted_awg = sorted(AWG_DATA.keys(), reverse=True)

    best_fit = None

    for awg in sorted_awg:
        wire_specs = AWG_DATA[awg]

        # 1. Critério de Segurança: Ampacidade
        # O fio DEVE suportar a corrente máxima sem superaquecer.
        if wire_specs["max_amps_chassis"] < max_current_amps:
            continue # Este fio é muito fino e inseguro, pule para o próximo (mais grosso).

        # 2. Critério de Performance: Queda de Tensão
        resistance_per_meter = wire_specs["resistance_ohm_per_km"] / 1000.0
        total_resistance = total_wire_length_m * resistance_per_meter
        calculated_voltage_drop_v = max_current_amps * total_resistance

        if calculated_voltage_drop_v > max_allowable_drop_v:
            continue # A perda de energia é muito alta, pule para o próximo (mais grosso).

        # Se passou nos dois testes, este é o fio mais fino (e leve) que funciona.
        best_fit = {
            "recommended_awg": awg,
            "max_amps_supported": wire_specs["max_amps_chassis"],
            "voltage_drop_volts": calculated_voltage_drop_v,
            "voltage_drop_percent": (calculated_voltage_drop_v / system_voltage) * 100,
            "total_resistance_ohm": total_resistance,
            "error": None
        }
        break # Encontramos a melhor opção, não precisa continuar.

    if best_fit:
        return best_fit
    else:
        # Se nenhum fio no nosso banco de dados aguentou a corrente
        return {"error": f"Nenhum fio no banco de dados suporta {max_current_amps:.1f}A. "
                         f"Considere usar fios paralelos ou um fio de bitola menor que 10 AWG."}