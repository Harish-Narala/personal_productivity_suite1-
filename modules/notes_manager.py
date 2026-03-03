import json
import os

class NotesManager:

    def __init__(self):
        self.filename = "data/notes.json"
        self.notes = []
        self.load_notes()

    def load_notes(self):
        try:
            if not os.path.exists(self.filename):
                self.notes = []
                return

            with open(self.filename, "r") as file:
                if os.path.getsize(self.filename) == 0:
                    self.notes = []
                else:
                    self.notes = json.load(file)

        except json.JSONDecodeError:
            self.notes = []

    def save_notes(self):
        with open(self.filename, "w") as file:
            json.dump(self.notes, file, indent=4)

    def add_note(self, title, content):
        note = {
            "title": title,
            "content": content
        }
        self.notes.append(note)
        self.save_notes()
        return "Note added successfully!"