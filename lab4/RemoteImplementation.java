import java.rmi.*;
import java.rmi.server.*;

public class RemoteImplementation extends UnicastRemoteObject
        implements RemoteInterface {

    RemoteImplementation() throws RemoteException {
        super();
    }

    public String concatenate(String s1, String s2) {
        return s1 + s2;
    }
}