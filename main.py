from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List  

import tabelas
import schemas
from database import engine, get_db, Base

# Cria as tabelas no banco de dados seguindo o que está no modelos.py
tabelas.Base.metadata.create_all(bind=engine)

app = FastAPI()

# --- CRUD PARA MARCAS ---

@app.post("/marcas", response_model=schemas.Marca)   # crio um endpoint, depois a chave de acesso, usei o reponse_model para devolver apenas aquilo que consta no schemas Marca (id, nome e pais)
def criar_marca(marca_do_usuario: schemas.MarcaCreate, db: Session = Depends(get_db)): #função para criar uma nova coluna, usa uma variavel do arquivo modelo para guardar as informaçoes do schemas e depois falo que a variável db vai se comportar como uma Session
    # MAPEAMENTO: 
    # nome_marca (banco) recebe marca (schema)
    # pais_carro (banco) recebe pais (schema)
    nova_marca = tabelas.Marca(                    # crio uma variável para guardar a informação do schema Marca no molde Marca do arquivo modelos.py
        nome_marca=marca_do_usuario.marca,         # agora eu posso guardar as informações dos schemas na variável molde(modelos.py), nessa linha eu pego a variavel nome_marca do modelos.py e guardo uma variável com a informação da marca nos schemas
        pais_carro=marca_do_usuario.pais           # mesma coisa de cima mas com pais
    )
    db.add(nova_marca)      # como a variável db tem a configuração de uma sessão, eu posso adicionar ela apenas com um .add (é como se fosse um append numa lista, mas nesse caso apenas deixa na fila de espera)
    db.commit()             # fazendo o check point e finalmente salvando os dados 
    db.refresh(nova_marca)  # atualizando o banco de dados
    return nova_marca       # retornando a mudança para ver se a variável foi criada 

@app.get("/marcas/", response_model=List[schemas.Marca])     # endpoint para mostrar dados, chave de acesso, response_model para ter um segurança devolvendo apenas oq consta nos schemas, aqui está entre [] pois vai entregar os schemas ordenados para o usuário
def listar_marcas(db: Session = Depends(get_db)):
    return db.query(tabelas.Marca).all()   # estou mostrando minha variável que guarda o banco de dados (db), uso o query para mostrar os dados da forma que estão no modelos.py na tabela Marcas e o .all para mostra tudo 

@app.put("marcas/{marcas_id}", response_model=schemas.Marca)
def atualizar_marca(marca_id: int,marca_atualizada: schemas.MarcaCreate, db: Session = Depends(get_db)):

    db_marca = db.query(tabelas.Marca).filter(tabelas.Marca.id == marca_id).first()

    if db_marca is None:
        raise HTTPException(status_code=404, detail="Marca não encontrada para atualização")
    
    db_marca.nome_marca = marca_atualizada.marca
    db_marca.pais_carro = marca_atualizada.pais
    
    db.commit()
    db.refresh(db_marca)
    return db_marca


@app.delete("/marcas/{marca_id}")
def deletar_marca(marca_id: int, db: Session = Depends(get_db)):
    db_marca = db.query(tabelas.Marca).filter(tabelas.Marca.id == marca_id).first()
    
    if db_marca is None:
        raise HTTPException(status_code=404, detail="Marca não encontrada para exclusão")
    
    db.delete(db_marca)
    db.commit()
    return {"mensagem": "Marca deletada com sucesso"}





# --- CRUD PARA MODELOS ---

@app.post("/modelos", response_model=schemas.Modelo)
def criar_modelo(modelo_do_usuario: schemas.ModeloCreate, db: Session = Depends(get_db)):
    # MAPEAMENTO DETALHADO:
    # Lado esquerdo = Nomes no modelos.py (Banco)
    # Lado direito = Nomes no schemas.py (O que o usuário enviou)
    novo_modelo = tabelas.Modelo(         # crio uma variável para guardar a informação do schema Modelo no molde modelo do arquivo modelos.py
        nome_modelo = modelo_do_usuario.modelo, # mesma coisa de antes, pego a variável do modelos.py e guardo uma outra variável com a infor
        ano_modelo  = modelo_do_usuario.ano,
        preco_modelo = modelo_do_usuario.preco,
        id_marcas    = modelo_do_usuario.id_marcas
    )
    db.add(novo_modelo)   # processo de deixar na fila para salvar, salvar, atualizar e mostrar a variável 
    db.commit()
    db.refresh(novo_modelo)
    return novo_modelo

@app.get("/modelos", response_model=List[schemas.Modelo])
def listar_modelos(db: Session = Depends(get_db)):
    # Note que aqui usamos modelos.Modelo (nome da classe no modelos.py)
    return db.query(tabelas.Modelo).all()

@app.get("/modelos/{modelo_id}", response_model=schemas.Modelo)                 # aqui muda, agora eu preciso passar um modo para o usuário digitar a chave primária(id) da coluna que ele quer ver, então para isso eu crio um variável de busca chamada {modelos.id}
def obter_modelo(modelo_id: int, db: Session = Depends(get_db)):
    # Busca pelo 'id' real que está no banco de dados
    db_modelo = db.query(tabelas.Modelo).filter(tabelas.Modelo.id == modelo_id).first()
    
    if db_modelo is None:
        raise HTTPException(status_code=404, detail="Modelo não encontrado")
    
    return db_modelo

@app.put("/modelos/{modelo_id}", response_model=schemas.Modelo)
def atualizar_modelo(modelo_id:int, modelo_atualizado=schemas.ModeloCreate, db: Session = Depends(get_db)):

    db_modelo = db.query(tabelas.Modelo).filter(tabelas.Modelo.id == modelo_id).first()

    if db_modelo is None:
        raise HTTPException(status_code=404, detail="Modelo não encontrado para atualização")
    
    db_modelo.nome_modelo = modelo_atualizado.modelo # à esquerda do . é a variável com o código para filtrar id e comprar com o {modelo_id} e à direita do . é a variável do endpoint com a informação adicionada na class modelo dos schemas
    db_modelo.ano_modelo = modelo_atualizado.ano
    db_modelo.preco_modelo = modelo_atualizado.preco
    db_modelo.id_marcas = modelo_atualizado.id_marcas

    db.commit()  # não dei um add.() pois o put só altera a linha,não adiciona nada 
    db.refresh(db_modelo)
    return db_modelo   

@app.delete("/modelos/{modelo_id}")
def deletar_modelo(modelo_id: int, db: Session = Depends(get_db)):
    db_modelo = db.query(tabelas.Modelo).filter(tabelas.Modelo.id == modelo_id).first()   # estou criando uma variável para guardar um requerimento pelo query na tabelas.py que está carregando a informação do schemas, com o .filter que vai verificar se o id informado pelo usuário é igual à algum id salvo, o primeiro que achar ele devolve
    
    if db_modelo is None: # se não achar o id
        raise HTTPException(status_code=404, detail="Modelo não encontrado para exclusão")
    db.delete(db_modelo)
    db.commit()
    return {"mensagem": "Modelo deletado com sucesso"}