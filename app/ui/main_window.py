import tkinter as tk
from tkinter import messagebox, ttk

from app.errors.app_errors import AppError


class MainWindow:
	"""메인 UI."""

	def __init__(self, aiService, noteService, scheduleService, fileSummaryService, emailService):
		self.aiService = aiService
		self.noteService = noteService
		self.scheduleService = scheduleService
		self.fileSummaryService = fileSummaryService
		self.emailService = emailService
		self.root = tk.Tk()
		self.root.title("AI Productivity Desktop")
		self._createLayout()

	def _createLayout(self) -> None:
		notebook = ttk.Notebook(self.root)
		notebook.pack(expand=True, fill="both")
		notebook.add(self._buildChatTab(), text="채팅")
		notebook.add(self._buildNoteTab(), text="메모")
		notebook.add(self._buildScheduleTab(), text="일정")
		notebook.add(self._buildFileTab(), text="파일 요약")
		notebook.add(self._buildEmailTab(), text="이메일")

	def _buildChatTab(self):
		frame = ttk.Frame(self.root)
		self.chatInput = tk.Text(frame, height=5)
		self.chatInput.pack(fill="x")
		self.chatOutput = tk.Text(frame, height=10)
		self.chatOutput.pack(fill="both", expand=True)
		ttk.Button(frame, text="질문하기", command=self._handleAsk).pack()
		return frame

	def _buildNoteTab(self):
		frame = ttk.Frame(self.root)
		self.noteTitle = ttk.Entry(frame)
		self.noteTitle.pack(fill="x")
		self.noteContent = tk.Text(frame, height=5)
		self.noteContent.pack(fill="x")
		self.noteList = tk.Text(frame, height=10)
		self.noteList.pack(fill="both", expand=True)
		ttk.Button(frame, text="메모 저장", command=self._handleSaveNote).pack()
		ttk.Button(frame, text="메모 조회", command=self._handleLoadNotes).pack()
		return frame

	def _buildScheduleTab(self):
		frame = ttk.Frame(self.root)
		self.scheduleTitle = ttk.Entry(frame)
		self.scheduleTitle.pack(fill="x")
		self.scheduleDateTime = ttk.Entry(frame)
		self.scheduleDateTime.insert(0, "YYYY-MM-DD HH:MM")
		self.scheduleDateTime.pack(fill="x")
		self.scheduleDescription = tk.Text(frame, height=4)
		self.scheduleDescription.pack(fill="x")
		self.scheduleList = tk.Text(frame, height=8)
		self.scheduleList.pack(fill="both", expand=True)
		ttk.Button(frame, text="일정 저장", command=self._handleSaveSchedule).pack()
		ttk.Button(frame, text="일정 조회", command=self._handleLoadSchedules).pack()
		return frame

	def _buildFileTab(self):
		frame = ttk.Frame(self.root)
		self.filePath = ttk.Entry(frame)
		self.filePath.pack(fill="x")
		self.fileSummaryOutput = tk.Text(frame, height=10)
		self.fileSummaryOutput.pack(fill="both", expand=True)
		ttk.Button(frame, text="파일 요약", command=self._handleFileSummary).pack()
		return frame

	def _buildEmailTab(self):
		frame = ttk.Frame(self.root)
		self.emailListOutput = tk.Text(frame, height=6)
		self.emailListOutput.pack(fill="both", expand=True)
		self.emailSummaryOutput = tk.Text(frame, height=6)
		self.emailSummaryOutput.pack(fill="both", expand=True)
		ttk.Button(frame, text="이메일 목록", command=self._handleEmailList).pack()
		ttk.Button(frame, text="첫 번째 이메일 요약", command=self._handleEmailSummary).pack()
		return frame

	def _handleAsk(self) -> None:
		try:
			question = self.chatInput.get("1.0", "end").strip()
			response = self.aiService.askQuestion(question)
			self.chatOutput.delete("1.0", "end")
			self.chatOutput.insert("end", response)
		except AppError as error:
			messagebox.showerror("Error", str(error))

	def _handleSaveNote(self) -> None:
		try:
			title = self.noteTitle.get()
			content = self.noteContent.get("1.0", "end")
			self.noteService.createNote(title, content)
			messagebox.showinfo("Info", "메모가 저장되었습니다.")
		except AppError as error:
			messagebox.showerror("Error", str(error))

	def _handleLoadNotes(self) -> None:
		try:
			notes = self.noteService.getNotes()
			formatted = [f"[{noteId}] {title}: {content}" for noteId, title, content in notes]
			self.noteList.delete("1.0", "end")
			self.noteList.insert("end", "\n".join(formatted))
		except AppError as error:
			messagebox.showerror("Error", str(error))

	def _handleSaveSchedule(self) -> None:
		try:
			title = self.scheduleTitle.get()
			scheduleAt = self.scheduleDateTime.get()
			description = self.scheduleDescription.get("1.0", "end")
			self.scheduleService.createSchedule(title, scheduleAt, description)
			messagebox.showinfo("Info", "일정이 저장되었습니다.")
		except AppError as error:
			messagebox.showerror("Error", str(error))

	def _handleLoadSchedules(self) -> None:
		try:
			schedules = self.scheduleService.getSchedules()
			formatted = [f"[{sid}] {at} | {title} | {desc}" for sid, title, at, desc in schedules]
			self.scheduleList.delete("1.0", "end")
			self.scheduleList.insert("end", "\n".join(formatted))
		except AppError as error:
			messagebox.showerror("Error", str(error))

	def _handleFileSummary(self) -> None:
		try:
			pathValue = self.filePath.get()
			summary = self.fileSummaryService.summarizeFile(pathValue)
			self.fileSummaryOutput.delete("1.0", "end")
			self.fileSummaryOutput.insert("end", summary)
		except AppError as error:
			messagebox.showerror("Error", str(error))

	def _handleEmailList(self) -> None:
		try:
			emails = self.emailService.listEmails()
			lines = [f"- {item.subject}" for item in emails]
			self.emailListOutput.delete("1.0", "end")
			self.emailListOutput.insert("end", "\n".join(lines))
		except AppError as error:
			messagebox.showerror("Error", str(error))

	def _handleEmailSummary(self) -> None:
		try:
			emails = self.emailService.listEmails()
			if len(emails) == 0:
				messagebox.showwarning("Warning", "이메일이 없습니다.")
				return
			summary = self.emailService.summarizeEmail(emails[0].body)
			self.emailSummaryOutput.delete("1.0", "end")
			self.emailSummaryOutput.insert("end", summary)
		except AppError as error:
			messagebox.showerror("Error", str(error))

	def run(self) -> None:
		self.root.mainloop()
