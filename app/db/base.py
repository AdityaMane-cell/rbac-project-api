from sqlalchemy.orm import DeclarativeBase

# creating a local registry for schema(to contain metadata)
class Base(DeclarativeBase):
    pass