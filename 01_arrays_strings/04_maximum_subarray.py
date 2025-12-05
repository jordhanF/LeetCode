"""
🎯 MAXIMUM SUBARRAY (LeetCode #53)
==================================
Dificuldade: 🟡 Médio
Tópicos: Array, Divide and Conquer, Dynamic Programming

📝 PROBLEMA
-----------
Dado um array de inteiros `nums`, encontre o subarray contíguo 
(contendo pelo menos um número) que tem a maior soma e retorne essa soma.

Um SUBARRAY é uma parte contígua do array.

📌 EXEMPLOS
-----------
Exemplo 1:
    Input: nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    Output: 6
    Explicação: [4, -1, 2, 1] tem a maior soma = 6

Exemplo 2:
    Input: nums = [1]
    Output: 1

Exemplo 3:
    Input: nums = [5, 4, -1, 7, 8]
    Output: 23
    Explicação: [5, 4, -1, 7, 8] (todo o array)

🚧 RESTRIÇÕES
-------------
- 1 <= nums.length <= 10^5
- -10^4 <= nums[i] <= 10^4

💡 DICAS
--------
1. Força bruta: testar todos subarrays possíveis. O(n²) - muito lento!

2. Pense dinamicamente: se você conhece a melhor soma terminando em i-1,
   como calcular a melhor soma terminando em i?

3. Kadane's Algorithm: A cada posição, decida se é melhor:
   - Continuar o subarray anterior (soma_atual + nums[i])
   - Começar um novo subarray (nums[i])

4. Escolha o MÁXIMO entre as duas opções!

🎨 VISUALIZAÇÃO - Kadane's Algorithm
------------------------------------
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

Posição 0: nums[0] = -2
    current_sum = max(-2, 0 + -2) = -2
    max_sum = -2

Posição 1: nums[1] = 1
    current_sum = max(1, -2 + 1) = max(1, -1) = 1  ← Começou novo!
    max_sum = 1

Posição 2: nums[2] = -3
    current_sum = max(-3, 1 + -3) = max(-3, -2) = -2  ← Continuou
    max_sum = 1

Posição 3: nums[3] = 4
    current_sum = max(4, -2 + 4) = max(4, 2) = 4  ← Começou novo!
    max_sum = 4

Posição 4: nums[4] = -1
    current_sum = max(-1, 4 + -1) = max(-1, 3) = 3  ← Continuou
    max_sum = 4

Posição 5: nums[5] = 2
    current_sum = max(2, 3 + 2) = max(2, 5) = 5  ← Continuou
    max_sum = 5

Posição 6: nums[6] = 1
    current_sum = max(1, 5 + 1) = max(1, 6) = 6  ← Continuou
    max_sum = 6  ← NOVO MÁXIMO!

Posição 7: nums[7] = -5
    current_sum = max(-5, 6 + -5) = max(-5, 1) = 1  ← Continuou
    max_sum = 6

Posição 8: nums[8] = 4
    current_sum = max(4, 1 + 4) = max(4, 5) = 5  ← Continuou
    max_sum = 6

Resultado: 6

⏱️ COMPLEXIDADE ESPERADA
------------------------
- Tempo: O(n) - uma passada pelo array
- Espaço: O(1) - apenas duas variáveis
"""

from typing import List


def max_subarray(nums: List[int]) -> int:
    """
    Encontra a soma máxima de um subarray contíguo.
    
    Args:
        nums: Lista de inteiros
        
    Returns:
        A soma máxima encontrada
    """
    # 🚀 SEU CÓDIGO AQUI
    # Dica: Mantenha duas variáveis - soma atual e soma máxima
    pass


# ============================================================================
# 🧪 TESTES
# ============================================================================

def test_max_subarray():
    # Teste 1: Caso do exemplo
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6, "Teste 1 falhou"
    
    # Teste 2: Um elemento
    assert max_subarray([1]) == 1, "Teste 2 falhou"
    
    # Teste 3: Todo positivo
    assert max_subarray([5, 4, -1, 7, 8]) == 23, "Teste 3 falhou"
    
    # Teste 4: Todo negativo
    assert max_subarray([-2, -1, -3]) == -1, "Teste 4 falhou"
    
    # Teste 5: Mistura
    assert max_subarray([1, 2, -1, -2, 2, 1, -2, 1]) == 4, "Teste 5 falhou"
    
    # Teste 6: Zero no meio
    assert max_subarray([-1, 0, -2]) == 0, "Teste 6 falhou"
    
    print("✅ Todos os testes passaram! Parabéns! 🎉")


if __name__ == "__main__":
    test_max_subarray()


# ============================================================================
# 📚 SOLUÇÃO
# ============================================================================
"""
def max_subarray_solution(nums: List[int]) -> int:
    # Inicializa com o primeiro elemento
    current_sum = nums[0]
    max_sum = nums[0]
    
    # Começa do segundo elemento
    for num in nums[1:]:
        # Decisão: começar novo ou continuar?
        current_sum = max(num, current_sum + num)
        
        # Atualiza o máximo global
        max_sum = max(max_sum, current_sum)
    
    return max_sum


💭 ANÁLISE:
- Kadane's Algorithm é um exemplo clássico de Programação Dinâmica
- A decisão local (continuar ou começar novo) leva à solução global
- Não precisa armazenar todo o histórico, apenas o estado atual

🔑 PADRÃO APRENDIDO:
"Encontrar máximo/mínimo em subarray contíguo"
→ Kadane's Algorithm - decisão local em cada posição

VARIAÇÕES:
- Maximum Product Subarray (produto ao invés de soma)
- Maximum Circular Subarray
- K elementos com maior soma
"""
