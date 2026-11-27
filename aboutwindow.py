import sys
from pathlib import Path

from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QColor, QDesktopServices, QPainter, QPainterPath, QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QGraphicsDropShadowEffect,
    QLabel,
    QMenu,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


NAME = "Amir Elad"
EMAIL = "123amire@gmail.com"
LINKEDIN_URL = "https://www.linkedin.com/in/amir-elad-bbbb853b4/"
REPOSITORY_URL = "https://github.com/amirelad2001/heat_transfer"
HEBREW_RESUME_PATH = Path.home() / "Downloads" / "אמיר אלעד קוח עברית (1).docx"
ENGLISH_RESUME_PATH = Path(__file__).with_name("Amir_Elad_Resume_English.docx")


class AboutWindow(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("About me")
        self.setMinimumSize(380, 580)
        self.resize(440, 630)
        self.setObjectName("aboutWindow")
        self.setStyleSheet(
            """
            QWidget#aboutWindow {
                background-color: #f3f6fb;
            }
            """
        )

        page_layout = QVBoxLayout(self)
        page_layout.setContentsMargins(28, 28, 28, 28)

        card = QFrame()
        card.setObjectName("profileCard")
        card.setStyleSheet(
            """
            QFrame#profileCard {
                background-color: #ffffff;
                border: 1px solid #e6eaf1;
                border-radius: 22px;
            }
            """
        )
        shadow = QGraphicsDropShadowEffect(card)
        shadow.setBlurRadius(32)
        shadow.setOffset(0, 10)
        shadow.setColor(QColor(15, 23, 42, 24))
        card.setGraphicsEffect(shadow)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(36, 34, 36, 34)
        card_layout.setSpacing(16)

        heading = QLabel("ABOUT ME")
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setStyleSheet(
            "color: #64748b; font-size: 11px; font-weight: 700; "
            "letter-spacing: 2px; border: none;"
        )
        card_layout.addWidget(heading)

        self.my_picture = self._create_picture()
        card_layout.addWidget(self.my_picture, alignment=Qt.AlignmentFlag.AlignHCenter)

        self.my_name = QLabel(NAME)
        self.my_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.my_name.setStyleSheet(
            "color: #172033; font-size: 27px; font-weight: 700; border: none;"
        )
        card_layout.addWidget(self.my_name)

        contact_card = QFrame()
        contact_card.setStyleSheet(
            "QFrame { background-color: #f7f9fc; border: none; border-radius: 14px; }"
        )
        contact_layout = QVBoxLayout(contact_card)
        contact_layout.setContentsMargins(16, 12, 16, 12)
        contact_layout.setSpacing(5)

        email_heading = QLabel("EMAIL")
        email_heading.setStyleSheet(
            "color: #64748b; font-size: 10px; font-weight: 700; "
            "letter-spacing: 1px; background: transparent;"
        )
        self.my_email = QLabel(f'<a href="mailto:{EMAIL}">{EMAIL}</a>')
        self.my_email.setOpenExternalLinks(True)
        self.my_email.setStyleSheet(
            "color: #2563eb; font-size: 14px; background: transparent;"
        )
        contact_layout.addWidget(email_heading)
        contact_layout.addWidget(self.my_email)

        github_heading = QLabel("GITHUB REPOSITORY")
        github_heading.setStyleSheet(
            "color: #64748b; font-size: 10px; font-weight: 700; "
            "letter-spacing: 1px; background: transparent;"
        )
        self.github_link = QLabel(
            f'<a href="{REPOSITORY_URL}">amirelad2001/heat_transfer</a>'
        )
        self.github_link.setOpenExternalLinks(True)
        self.github_link.setCursor(Qt.CursorShape.PointingHandCursor)
        self.github_link.setStyleSheet(
            "color: #2563eb; font-size: 14px; background: transparent;"
        )
        contact_layout.addWidget(github_heading)
        contact_layout.addWidget(self.github_link)

        resume_heading = QLabel("RESUME")
        resume_heading.setStyleSheet(
            "color: #64748b; font-size: 10px; font-weight: 700; "
            "letter-spacing: 1px; background: transparent;"
        )
        self.resume_button = QPushButton("Resume")
        self.resume_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.resume_button.setMinimumHeight(38)
        self.resume_button.setStyleSheet(
            """
            QPushButton {
                color: #2563eb;
                background-color: #ffffff;
                border: 1px solid #d8dee9;
                border-radius: 9px;
                font-size: 14px;
                font-weight: 600;
                padding: 0 14px;
                text-align: left;
            }
            QPushButton:hover {
                background-color: #eff6ff;
                border-color: #93c5fd;
            }
            QPushButton::menu-indicator {
                subcontrol-position: right center;
                right: 12px;
            }
            """
        )
        contact_layout.addWidget(resume_heading)
        self.resume_menu = QMenu(self.resume_button)
        self.resume_menu.setStyleSheet(
            """
            QMenu {
                background-color: #ffffff;
                border: 1px solid #e2e8f0;
                padding: 5px;
            }
            QMenu::item {
                color: #1e293b;
                padding: 8px 22px;
                border-radius: 5px;
            }
            QMenu::item:selected {
                background-color: #eff6ff;
                color: #1d4ed8;
            }
            """
        )
        self.hebrew_resume_action = self.resume_menu.addAction("Hebrew — Original")
        self.english_resume_action = self.resume_menu.addAction("English — Translated")
        self.hebrew_resume_action.triggered.connect(self.open_hebrew_resume)
        self.english_resume_action.triggered.connect(self.open_english_resume)
        self.resume_button.setMenu(self.resume_menu)
        contact_layout.addWidget(self.resume_button)
        card_layout.addWidget(contact_card)

        self.linkedin_button = QPushButton("View LinkedIn profile")
        self.linkedin_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.linkedin_button.setMinimumHeight(46)
        self.linkedin_button.setStyleSheet(
            """
            QPushButton {
                color: #ffffff;
                background-color: #2563eb;
                border: none;
                border-radius: 12px;
                font-size: 14px;
                font-weight: 600;
                padding: 0 18px;
            }
            QPushButton:hover {
                background-color: #1d4ed8;
            }
            QPushButton:pressed {
                background-color: #1e40af;
            }
            """
        )
        self.linkedin_button.clicked.connect(
            lambda: QDesktopServices.openUrl(QUrl(LINKEDIN_URL))
        )
        card_layout.addWidget(self.linkedin_button)

        page_layout.addWidget(card)

    def open_hebrew_resume(self) -> None:
        self._open_resume(HEBREW_RESUME_PATH)

    def open_english_resume(self) -> None:
        self._open_resume(ENGLISH_RESUME_PATH)

    def _open_resume(self, path: Path) -> None:
        if not path.is_file():
            QMessageBox.warning(
                self,
                "Resume unavailable",
                f"Resume file not found:\n{path}",
            )
            return

        if not QDesktopServices.openUrl(QUrl.fromLocalFile(str(path))):
            QMessageBox.warning(
                self,
                "Could not open resume",
                "Windows could not open the resume file.",
            )

    def _create_picture(self) -> QLabel:
        size = 148
        image_path = Path(__file__).with_name("bob.jpg")
        image = QPixmap(str(image_path))

        picture = QLabel()
        picture.setFixedSize(size, size)
        picture.setAlignment(Qt.AlignmentFlag.AlignCenter)
        picture.setAccessibleName(f"{NAME}'s profile photo")

        if image.isNull():
            picture.setText("Photo unavailable")
            picture.setStyleSheet(
                "color: #64748b; background-color: #e8eef8; "
                "border-radius: 74px; font-size: 12px;"
            )
            return picture

        scaled_image = image.scaled(
            size,
            size,
            Qt.AspectRatioMode.KeepAspectRatioByExpanding,
            Qt.TransformationMode.SmoothTransformation,
        )
        circular_image = QPixmap(size, size)
        circular_image.fill(Qt.GlobalColor.transparent)

        painter = QPainter(circular_image)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        clip = QPainterPath()
        clip.addEllipse(0, 0, size, size)
        painter.setClipPath(clip)
        x_offset = (scaled_image.width() - size) // 2
        y_offset = (scaled_image.height() - size) // 2
        painter.drawPixmap(-x_offset, -y_offset, scaled_image)
        painter.end()

        picture.setPixmap(circular_image)
        return picture


# Keep both names used by existing modules working.
aboutwindow = AboutWindow
aboutWindow = AboutWindow


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AboutWindow()
    window.show()
    sys.exit(app.exec())
