from sqlmodel import SQLModel, create_engine

# Caminho do banco SQLite (na raiz do projeto)
DATABASE_URL = "sqlite:///data.db"

# Cria a conexão com o banco
engine = create_engine(DATABASE_URL, echo=True)
# echo=True mostra as queries no terminal (útil pra debug)

def init_db():
    """Cria todas as tabelas no banco de dados."""
    # Import dentro da função pra evitar import circular
    from core.models import Company, Contact, Interaction
    SQLModel.metadata.create_all(engine)
