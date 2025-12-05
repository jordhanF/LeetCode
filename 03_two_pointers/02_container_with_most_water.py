"""
🎯 CONTAINER WITH MOST WATER (LeetCode #11)
===========================================
Dificuldade: 🟡 Médio
Tópicos: Array, Two Pointers, Greedy

📝 PROBLEMA
-----------
Dado um array de inteiros `height` de tamanho n, existem n linhas verticais
desenhadas onde a linha i tem seus endpoints em (i, 0) e (i, height[i]).

Encontre duas linhas que, junto com o eixo X, formam um container que 
armazena a maior quantidade de água.

Retorne a quantidade máxima de água que o container pode armazenar.

📌 EXEMPLOS
-----------
Exemplo 1:
    Input: height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    Output: 49
    
    Explicação: As linhas nos índices 1 e 8 (heights 8 e 7) formam
    o container com mais água: min(8, 7) * (8 - 1) = 7 * 7 = 49

Exemplo 2:
    Input: height = [1, 1]
    Output: 1

🎨 VISUALIZAÇÃO
---------------
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]

    |                 |       
    |                 |   |   
    | |               |   |   
    | |       |       |   |   
    | |   |   |       |   |   
    | |   |   |   |   |   |   
    | |   |   |   |   | | |   
  | | | | | | | | |   
  0 1 2 3 4 5 6 7 8

Área = largura × altura
     = (8-1) × min(height[1], height[8])
     = 7 × min(8, 7)
     = 7 × 7 = 49

💡 DICAS
--------
1. Força bruta: testar todos os pares. O(n²) - muito lento!

2. Two pointers: comece com a maior largura possível (left=0, right=n-1)

3. A cada passo, mova o ponteiro da linha MENOR
   (por quê? mover a maior nunca pode aumentar a área!)

4. A altura é limitada pela linha menor: min(height[left], height[right])

⏱️ COMPLEXIDADE ESPERADA
------------------------
- Tempo: O(n)
- Espaço: O(1)
"""

from typing import List


def max_area(height: List[int]) -> int:
    """
    Encontra a área máxima de água que pode ser contida.
    """
    # 🚀 SEU CÓDIGO AQUI
    pass


# ============================================================================
# 🧪 TESTES
# ============================================================================

def test_max_area():
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1
    assert max_area([4, 3, 2, 1, 4]) == 16
    assert max_area([1, 2, 1]) == 2
    
    print("✅ Todos os testes passaram!")


if __name__ == "__main__":
    test_max_area()


# ============================================================================
# 📚 SOLUÇÃO
# ============================================================================
"""
def max_area_solution(height: List[int]) -> int:
    left, right = 0, len(height) - 1
    max_water = 0
    
    while left < right:
        # Calcula área atual
        width = right - left
        h = min(height[left], height[right])
        area = width * h
        
        max_water = max(max_water, area)
        
        # Move o ponteiro da linha menor
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    
    return max_water

💭 POR QUE FUNCIONA?
- Começamos com máxima largura
- Mover a linha maior nunca aumenta a área (altura limitada pela menor)
- Mover a linha menor PODE aumentar a área
- Assim, nunca perdemos a solução ótima!
"""
