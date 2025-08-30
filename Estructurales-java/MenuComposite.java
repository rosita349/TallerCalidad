import java.util.ArrayList;
import java.util.List;


abstract class ComponenteMenu {
    public abstract void mostrar(int nivel);
}


class Plato extends ComponenteMenu {
    private String nombre;

    public Plato(String nombre) {
        this.nombre = nombre;
    }

    @Override
    public void mostrar(int nivel) {
        System.out.println("  ".repeat(nivel) + "- " + nombre);
    }
}


class Menu extends ComponenteMenu {
    private String nombre;
    private List<ComponenteMenu> componentes = new ArrayList<>();

    public Menu(String nombre) {
        this.nombre = nombre;
    }

    public void agregar(ComponenteMenu componente) {
        componentes.add(componente);
    }

    @Override
    public void mostrar(int nivel) {
        System.out.println("  ".repeat(nivel) + "+ " + nombre);
        for (ComponenteMenu c : componentes) {
            c.mostrar(nivel + 1);
        }
    }
}


public class MenuComposite {
    public static void main(String[] args) {
       
        Plato plato1 = new Plato("Ensalada César");
        Plato plato2 = new Plato("Sopa de Tomate");
        Plato plato3 = new Plato("Pizza Margarita");
        Plato plato4 = new Plato("Pasta Alfredo");

        
        Menu menuEntradas = new Menu("Entradas");
        menuEntradas.agregar(plato1);
        menuEntradas.agregar(plato2);

        Menu menuPrincipales = new Menu("Platos Principales");
        menuPrincipales.agregar(plato3);
        menuPrincipales.agregar(plato4);

        Menu menuPrincipal = new Menu("Menú del Día");
        menuPrincipal.agregar(menuEntradas);
        menuPrincipal.agregar(menuPrincipales);

       
        menuPrincipal.mostrar(0);
    }
}
