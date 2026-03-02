from typing import List, Tuple

from app.errors.app_errors import ServiceError, ValidationError
from app.storage.note_repository import NoteRepository


class NoteService:
	"""메모 서비스."""

	def __init__(self, repository: NoteRepository):
		if repository is None:
			raise ValidationError("repository is required")
		self.repository = repository

	def createNote(self, title: str, content: str) -> None:
		if title is None or title.strip() == "":
			raise ValidationError("title is required")
		if content is None or content.strip() == "":
			raise ValidationError("content is required")
		try:
			self.repository.saveNote(title.strip(), content.strip())
		except Exception as error:
			raise ServiceError(f"failed to create note: {error}") from error

	def getNotes(self) -> List[Tuple[int, str, str]]:
		try:
			return self.repository.listNotes()
		except Exception as error:
			raise ServiceError(f"failed to get notes: {error}") from error
