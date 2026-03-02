from app.errors.app_errors import ServiceError, ValidationError


class AiService:
	"""채팅/QA 서비스. 외부 모델 연동을 위한 확장 포인트."""

	def askQuestion(self, question: str) -> str:
		if question is None or question.strip() == "":
			raise ValidationError("question is required")
		try:
			return f"질문을 받았습니다: {question.strip()}\n현재는 기본 응답 모드입니다."
		except Exception as error:
			raise ServiceError(f"failed to answer question: {error}") from error
