import java.rmi.*;
import java.util.*;

public class ClientCLI {
    public static void main(String[] args) throws Exception {
        Scanner sc = new Scanner(System.in);

        RemoteInterface obj =
            (RemoteInterface) Naming.lookup("rmi://localhost/concat");

        System.out.print("Enter first string: ");
        String s1 = sc.nextLine();

        System.out.print("Enter second string: ");
        String s2 = sc.nextLine();

        System.out.println("Concatenated string: " + obj.concatenate(s1, s2));
    }
}