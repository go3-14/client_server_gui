import java.io.*;
import java.net.*;

public class Server {
    public static void main(String[] args) throws Exception {
        ServerSocket serverSocket = new ServerSocket(5000);

        System.out.println("Calculator Server started...");

        while (true) {
            Socket socket = serverSocket.accept();

            BufferedReader in = new BufferedReader(
                new InputStreamReader(socket.getInputStream())
            );

            PrintWriter out = new PrintWriter(
                socket.getOutputStream(), true
            );

            double a = Double.parseDouble(in.readLine());
            String operation = in.readLine();
            double b = Double.parseDouble(in.readLine());

            double result = 0;

            switch (operation) {
                case "+":
                    result = a + b;
                    break;
                case "-":
                    result = a - b;
                    break;
                case "*":
                    result = a * b;
                    break;
                case "/":
                    result = a / b;
                    break;
                default:
                    out.println("Invalid operation");
                    socket.close();
                    continue;
            }

            out.println(result);
            socket.close();
        }
    }
}