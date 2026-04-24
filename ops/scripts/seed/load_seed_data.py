from database.session import Base, engine, SessionLocal
from database.models import core  # noqa
from database.seeds.load import seed_database
Base.metadata.create_all(bind=engine)
with SessionLocal() as db:
    seed_database(db)
print("ARGUS seed data loaded")
