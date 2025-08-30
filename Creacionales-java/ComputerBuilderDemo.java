
class Computer {
    private String cpu;
    private int ram; 
    private int storage; 

    @Override
    public String toString() {
        return "Computadora con CPU: " + cpu + ", RAM: " + ram + "GB, Almacenamiento: " + storage + "GB";
    }

    
    void setCpu(String cpu) { this.cpu = cpu; }
    void setRam(int ram) { this.ram = ram; }
    void setStorage(int storage) { this.storage = storage; }
}


class ComputerBuilder {
    private Computer computer;

    public ComputerBuilder() {
        computer = new Computer();
    }

    public ComputerBuilder buildCpu(String cpu) {
        computer.setCpu(cpu);
        return this;
    }

    public ComputerBuilder buildRam(int ram) {
        computer.setRam(ram);
        return this;
    }

    public ComputerBuilder buildStorage(int storage) {
        computer.setStorage(storage);
        return this;
    }

    public Computer getComputer() {
        return computer;
    }
}


public class ComputerBuilderDemo {
    public static void main(String[] args) {
        ComputerBuilder builder = new ComputerBuilder();

        Computer pc = builder
                .buildCpu("Intel i7")
                .buildRam(16)
                .buildStorage(512)
                .getComputer();

        System.out.println(pc);
    }
}
