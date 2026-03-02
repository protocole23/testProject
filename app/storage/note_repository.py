from typing import List, Tuple

from app.errors.app_errors import ServiceError, ValidationError
from app.storage.db_connection import DbConnection


class NoteRepository:
	"""메모 데이터 저장소."""

	def __init__(self, dbPath: str):
		if dbPath is None or str(dbPath).strip() == "":
			raise ValidationError("dbPath is required")
		self.dbClient = DbConnection(dbPath)
		self._initializeTable()

	def _initializeTable(self) -> None:
		createQuery = (
			"CREATE TABLE IF NOT EXISTS notes "
			"(id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, content TEXT NOT NULL)"
		)
		try:
			self.dbClient.execute(createQuery)
		except Exception as error:
			raise ServiceError(f"failed to initialize notes table: {error}") from error

	def saveNote(self, title: str, content: str) -> None:
		if title is None or content is None:
			raise ValidationError("title/content is required")
		insertQuery = "INSERT INTO notes (title, content) VALUES (?, ?)"
		try:
			self.dbClient.execute(insertQuery, (title, content))
		except Exception as error:
			raise ServiceError(f"failed to save note: {error}") from error

	def listNotes(self) -> List[Tuple[int, str, str]]:
		selectQuery = "SELECT id, title, content FROM notes ORDER BY id DESC"
		try:
			rows = self.dbClient.fetchAll(selectQuery)
			return [(row[0], row[1], row[2]) for row in rows]
		except Exception as error:
			raise ServiceError(f"failed to list notes: {error}") from error
