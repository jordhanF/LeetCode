"""
🎯 LINKED LIST CYCLE (LeetCode #141)
====================================
Dificuldade: 🟢 Fácil
Tópicos: Linked List, Two Pointers

📝 PROBLEMA
-----------
Dada a `head` de uma linked list, determine se a lista tem um CICLO.

Um ciclo existe se um nó pode ser alcançado novamente seguindo os ponteiros `next`.

Retorne True se existe ciclo, False caso contrário.

📌 EXEMPLOS
-----------
Exemplo 1:
    Input: head = [3, 2, 0, -4], pos = 1
    Output: True
    Explicação: Há um ciclo, a cauda conecta ao índice 1
    
    3 → 2 → 0 → -4
        ↑________↓

Exemplo 2:
    Input: head = [1, 2], pos = 0
    Output: True
    
    1 → 2
    ↑___↓

Exemplo 3:
    Input: head = [1], pos = -1
    Output: False (sem ciclo)

🎨 VISUALIZAÇÃO - Floyd's Cycle Detection
-----------------------------------------
Também conhecido como "Tartaruga e Lebre"

slow (tartaruga): move 1 passo por vez
fast (lebre): move 2 passos por vez

Se há ciclo, eventualmente se encontram!
Se não há ciclo, fast chega ao fim (None)

    3 → 2 → 0 → -4
        ↑________↓

    Início: slow=3, fast=3
    Passo 1: slow=2, fast=0
    Passo 2: slow=0, fast=2 (deu a volta!)
    Passo 3: slow=-4, fast=-4 ← ENCONTRO!

💡 DICAS
--------
1. Abordagem simples: usar um Set para guardar nós visitados. O(n) espaço.

2. Abordagem ótima: Fast & Slow pointers. O(1) espaço!

3. Se fast chegar a None, não há ciclo

4. Se slow == fast (depois do início), há ciclo!

⏱️ COMPLEXIDADE ESPERADA
------------------------
- Tempo: O(n)
- Espaço: O(1) com Floyd's algorithm
"""

from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def has_cycle(head: Optional[ListNode]) -> bool:
    """
    Detecta se a linked list tem um ciclo.
    """
    # 🚀 SEU CÓDIGO AQUI
    # Dica: Use dois ponteiros, um rápido e um lento
    pass


# ============================================================================
# 🧪 TESTES
# ============================================================================

def test_has_cycle():
    # Teste 1: Com ciclo
    node1 = ListNode(3)
    node2 = ListNode(2)
    node3 = ListNode(0)
    node4 = ListNode(-4)
    node1.next = node2
    node2.next = node3
    node3.next = node4
    node4.next = node2  # Ciclo!
    assert has_cycle(node1) == True, "Teste 1 falhou"
    
    # Teste 2: Ciclo simples
    node1 = ListNode(1)
    node2 = ListNode(2)
    node1.next = node2
    node2.next = node1  # Ciclo!
    assert has_cycle(node1) == True, "Teste 2 falhou"
    
    # Teste 3: Sem ciclo
    node1 = ListNode(1)
    node2 = ListNode(2)
    node3 = ListNode(3)
    node1.next = node2
    node2.next = node3
    assert has_cycle(node1) == False, "Teste 3 falhou"
    
    # Teste 4: Um nó sem ciclo
    node1 = ListNode(1)
    assert has_cycle(node1) == False, "Teste 4 falhou"
    
    # Teste 5: Lista vazia
    assert has_cycle(None) == False, "Teste 5 falhou"
    
    print("✅ Todos os testes passaram!")


if __name__ == "__main__":
    test_has_cycle()


# ============================================================================
# 📚 SOLUÇÃO
# ============================================================================
"""
def has_cycle_solution(head: Optional[ListNode]) -> bool:
    if not head or not head.next:
        return False
    
    slow = head
    fast = head
    
    while fast and fast.next:
        slow = slow.next        # Move 1 passo
        fast = fast.next.next   # Move 2 passos
        
        if slow == fast:        # Se encontram = ciclo!
            return True
    
    return False  # fast chegou ao fim

💭 POR QUE FUNCIONA?
- Se há ciclo, fast eventualmente "alcança" slow dentro do ciclo
- A distância entre eles diminui 1 a cada iteração
- Então sempre se encontram!

🔑 PADRÃO APRENDIDO:
"Detectar ciclo em estrutura encadeada"
→ Floyd's Cycle Detection (Fast & Slow)
"""
