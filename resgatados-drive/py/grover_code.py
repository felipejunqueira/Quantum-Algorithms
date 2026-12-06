# ==============================================================================
# ALGORITMO DE GROVER: Busca pelo estado marcado |0101> em 4 Qubits
# ==============================================================================

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.circuit.library import ZGate
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# PASSO 1: Construção do Oráculo de Fase
# Objetivo: Identificar o estado alvo |0101> e inverter sua fase (multiplicar sua amplitude por -1).
oraculo = QuantumCircuit(4, name="Oraculo")

# Preparação para porta multicontrolada:
# A porta MCZ (abaixo) atua apenas quando todos os qubits são '1' (|1111>).
# Como nosso alvo é |0101>, aplicamos portas X nas posições que são '0'
# para transformá-las temporariamente em '1'.
oraculo.x([1, 3])

# Operação Z multicontrolada:
# Realiza a inversão de fase no estado (que agora está temporariamente como |1111>).
porta_mcz = ZGate().control(3)
oraculo.append(porta_mcz, [0, 1, 2, 3])

# Restauração da base (Descomputação):
# Revertemos as portas X aplicadas anteriormente para retornar as amplitudes aos estados corretos.
oraculo.x([1, 3])

# PASSO 2: Construção do Operador de Difusão
# Objetivo: Amplificar a amplitude (probabilidade) do estado que teve a fase invertida
# e diminuir a dos demais. Isso equivale matematicamente a uma reflexão em torno da média.
difusor = QuantumCircuit(4, name="Difusor")
difusor.h([0, 1, 2, 3])
difusor.x([0, 1, 2, 3])
difusor.append(porta_mcz, [0, 1, 2, 3])
difusor.x([0, 1, 2, 3])
difusor.h([0, 1, 2, 3])

# PASSO 3: Montagem do Circuito Completo
circuito_grover = QuantumCircuit(4, 4)

# Inicialização: Coloca todos os qubits em uma superposição uniforme
# (todos os estados começam com a exata mesma probabilidade de serem medidos).
circuito_grover.h([0, 1, 2, 3])

# Iterações de amplificação de amplitude:
# O número ótimo de repetições para N elementos é aproximadamente (pi/4) * sqrt(N).
# Para 4 qubits (N=16), sqrt(16) = 4. Então (pi/4) * 4 aprox 3 iterações.
numero_iteracoes = 3
for rodada in range(numero_iteracoes):
    circuito_grover.append(oraculo.to_instruction(), [0, 1, 2, 3])
    circuito_grover.append(difusor.to_instruction(), [0, 1, 2, 3])

# Medição para extrair a resposta colapsando os qubits na base computacional clássica.
circuito_grover.measure([0, 1, 2, 3], [0, 1, 2, 3])

simulador = AerSimulator()
resultados = simulador.run(transpile(circuito_grover, simulador), shots=1024).result().get_counts()

resposta_vencedora = max(resultados, key=resultados.get)
print("Resultados da Simulação:", resultados)
print(f"Estado Marcado Encontrado: |{resposta_vencedora}> (Decimal: {int(resposta_vencedora, 2)})")

display(circuito_grover.draw('mpl', style="iqp"))
display(plot_histogram(resultados, title="Algoritmo de Grover: Amplificação de Amplitude"))

# Fonte: Grover, L. K. (1996). A fast quantum mechanical algorithm for database search. STOC '96.
