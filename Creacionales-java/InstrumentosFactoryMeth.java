
interface Instrumento {
    void tocar();
}

class Guitarra implements Instrumento {
    @Override
    public void tocar() {
        System.out.println("Tocando la guitarra 🎸");
    }
}

class Piano implements Instrumento {
    @Override
    public void tocar() {
        System.out.println("Tocando el piano 🎹");
    }
}


class FabricaInstrumentos {
    public Instrumento crearInstrumento(String tipo) {
        if (tipo.equalsIgnoreCase("guitarra")) {
            return new Guitarra();
        } else if (tipo.equalsIgnoreCase("piano")) {
            return new Piano();
        } else {
            throw new IllegalArgumentException("Tipo de instrumento desconocido");
        }
    }
}


public class InstrumentosFactoryMeth {
    public static void main(String[] args) {
        FabricaInstrumentos fabrica = new FabricaInstrumentos();

        Instrumento guitarra = fabrica.crearInstrumento("guitarra");
        Instrumento piano = fabrica.crearInstrumento("piano");

        guitarra.tocar(); 
        piano.tocar();   
    }
}
