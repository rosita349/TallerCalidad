public class MainFacade {

    
    private static class Lavado { 
        void lavar() { System.out.println("Vehículo lavado"); } 
    }

    private static class Revision { 
        void revisar() { System.out.println("Revisión completa realizada"); } 
    }

    private static class Combustible { 
        void llenar() { System.out.println("Tanque de combustible lleno"); } 
    }

    
    private static class Taller {
        private Lavado lavado = new Lavado();
        private Revision revision = new Revision();
        private Combustible combustible = new Combustible();

        public void servicioCompleto() {
            System.out.println("Iniciando servicio completo...");
            lavado.lavar();
            revision.revisar();
            combustible.llenar();
            System.out.println("Servicio completo finalizado.\n");
        }

        public void soloRevision() {
            System.out.println("Iniciando solo revisión...");
            revision.revisar();
            System.out.println("Revisión finalizada.\n");
        }
    }

    
    public static void main(String[] args) {
        Taller taller = new Taller();

       
        taller.servicioCompleto();

       
        taller.soloRevision();
    }
}
