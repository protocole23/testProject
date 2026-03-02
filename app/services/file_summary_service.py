from pathlib import Path

from app.config.constants import DEFAULT_SUMMARY_LINES
from app.errors.app_errors import ServiceError, ValidationError


class FileSummaryService:
	"""파일 요약 서비스."""

	def summarizeFile(self, filePath: str) -> str:
		if filePath is None or filePath.strip() == "":
			raise ValidationError("filePath is required")
		pathObject = Path(filePath.strip())
		if not pathObject.exists():
			raise ValidationError("file does not exist")
		try:
			content = pathObject.read_text(encoding="utf-8")
			lines = [line.strip() for line in content.splitlines() if line.strip() != ""]
			if len(lines) == 0:
				return "요약할 내용이 없습니다."
			summaryLines = lines[:DEFAULT_SUMMARY_LINES]
			return "\n".join(summaryLines)
		except Exception as error:
			raise ServiceError(f"failed to summarize file: {error}") from error
