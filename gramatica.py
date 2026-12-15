# Cada alternativa é uma produção; <Nome> representa um não terminal.
DADOS = {
 'fantasia': ('uma jovem maga','um reino distante','O sino de cristal','um sino que protegia a cidade havia perdido a voz','uma guardiã da biblioteca','uma partitura escondida em um livro','a torre onde o sino repousava','tocar a melodia esquecida','o sino voltou a soar e a névoa que cercava a cidade se dissipou'),
 'aventura': ('uma exploradora','uma cidade costeira','O mapa das marés','uma embarcação desaparecera perto dos recifes','um velho pescador','um mapa com as horas das marés','uma gruta acessível apenas na maré baixa','seguir as marcas do mapa antes que a água subisse','a tripulação foi encontrada e conduzida de volta ao porto'),
 'terror': ('uma estudante','uma vila isolada','A voz atrás da parede','uma voz repetia nomes dentro de uma casa vazia','uma vizinha que conhecia a casa','uma gravação que revelava a origem da voz','um quarto escondido atrás de uma estante','desligar o aparelho que reproduzia a gravação','a voz cessou, mas uma última batida veio de dentro da parede'),
 'romance': ('uma escritora','uma cidade litorânea','Cartas ao entardecer','uma carta de despedida apareceu sem assinatura','uma amiga que trabalhava no correio','um envelope com o endereço do remetente','um café onde duas pessoas costumavam se encontrar','conversar com o remetente sobre os sentimentos que ambos haviam escondido','os dois decidiram recomeçar, sem promessas impossíveis e sem esconder o que sentiam')
}

def criar_gramatica(genero, personagem='', lugar='', tamanho='media'):
    p,l,t,c,aliado,pista,destino,acao,fim = DADOS[genero]
    corpo = '<Titulo>\n\n<I>\n\n<C>\n\n<A>\n\n<R>'
    if tamanho in ('media','longa'):
        corpo = corpo.replace('<A>', '<Encontro>\n\n<A>\n\n<Duvida>')
    if tamanho == 'longa':
        corpo = corpo.replace('<Duvida>', '<Obstaculo>\n\n<Duvida>\n\n<Decisao>').replace('<R>', '<R>\n\n<Epilogo>')
    return {
      'S':[corpo], 'Titulo':[t, 'O segredo de uma tarde', 'Antes do último adeus'],
      'P':[personagem or p], 'L':[lugar or l],
      'I':['Em <L>, vivia <P>. <Rotina> <Pressagio>', 'Pouca gente em <L> conhecia a verdadeira história de <P>. <Rotina> <Pressagio>'],
      'Rotina':['Os dias seguiam um ritmo tranquilo, entre pequenas tarefas e conversas familiares.', 'A rotina parecia previsível, e os planos para o futuro raramente mudavam.'],
      'Pressagio':['Naquela manhã, porém, uma notícia interrompeu a tranquilidade.', 'Tudo mudou quando uma notícia inesperada chegou.'],
      'C':[f'A notícia era inquietante: {c}. A princípio, parecia melhor deixar o assunto para outra pessoa. Mas a curiosidade venceu o medo, e a busca por respostas começou.'],
      'Encontro':[f'No caminho, surgiu uma ajuda inesperada: {aliado}. “Nem tudo é o que parece”, disse a pessoa, antes de revelar uma pista: {pista}. A conversa mudou o rumo da investigação.'],
      'A':[f'A busca levou a {destino}. <Ambiente> Ali, ficou claro que seria preciso {acao}. Não havia certeza de que o plano daria certo.'],
      'Ambiente':['O silêncio tornava cada pequeno ruído impossível de ignorar.', 'Por alguns instantes, o mundo lá fora pareceu distante.'],
      'Obstaculo':['A primeira tentativa fracassou. O tempo passou, e a frustração quase levou ao abandono do plano. Foi necessário observar os detalhes novamente, sem repetir os mesmos erros.'],
      'Duvida':['“E se não der certo?”, surgiu a pergunta. A resposta não veio imediatamente. Depois de alguns minutos de hesitação, a decisão foi seguir em frente, mesmo sem garantias.', 'Havia uma escolha difícil: voltar à segurança da rotina ou enfrentar o desconhecido. A segunda opção venceu, não por falta de medo, mas pela vontade de descobrir a verdade.'],
      'Decisao':['Dessa vez, cada passo foi dado com cuidado. As lembranças do caminho percorrido ajudaram a perceber o que antes havia passado despercebido. O plano finalmente pôde ser colocado em prática.'],
      'R':[f'Quando chegou o momento decisivo, o plano foi executado: {fim}. <Reflexao>'],
      'Reflexao':['A experiência deixou uma certeza: algumas decisões mudam para sempre a maneira de enxergar o mundo.', 'Nada voltaria a ser exatamente como antes, e talvez fosse justamente isso que tornava aquela jornada inesquecível.'],
      'Epilogo':['Dias depois, a rotina retornou aos poucos. Ainda havia perguntas sem resposta, mas a lembrança daquela jornada permanecia viva. E, sempre que alguém perguntava como tudo havia começado, a história era contada mais uma vez.']
    }
