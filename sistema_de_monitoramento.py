# Limites de operação do motor (em °C)
TEMP_ALERTA = 80.0
TEMP_CRITICA = 100.0


def verificar_motor():
    print("=== MONITOR DE TEMPERATURA DO MOTOR ===")

    while True:
        entrada = input(
            "\nDigite a temperatura atual do motor em °C (ou 'sair'): "
        ).strip().lower()

        if entrada == "sair":
            print("Encerrando monitoramento.")
            break

        try:
            temperatura = float(entrada)

            if temperatura >= TEMP_CRITICA:
                print(
                    f"🚨 PERIGO ({temperatura}°C): "
                    "Temperatura crítica! Desligar o motor imediatamente."
                )

            elif temperatura >= TEMP_ALERTA:
                print(
                    f"⚠️ ALERTA ({temperatura}°C): "
                    "Motor aquecendo acima do normal. Verificar ventilação."
                )

            else:
                print(
                    f"✅ NORMAL ({temperatura}°C): "
                    "Motor operando em temperatura segura."
                )

        except ValueError:
            print("❌ Valor inválido. Digite apenas números (ex: 75.5).")


if __name__ == "__main__":
    verificar_motor()