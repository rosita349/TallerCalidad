
interface Estado {
    Estado cambiar();
}


class Rojo implements Estado {
    @Override
    public Estado cambiar() {
        System.out.println("Rojo → Alto! Detenerse");
        return new Verde();
    }
}

class Verde implements Estado {
    @Override
    public Estado cambiar() {
        System.out.println("Verde → Avanzar!");
        return new Amarillo();
    }
}

class Amarillo implements Estado {
    @Override
    public Estado cambiar() {
        System.out.println("Amarillo → Precaución!");
        return new Rojo();
    }
}


class Semaforo {
    private Estado estado;

    public Semaforo() {
        this.estado = new Rojo(); 
    }

    public void cambiar() {
        estado = estado.cambiar();
    }
}


public class SemaforoState {
    public static void main(String[] args) {
        Semaforo semaforo = new Semaforo();

        semaforo.cambiar(); 
        semaforo.cambiar(); 
        semaforo.cambiar(); 
        semaforo.cambiar(); 
    }
}


