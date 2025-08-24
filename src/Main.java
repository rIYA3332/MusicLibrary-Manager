import controller.MusicController;
import model.Library;
import view.MusicView;

public class Main {
    public static void main(String[] args) {
        Library library = new Library();
        MusicView view = new MusicView();
        MusicController controller = new MusicController(library, view);
        controller.start();
    }
}
