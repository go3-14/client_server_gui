import java.rmi.*;

public class Server {
    public static void main(String[] args) throws Exception {
        RemoteImplementation obj = new RemoteImplementation();
        Naming.rebind("rmi://localhost/concat", obj);

        System.out.println("Server started...");
    }
}