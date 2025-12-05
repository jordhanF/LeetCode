# 📦 Módulo 05 - Stacks & Queues

## Conceitos Fundamentais

### Stack (Pilha) - LIFO
**Last In, First Out** - O último a entrar é o primeiro a sair.

```
push(4) → [1, 2, 3, 4]    ← topo
pop()   → [1, 2, 3]       retorna 4
peek()  → retorna 3       (sem remover)
```

Casos de uso:
- Desfazer/Refazer (Ctrl+Z)
- Navegação de browser (voltar/avançar)
- Parsing de expressões matemáticas
- Validação de parênteses

### Queue (Fila) - FIFO
**First In, First Out** - O primeiro a entrar é o primeiro a sair.

```
enqueue(4) → [1, 2, 3, 4]    frente ←
dequeue()  → [2, 3, 4]       retorna 1
```

Casos de uso:
- Fila de impressão
- BFS (Busca em Largura)
- Buffer de tarefas
- Sistema de mensagens

## Exercícios

| # | Problema | Estrutura | Conceito |
|---|----------|-----------|----------|
| 1 | Valid Parentheses | Stack | Balanceamento |
| 2 | Min Stack | Stack | Design |
| 3 | Implement Queue using Stacks | Stack→Queue | Conversão |
