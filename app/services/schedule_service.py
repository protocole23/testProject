from datetime import datetime
from typing import List, Tuple

from app.errors.app_errors import ServiceError, ValidationError
from app.storage.schedule_repository import ScheduleRepository


class ScheduleService:
	"""일정 서비스."""

	def __init__(self, repository: ScheduleRepository):
		if repository is None:
			raise ValidationError("repository is required")
		self.repository = repository

	def createSchedule(self, title: str, scheduleAt: str, description: str) -> None:
		if title is None or title.strip() == "":
			raise ValidationError("title is required")
		if scheduleAt is None or scheduleAt.strip() == "":
			raise ValidationError("scheduleAt is required")
		if description is None or description.strip() == "":
			raise ValidationError("description is required")
		try:
			datetime.strptime(scheduleAt.strip(), "%Y-%m-%d %H:%M")
			self.repository.saveSchedule(title.strip(), scheduleAt.strip(), description.strip())
		except ValueError as error:
			raise ValidationError(f"invalid datetime format (YYYY-MM-DD HH:MM): {error}") from error
		except Exception as error:
			raise ServiceError(f"failed to create schedule: {error}") from error

	def getSchedules(self) -> List[Tuple[int, str, str, str]]:
		try:
			return self.repository.listSchedules()
		except Exception as error:
			raise ServiceError(f"failed to get schedules: {error}") from error
