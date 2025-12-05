"""
🎯 VALID PARENTHESES (LeetCode #20)
===================================
Dificuldade: 🟢 Fácil
Tópicos: String, Stack

📝 PROBLEMA
-----------
Dada uma string contendo apenas os caracteres '(', ')', '{', '}', '[' e ']',
determine se a string é válida.

Uma string é VÁLIDA se:
1. Parênteses abertos são fechados pelo mesmo tipo
2. Parênteses abertos são fechados na ordem correta
3. Cada parêntese fechado tem um correspondente aberto do mesmo tipo

📌 EXEMPLOS
-----------
Exemplo 1:
    Input: s = "()"
    Output: True

Exemplo 2:
    Input: s = "()[]{}"
    Output: True

Exemplo 3:
    Input: s = "(]"
    Output: False

Exemplo 4:
    Input: s = "([)]"
    Output: False

Exemplo 5:
    Input: s = "{[]}"
    Output: True

🎨 VISUALIZAÇÃO
---------------
s = "{[]}"

Passo 1: '{' → push → stack = ['{']
Passo 2: '[' → push → stack = ['{', '[']
Passo 3: ']' → pop '[', match? ✓ → stack = ['{']
Passo 4: '}' → pop '{', match? ✓ → stack = []

Stack vazio no final = VÁLIDO ✓

s = "([)]"

Passo 1: '(' → push → stack = ['(']
Passo 2: '[' → push → stack = ['(', '[']
Passo 3: ')' → pop '[', match com ')'? ✗ → INVÁLIDO!

💡 DICAS
--------
1. Use uma STACK para guardar os parênteses abertos

2. Quando encontrar um fechado, verifique se o topo da stack é o par

3. No final, a stack deve estar vazia

4. Dica de implementação: use um dicionário para mapear pares

⏱️ COMPLEXIDADE ESPERADA
------------------------
- Tempo: O(n)
- Espaço: O(n) no pior caso
"""

def is_valid(s: str) -> bool:
    """
    Verifica se os parênteses estão balanceados.
    """
    # 🚀 SEU CÓDIGO AQUI
    # Dica: Use uma lista como stack (append e pop)
    pass


# ============================================================================
# 🧪 TESTES
# ============================================================================

def test_is_valid():
    assert is_valid("()") == True
    assert is_valid("()[]{}") == True
    assert is_valid("(]") == False
    assert is_valid("([)]") == False
    assert is_valid("{[]}") == True
    assert is_valid("") == True
    assert is_valid("[") == False
    assert is_valid("(((())))") == True
    assert is_valid("((())") == False
    
    print("✅ Todos os testes passaram!")


if __name__ == "__main__":
    test_is_valid()


# ============================================================================
# 📚 SOLUÇÃO
# ============================================================================
"""
def is_valid_solution(s: str) -> bool:
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in pairs:  # É um fechamento
            # Verifica se stack tem o par correspondente no topo
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
        else:  # É uma abertura
            stack.append(char)
    
    return len(stack) == 0  # Stack deve estar vazio

💭 ANÁLISE:
- Cada caractere é processado uma vez: O(n)
- Stack pode crescer até n/2 elementos: O(n) espaço

🔑 PADRÃO APRENDIDO:
"Verificar correspondência/balanceamento de pares"
→ Use Stack para rastrear elementos abertos
"""
