import java.io.*;
import java.net.*;
import java.util.*;

public class Client {
    public static void main(String[] args) throws Exception {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter first number: ");
        double a = sc.nextDouble();

        System.out.print("Enter operation (+, -, *, /): ");
        String operation = sc.next();

        System.out.print("Enter second number: ");
        double b = sc.nextDouble();

        Socket socket = new Socket("localhost", 5000);

        BufferedReader in = new BufferedReader(
            new InputStreamReader(socket.getInputStream())
        );

        PrintWriter out = new PrintWriter(
            socket.getOutputStream(), true
        );

        out.println(a);
        out.println(operation);
        out.println(b);

        System.out.println("Result: " + in.readLine());

        socket.close();
    }
}