import java.io.*;
import java.net.*;
import java.util.*;

public class NameServer {
    public static void main(String[] args) throws Exception {
        ServerSocket serverSocket = new ServerSocket(5000);

        Map<String, String> dns = new HashMap<>();
        dns.put("google.com", "142.250.183.14");
        dns.put("youtube.com", "142.250.72.206");
        dns.put("facebook.com", "157.240.241.35");
        dns.put("github.com", "140.82.112.4");

        System.out.println("Name Server started...");

        while (true) {
            Socket socket = serverSocket.accept();

            BufferedReader in = new BufferedReader(
                new InputStreamReader(socket.getInputStream())
            );

            PrintWriter out = new PrintWriter(
                socket.getOutputStream(), true
            );

            String hostname = in.readLine();

            if (dns.containsKey(hostname)) {
                out.println(dns.get(hostname));
            } else {
                out.println("Hostname not found");
            }

            socket.close();
        }
    }
}