"""Display the metadata of the current comic."""

from PySide6.QtWidgets import QDialog, QDialogButtonBox, QPlainTextEdit, QVBoxLayout

from ..formats.base import Book
from ..i18n import tr


class ComicInfoDialog(QDialog):
    def __init__(self, book: Book, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle(tr("Comic information"))
        self.resize(520, 460)

        meta = book.meta
        fields = (
            (tr("Title"), book.display_title),
            (tr("Writers"), meta.author_line),
            (tr("Series"), meta.series),
            (tr("Issue number"), meta.series_index),
            (tr("Publisher"), meta.publisher),
            (tr("Language"), meta.language),
            (tr("Publication date"), meta.date),
            (tr("Genres and tags"), ", ".join(meta.subjects)),
            ("GTIN", meta.identifier),
            (tr("Description"), meta.description),
        )
        details = QPlainTextEdit(self)
        details.setReadOnly(True)
        details.setAccessibleName(self.windowTitle())
        details.setPlainText("\n\n".join(f"{label}\n{value}" for label, value in fields if value))

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close, self)
        buttons.rejected.connect(self.reject)
        layout = QVBoxLayout(self)
        layout.addWidget(details)
        layout.addWidget(buttons)
