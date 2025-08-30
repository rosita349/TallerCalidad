import java.util.ArrayList;
import java.util.Iterator;
import java.util.List;

class Estudiante {
    private String nombre;
    private int edad;

    public Estudiante(String nombre, int edad) {
        this.nombre = nombre;
        this.edad = edad;
    }

    @Override
    public String toString() {
        return nombre + " (" + edad + " años)";
    }
}


class EstudianteIterator implements Iterator<Estudiante> {
    private List<Estudiante> estudiantes;
    private int index = 0;

    public EstudianteIterator(List<Estudiante> estudiantes) {
        this.estudiantes = estudiantes;
    }

    @Override
    public boolean hasNext() {
        return index < estudiantes.size();
    }

    @Override
    public Estudiante next() {
        Estudiante e = estudiantes.get(index);
        index++;
        return e;
    }
}

class Clase implements Iterable<Estudiante> {
    private List<Estudiante> estudiantes = new ArrayList<>();

    public void agregarEstudiante(Estudiante e) {
        estudiantes.add(e);
    }

    @Override
    public Iterator<Estudiante> iterator() {
        return new EstudianteIterator(estudiantes);
    }
}

// Main
public class ClaseIterator {
    public static void main(String[] args) {
        Clase miClase = new Clase();

        miClase.agregarEstudiante(new Estudiante("Ana", 20));
        miClase.agregarEstudiante(new Estudiante("Luis", 22));
        miClase.agregarEstudiante(new Estudiante("María", 21));

        // Iterar sobre los estudiantes
        for (Estudiante e : miClase) {
            System.out.println(e);
        }
    }
}
