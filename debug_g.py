import os
import psycopg2
from psycopg2.extensions import make_dsn

params = dict(
    dbname="mydatabase",
    user="myuser",
    password="mypassword",
    host="localhost",
    port="5432",
)

dsn = make_dsn(**params)

print("DSN repr:", repr(dsn))
print("DSN length:", len(dsn))

# Affiche les variables d'environnement PG* (même si tu penses ne pas en avoir)
pg_env = {k: v for k, v in os.environ.items() if k.upper().startswith("PG")}
print("PG env:", pg_env)

# Puis seulement après on tente la connexion (ça va crasher comme avant)
conn = psycopg2.connect(dsn)
