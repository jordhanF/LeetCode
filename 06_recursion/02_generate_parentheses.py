"""
🎯 GENERATE PARENTHESES (LeetCode #22)
======================================
Dificuldade: 🟡 Médio
Tópicos: String, Backtracking, Recursion

📝 PROBLEMA
-----------
Dado n pares de parênteses, escreva uma função para gerar TODAS as combinações
de parênteses bem formados.

📌 EXEMPLOS
-----------
Exemplo 1:
    Input: n = 3
    Output: ["((()))", "(()())", "(())()", "()(())", "()()()"]

Exemplo 2:
    Input: n = 1
    Output: ["()"]

Exemplo 3:
    Input: n = 2
    Output: ["(())", "()()"]

🎨 VISUALIZAÇÃO - Árvore de Backtracking
----------------------------------------
n = 2, queremos gerar todas combinações válidas

                    ""
                   /
                  (           ← Só podemos adicionar '('
                 / \
               ((   ()        ← Temos escolhas
              /     / \
            (()   ()(  
             |      |
           (())   ()()        ← Resultados válidos!

Regras:
- Podemos adicionar '(' se ainda temos '(' disponíveis (open < n)
- Podemos adicionar ')' se temos mais '(' do que ')' (close < open)

💡 DICAS
--------
1. Use BACKTRACKING - explore todas possibilidades válidas

2. Mantenha contadores: open (quantos '(' usamos) e close (quantos ')' usamos)

3. Condições:
   - Adicionar '(' se open < n
   - Adicionar ')' se close < open

4. Caso base: quando len(current) == 2*n, temos uma combinação completa

⏱️ COMPLEXIDADE
---------------
- Tempo: O(4^n / √n) - número de Catalan
- Espaço: O(n) para a recursão
"""

from typing import List


def generate_parenthesis(n: int) -> List[str]:
    """
    Gera todas as combinações válidas de n pares de parênteses.
    """
    # 🚀 SEU CÓDIGO AQUI
    # Dica: Use uma função auxiliar com backtracking
    pass


# ============================================================================
# 🧪 TESTES
# ============================================================================

def test_generate_parenthesis():
    assert sorted(generate_parenthesis(1)) == ["()"]
    assert sorted(generate_parenthesis(2)) == ["(())", "()()"]
    assert sorted(generate_parenthesis(3)) == [
        "((()))", "(()())", "(())()", "()(())", "()()()"
    ]
    
    # Verificar que todas são válidas
    result = generate_parenthesis(4)
    assert len(result) == 14  # 4º número de Catalan
    
    print("✅ Todos os testes passaram!")


if __name__ == "__main__":
    test_generate_parenthesis()


# ============================================================================
# 📚 SOLUÇÃO
# ============================================================================
"""
def generate_parenthesis_solution(n: int) -> List[str]:
    result = []
    
    def backtrack(current: str, open_count: int, close_count: int):
        # Caso base: string completa
        if len(current) == 2 * n:
            result.append(current)
            return
        
        # Escolha 1: adicionar '(' se possível
        if open_count < n:
            backtrack(current + '(', open_count + 1, close_count)
        
        # Escolha 2: adicionar ')' se possível
        if close_count < open_count:
            backtrack(current + ')', open_count, close_count + 1)
    
    backtrack("", 0, 0)
    return result


💭 PADRÃO DE BACKTRACKING:
1. Definir o ESTADO (current string, contadores)
2. Definir o CASO BASE (quando terminar)
3. Definir as ESCOLHAS válidas
4. EXPLORAR cada escolha recursivamente

🔑 QUANDO USAR BACKTRACKING:
- Gerar TODAS as combinações/permutações
- Encontrar TODAS as soluções de um problema
- Problema tem restrições que eliminam muitas opções
"""
