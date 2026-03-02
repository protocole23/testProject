from dataclasses import dataclass
from typing import List

from app.errors.app_errors import ServiceError, ValidationError


@dataclass
class EmailItem:
	subject: str
	body: str


class EmailService:
	"""이메일 목록/요약 서비스."""

	def listEmails(self) -> List[EmailItem]:
		try:
			return [
				EmailItem("회의 일정 안내", "내일 10시 프로젝트 회의가 있습니다. 준비자료를 공유해주세요."),
				EmailItem("주간 리포트", "이번 주 주요 성과와 다음 주 계획을 정리했습니다."),
				EmailItem("결재 요청", "첨부된 문서 검토 후 결재 부탁드립니다."),
			]
		except Exception as error:
			raise ServiceError(f"failed to list emails: {error}") from error

	def summarizeEmail(self, emailBody: str) -> str:
		if emailBody is None or emailBody.strip() == "":
			raise ValidationError("emailBody is required")
		try:
			words = emailBody.strip().split(" ")
			shortSummary = " ".join(words[:8])
			return f"요약: {shortSummary}..."
		except Exception as error:
			raise ServiceError(f"failed to summarize email: {error}") from error
