import unittest
from gramatica import DADOS, criar_gramatica
from gerador import gerar
from main import app

class TestStoryGen(unittest.TestCase):
    def test_generos(self):
        for genero in DADOS:
            for _ in range(30):
                d=gerar(criar_gramatica(genero))
                self.assertNotIn('<',d['historia'])
                self.assertEqual(d['historia'],d['passos'][-1]['forma'])
                def folhas(n):
                    return n['texto'] if n['terminal'] else ''.join(map(folhas,n['filhos']))
                self.assertEqual(folhas(d['arvore']),d['historia'])
    def test_personalizacao(self):
        d=gerar(criar_gramatica('fantasia','Alex','Recife'))
        self.assertIn('Alex',d['historia']); self.assertIn('Recife',d['historia'])
    def test_api(self):
        c=app.test_client()
        self.assertEqual(c.get('/').status_code,200)
        self.assertEqual(c.post('/gerar',json={'genero':'terror'}).status_code,200)
        self.assertEqual(c.post('/gerar',json={'genero':'invalido'}).status_code,400)
        self.assertEqual(c.post('/gerar',json={'genero':'terror','personagem':'<S>'}).status_code,400)
if __name__=='__main__': unittest.main()
