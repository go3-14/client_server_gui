import java.rmi.*;

public interface RemoteInterface extends Remote {
    String concatenate(String s1, String s2) throws RemoteException;
}