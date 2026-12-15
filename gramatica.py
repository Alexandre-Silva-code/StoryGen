# Não terminais são identificados por <nome>; os demais textos são terminais.
DADOS = {
 'fantasia': [['um mago','uma princesa','um cavaleiro'],['um reino distante','uma floresta encantada','um castelo'],['uma maldição ameaçou o lugar','um dragão apareceu','um artefato desapareceu'],['encontrou um amuleto mágico','recebeu ajuda de uma fada','decifrou um feitiço'],['a paz foi restaurada','a ameaça foi vencida','uma nova era começou']],
 'aventura': [['uma exploradora','um pirata','um arqueólogo'],['uma ilha misteriosa','uma cidade perdida','uma montanha'],['um mapa desapareceu','uma tempestade surgiu','uma passagem foi bloqueada'],['encontrou uma rota secreta','decifrou um enigma','reuniu uma equipe'],['a expedição terminou em segurança','uma grande descoberta foi feita','o mistério foi resolvido']],
 'terror': [['uma estudante','um detetive','um viajante'],['uma mansão abandonada','uma vila isolada','uma floresta sombria'],['vozes ecoaram na escuridão','as luzes se apagaram','uma sombra apareceu'],['encontrou um diário antigo','descobriu uma saída secreta','investigou os ruídos'],['o mistério foi revelado','o perigo finalmente passou','a noite terminou em silêncio']],
 'romance': [['uma escritora','um músico','uma artista'],['uma pequena cidade','Paris','uma cidade litorânea'],['um encontro inesperado mudou tudo','uma carta misteriosa chegou','um antigo amor reapareceu'],['decidiu revelar seus sentimentos','preparou uma surpresa','marcou um encontro'],['uma linda história de amor começou','o casal encontrou a felicidade','uma nova vida começou']]
}

def criar_gramatica(genero, personagem='', lugar=''):
    p,l,c,a,r = DADOS[genero]
    return {'S':['<I> <C> <A> <R>'], 'I':['Era uma vez <P>, que vivia em <L>.'], 'P':[personagem] if personagem else p, 'L':[lugar] if lugar else l, 'C':['Certo dia, <Problema>.'], 'Problema':c, 'A':['Diante disso, <Acao>.'], 'Acao':a, 'R':['No final, <Final>.'], 'Final':r}
