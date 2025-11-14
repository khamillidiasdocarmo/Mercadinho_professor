fornecedores = []

id_fornecedores = 1

def cadastrar_fornecedores(nome:str,cnpj:str,telefone:str):

 global id_fornecedores
 novo_fornecedor ={
  "id":id_fornecedores,

  "nome":nome,
  "cnpj":cnpj,
  "telefone": telefone
 }
 fornecedores.append(novo_fornecedor)  

 id_fornecedores= id_fornecedores+ 1 

 print(novo_fornecedor)


def atualizar_fornecedores(nome:str):
 
 for i in fornecedores:
  print(f"id:{i['id']}nome:{i['nome']},cnpj:{i['cnpj']}")
 

cadastrar_fornecedores('francisco','14142241/00001-25','(65)98119-6917')
cadastrar_fornecedores('khamilli','14142241/00001-35','(65)98119-4428')
atualizar_fornecedores()