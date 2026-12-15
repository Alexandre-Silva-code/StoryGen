import random
import re

PADRAO = re.compile(r'<([A-Za-z]+)>')

def gerar(gramatica, inicio='S', limite=500):
    """Derivação mais à esquerda, com escolha aleatória de produção."""
    raiz = {'texto': inicio, 'terminal': False, 'filhos': []}
    fronteira = [raiz]
    passos = [{'regra': 'Símbolo inicial', 'forma': f'<{inicio}>'}]
    for _ in range(limite):
        indice = next((i for i,n in enumerate(fronteira) if not n['terminal']), None)
        if indice is None:
            return {'historia': ''.join(n['texto'] for n in fronteira), 'passos': passos, 'arvore': raiz, 'gramatica': gramatica}
        no = fronteira[indice]
        simbolo = no['texto']
        producao = random.choice(gramatica[simbolo])
        filhos = []
        pos = 0
        for m in PADRAO.finditer(producao):
            if m.start() > pos:
                filhos.append({'texto': producao[pos:m.start()], 'terminal': True, 'filhos': []})
            filhos.append({'texto': m.group(1), 'terminal': False, 'filhos': []})
            pos = m.end()
        if pos < len(producao):
            filhos.append({'texto': producao[pos:], 'terminal': True, 'filhos': []})
        no['filhos'] = filhos
        fronteira[indice:indice+1] = filhos
        forma = ''.join(n['texto'] if n['terminal'] else '<'+n['texto']+'>' for n in fronteira)
        passos.append({'regra': simbolo+' → '+(producao or 'ε'), 'forma': forma})
    raise ValueError('Limite de derivações atingido.')
