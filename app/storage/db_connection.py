import sqlite3
from typing import Any, Iterable, List, Optional, Tuple

from app.errors.app_errors import ServiceError, ValidationError


class DbConnection:
	"""SQLite 공통 실행 유틸."""

	def __init__(self, dbPath: str):
		if dbPath is None or str(dbPath).strip() == "":
			raise ValidationError("dbPath is required")
		self.dbPath = dbPath

	def execute(self, query: str, params: Optional[Iterable[Any]] = None) -> None:
		if query is None or query.strip() == "":
			raise ValidationError("query is required")
		try:
			connection = sqlite3.connect(self.dbPath)
			cursor = connection.cursor()
			if params is None:
				cursor.execute(query)
			else:
				cursor.execute(query, tuple(params))
			connection.commit()
		except Exception as error:
			raise ServiceError(f"failed to execute query: {error}") from error
		finally:
			if "connection" in locals():
				connection.close()

	def fetchAll(self, query: str, params: Optional[Iterable[Any]] = None) -> List[Tuple[Any, ...]]:
		if query is None or query.strip() == "":
			raise ValidationError("query is required")
		try:
			connection = sqlite3.connect(self.dbPath)
			cursor = connection.cursor()
			if params is None:
				cursor.execute(query)
			else:
				cursor.execute(query, tuple(params))
			return cursor.fetchall()
		except Exception as error:
			raise ServiceError(f"failed to fetch query: {error}") from error
		finally:
			if "connection" in locals():
				connection.close()
