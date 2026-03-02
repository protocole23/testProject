from typing import List, Tuple

from app.errors.app_errors import ServiceError, ValidationError
from app.storage.db_connection import DbConnection


class ScheduleRepository:
	"""일정 데이터 저장소."""

	def __init__(self, dbPath: str):
		if dbPath is None or str(dbPath).strip() == "":
			raise ValidationError("dbPath is required")
		self.dbClient = DbConnection(dbPath)
		self._initializeTable()

	def _initializeTable(self) -> None:
		createQuery = (
			"CREATE TABLE IF NOT EXISTS schedules "
			"(id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, schedule_at TEXT NOT NULL, description TEXT NOT NULL)"
		)
		try:
			self.dbClient.execute(createQuery)
		except Exception as error:
			raise ServiceError(f"failed to initialize schedules table: {error}") from error

	def saveSchedule(self, title: str, scheduleAt: str, description: str) -> None:
		if title is None or scheduleAt is None or description is None:
			raise ValidationError("title/scheduleAt/description is required")
		insertQuery = "INSERT INTO schedules (title, schedule_at, description) VALUES (?, ?, ?)"
		try:
			self.dbClient.execute(insertQuery, (title, scheduleAt, description))
		except Exception as error:
			raise ServiceError(f"failed to save schedule: {error}") from error

	def listSchedules(self) -> List[Tuple[int, str, str, str]]:
		selectQuery = "SELECT id, title, schedule_at, description FROM schedules ORDER BY id DESC"
		try:
			rows = self.dbClient.fetchAll(selectQuery)
			return [(row[0], row[1], row[2], row[3]) for row in rows]
		except Exception as error:
			raise ServiceError(f"failed to list schedules: {error}") from error
