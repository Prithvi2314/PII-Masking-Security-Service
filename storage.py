
import sqlite3
import json
from pathlib import Path
from security import EncryptionManager


class MappingStorage:

    def __init__(self, database_path="data/pii_mappings.db"):
        self.database_path = Path(database_path)
        self.database_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.security = EncryptionManager()

        self.create_table()

    def get_connection(self):
        return sqlite3.connect(self.database_path)

    def create_table(self):
        with self.get_connection() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS pii_mappings (
                    document_id TEXT PRIMARY KEY,
                    mappings BLOB NOT NULL
                )
            """)

    def save_mapping(self, document_id, mappings):

        # Convert mapping into JSON
        json_data = json.dumps(mappings)

        # Encrypt before storing
        encrypted_data = self.security.encrypt(json_data)

        with self.get_connection() as connection:
            connection.execute("""
                INSERT OR REPLACE INTO pii_mappings
                (document_id, mappings)
                VALUES (?, ?)
            """, (document_id, encrypted_data))

    def get_mapping(self, document_id):

        with self.get_connection() as connection:
            result = connection.execute("""
                SELECT mappings
                FROM pii_mappings
                WHERE document_id = ?
            """, (document_id,)).fetchone()

        if result:
            # Decrypt retrieved mapping
            decrypted_data = self.security.decrypt(result[0])

            return json.loads(decrypted_data)

        return {}

    def delete_mapping(self, document_id):

        with self.get_connection() as connection:
            connection.execute("""
                DELETE FROM pii_mappings
                WHERE document_id = ?
            """, (document_id,))
