class AppError(Exception):
	"""기본 애플리케이션 예외 타입."""

	def __init__(self, errorType: str, message: str):
		if errorType is None or message is None:
			raise ValueError("APP_ERROR::ValueError::errorType/message is required")
		super().__init__(f"APP_ERROR::{errorType}::{message}")


class ValidationError(AppError):
	"""입력 검증 실패 예외."""

	def __init__(self, message: str):
		super().__init__("ValidationError", message)


class ServiceError(AppError):
	"""서비스 처리 실패 예외."""

	def __init__(self, message: str):
		super().__init__("ServiceError", message)
