import pandas as pd
import os

class ServoLogic:
    """
    Backend para servos que carrega seus dados de um arquivo Excel
    e recomenda o servo mais LEVE que atende aos requisitos de torque.
    """
    def __init__(self, excel_filepath='servos.xlsx'):
        self.servo_database = self._load_servos_from_excel(excel_filepath)

    def _load_servos_from_excel(self, filepath):
        try:
            if not os.path.exists(filepath):
                print(f"AVISO: Arquivo de banco de dados '{filepath}' não encontrado. A lista de servos estará vazia.")
                return []

            dataframe = pd.read_excel(filepath)
            print(f"Banco de dados de servos carregado com sucesso de '{filepath}'.")
            return dataframe.to_dict(orient='records')

        except Exception as e:
            print(f"ERRO: Falha ao carregar ou processar o arquivo Excel '{filepath}'. Detalhe: {e}")
            return []

    def calculate_requirements(self, hinge_moment, linkage_distance_mm, safety_factor):
        if linkage_distance_mm <= 0:
            raise ValueError("A distância da linkagem deve ser maior que zero.")
        
        required_torque_nm = hinge_moment * safety_factor
        return {
            "required_torque_nm": required_torque_nm,
            "torque_kgcm": required_torque_nm * 10.1972,
        }

    def get_recommendations(self, required_torque_nm, voltage):
        """
        Filtra os servos por torque e depois os ordena pelo mais leve primeiro.
        """
        if not self.servo_database:
            return []

        required_torque_kgcm = required_torque_nm * 10.1972
        torque_column = "torque_6v0" if voltage == "6.0V" else "torque_4v8"
        
        # 1. Filtra para encontrar todos os servos que atendem ao torque mínimo.
        #    Esta parte permanece a mesma.
        recommendations = [s for s in self.servo_database if s.get(torque_column, 0) >= required_torque_kgcm]
        
        # -------------------------------------------------------------------
        # --- ALTERAÇÃO NA LÓGICA DE ORDENAÇÃO ---
        # A linha antiga ordenava por torque (do maior para o menor):
        # recommendations.sort(key=lambda x: x.get(torque_column, 0), reverse=True)

        # A nova linha ordena por peso (do menor para o maior - mais leve primeiro).
        # Usamos .get('weight', 999) para evitar erros se algum servo na planilha
        # não tiver um peso definido, colocando-o no final da lista.
        recommendations.sort(key=lambda x: x.get('weight', 999))
        # -------------------------------------------------------------------
        
        return recommendations