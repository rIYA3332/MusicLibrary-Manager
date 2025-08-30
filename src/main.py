from model.library import Library
from view.music_view import MusicView
from controller.music_controller import MusicController

if __name__ == "__main__":
    library = Library()
    view = MusicView()
    controller = MusicController(library, view)
    controller.start()
