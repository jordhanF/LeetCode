"""
🎯 REVERSE STRING (LeetCode #344)
=================================
Dificuldade: 🟢 Fácil
Tópicos: Two Pointers, String

📝 PROBLEMA
-----------
Escreva uma função que inverte uma string. O input é dado como um array 
de caracteres `s`.

Você DEVE fazer isso IN-PLACE (modificando o array original) com O(1) 
de memória extra.

📌 EXEMPLOS
-----------
Exemplo 1:
    Input: s = ["h", "e", "l", "l", "o"]
    Output: ["o", "l", "l", "e", "h"]

Exemplo 2:
    Input: s = ["H", "a", "n", "n", "a", "h"]
    Output: ["h", "a", "n", "n", "a", "H"]

🚧 RESTRIÇÕES
-------------
- 1 <= s.length <= 10^5
- s[i] é um caractere ASCII printável

💡 DICAS
--------
1. "In-place" significa que você não pode criar outro array/string

2. Pense em dois ponteiros: um no início, um no fim

3. O que acontece quando os ponteiros se encontram?

🎨 VISUALIZAÇÃO
---------------
s = ["h", "e", "l", "l", "o"]
     ↑                   ↑
    left               right

Passo 1: Troca s[0] ↔ s[4] → ["o", "e", "l", "l", "h"]
Passo 2: Troca s[1] ↔ s[3] → ["o", "l", "l", "e", "h"]
Passo 3: left >= right, para!

⏱️ COMPLEXIDADE ESPERADA
------------------------
- Tempo: O(n) - visitamos cada elemento uma vez
- Espaço: O(1) - apenas variáveis para os ponteiros
"""

from typing import List


def reverse_string(s: List[str]) -> None:
    """
    Inverte o array de caracteres in-place.
    
    Args:
        s: Lista de caracteres a ser invertida
        
    Returns:
        None (modifica s in-place)
    """
    # 🚀 SEU CÓDIGO AQUI
    # Dica: Use dois ponteiros, um em cada extremidade
    pass


# ============================================================================
# 🧪 TESTES
# ============================================================================

def test_reverse_string():
    # Teste 1: Caso básico ímpar
    s1 = ["h", "e", "l", "l", "o"]
    reverse_string(s1)
    assert s1 == ["o", "l", "l", "e", "h"], f"Teste 1 falhou: {s1}"
    
    # Teste 2: Caso par
    s2 = ["H", "a", "n", "n", "a", "h"]
    reverse_string(s2)
    assert s2 == ["h", "a", "n", "n", "a", "H"], f"Teste 2 falhou: {s2}"
    
    # Teste 3: Um caractere
    s3 = ["a"]
    reverse_string(s3)
    assert s3 == ["a"], f"Teste 3 falhou: {s3}"
    
    # Teste 4: Dois caracteres
    s4 = ["a", "b"]
    reverse_string(s4)
    assert s4 == ["b", "a"], f"Teste 4 falhou: {s4}"
    
    # Teste 5: Com espaços e números
    s5 = ["1", " ", "2", " ", "3"]
    reverse_string(s5)
    assert s5 == ["3", " ", "2", " ", "1"], f"Teste 5 falhou: {s5}"
    
    print("✅ Todos os testes passaram! Parabéns! 🎉")


if __name__ == "__main__":
    test_reverse_string()


# ============================================================================
# 📚 SOLUÇÃO
# ============================================================================
"""
def reverse_string_solution(s: List[str]) -> None:
    left, right = 0, len(s) - 1
    
    while left < right:
        # Troca os elementos
        s[left], s[right] = s[right], s[left]
        
        # Move os ponteiros
        left += 1
        right -= 1

💭 ANÁLISE:
- Cada elemento é visitado no máximo uma vez
- Apenas duas variáveis extras (ponteiros)
- Técnica "Two Pointers" é muito comum!

🔑 PADRÃO APRENDIDO:
"Preciso processar um array das duas pontas"
→ Use dois ponteiros convergindo ao centro

VARIAÇÕES COMUNS:
- Inverter palavras em uma frase
- Verificar palíndromo
- Encontrar par com soma específica em array ordenado
"""
