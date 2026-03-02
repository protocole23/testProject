import traceback

from app.config.constants import APP_TITLE, DB_FILE
from app.errors.app_errors import AppError
from app.services.ai_service import AiService
from app.services.email_service import EmailService
from app.services.file_summary_service import FileSummaryService
from app.services.note_service import NoteService
from app.services.schedule_service import ScheduleService
from app.storage.note_repository import NoteRepository
from app.storage.schedule_repository import ScheduleRepository
from app.ui.main_window import MainWindow


def buildApplication() -> MainWindow:
	if APP_TITLE is None or DB_FILE is None:
		raise AppError("ConfigError", "APP_TITLE/DB_FILE is required")
	noteRepository = NoteRepository(DB_FILE)
	scheduleRepository = ScheduleRepository(DB_FILE)
	noteService = NoteService(noteRepository)
	scheduleService = ScheduleService(scheduleRepository)
	aiService = AiService()
	emailService = EmailService()
	fileSummaryService = FileSummaryService()
	return MainWindow(aiService, noteService, scheduleService, fileSummaryService, emailService)


def main() -> None:
	try:
		window = buildApplication()
		window.run()
	except AppError as error:
		print(str(error))
	except Exception as error:
		print(f"APP_ERROR::UnhandledException::{error}")
		print(traceback.format_exc())


if __name__ == "__main__":
	main()
