from sqlalchemy import create_engine
import pandas as pd 


host = 'localhost' #127.0.0.1
user = 'root'
password = ''
database = 'bd_mod02_aula3'


# URL DE CONEXÃO

engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

query = '''
    SELECT produto, `Custo Unitario`
    FROM cadastro_produtos
    WHERE `Custo Unitario` > 200; 

'''
query2 = '''
    SELECT * FROM cadastro_produtos
    FROM marca = 'hastag'
    AND `preço unitario` < 25;

'''



# RECEBENDO OS DADOS
df_produtos = pd.read_sql(query, engine)
print(df_produtos)


