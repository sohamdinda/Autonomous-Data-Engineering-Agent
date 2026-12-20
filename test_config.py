from adea.core.config import (
    PROJECT_NAME,
    VERSION,
    ENVIRONMENT,
    DEBUG,
    DATABASE_HOST,
    DATABASE_PORT,
    QDRANT_HOST,
    QDRANT_PORT,
)

print("Project:", PROJECT_NAME)
print("Version:", VERSION)
print("Environment:", ENVIRONMENT)
print("Debug:", DEBUG)

print("\nDatabase Configuration")
print("Host:", DATABASE_HOST)
print("Port:", DATABASE_PORT)

print("\nQdrant Configuration")
print("Host:", QDRANT_HOST)
print("Port:", QDRANT_PORT)