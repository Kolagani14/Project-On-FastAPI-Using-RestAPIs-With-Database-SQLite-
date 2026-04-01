from sqlmodel import SQLModel, create_engine,Session
sql_url="sqlite:///./tasks.db"
engine=create_engine(sql_url,echo=True)
def get_session():
    with Session(engine) as session:
        yield session