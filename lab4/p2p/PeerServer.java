import java.io.*;
import java.net.*;

public class PeerServer implements Runnable {

    private int port;

    public PeerServer(int port) {
        this.port = port;
    }

    public void run() {
        try {
            ServerSocket serverSocket = new ServerSocket(port);

            System.out.println("Peer server listening on port " + port);

            while (true) {
                Socket socket = serverSocket.accept();

                BufferedReader in = new BufferedReader(
                    new InputStreamReader(socket.getInputStream())
                );

                PrintWriter out = new PrintWriter(
                    socket.getOutputStream(), true
                );

                String request = in.readLine();

                if (request == null) {
                    socket.close();
                    continue;
                }

                String[] parts = request.split("\\|");

                if (parts[0].equals("GET")) {
                    handleGet(parts, out);
                }

                else if (parts[0].equals("INVALIDATION")) {
                    handleInvalidation(parts);
                }

                else if (parts[0].equals("POLL")) {
                    handlePoll(parts, out);
                }

                socket.close();
            }

        } catch (Exception e) {
            System.out.println("Peer server error: " + e.getMessage());
        }
    }

    private void handleGet(String[] parts, PrintWriter out) {

        String filename = parts[1];

        if (!Peer.ownedFiles.containsKey(filename)) {
            out.println("NOT_FOUND");
            return;
        }

        FileInfo file = Peer.ownedFiles.get(filename);

        out.println(
            "FILE|" +
            file.filename + "|" +
            file.version + "|" +
            Peer.peerId + "|" +
            Peer.host + "|" +
            Peer.port + "|" +
            Peer.TTR
        );
    }

    private void handleInvalidation(String[] parts) {

        String filename = parts[2];
        int newVersion = Integer.parseInt(parts[3]);

        FileInfo file = Peer.downloadedFiles.get(filename);

        if (file != null && file.version < newVersion) {
            file.state = "invalid";

            System.out.println(
                "\nINVALIDATION received: " +
                filename +
                " -> version " +
                newVersion
            );

            System.out.println(
                filename + " marked as invalid."
            );
        }
    }

    private void handlePoll(String[] parts, PrintWriter out) {

        String filename = parts[1];
        int clientVersion = Integer.parseInt(parts[2]);

        if (!Peer.ownedFiles.containsKey(filename)) {
            out.println("NOT_FOUND");
            return;
        }

        FileInfo master = Peer.ownedFiles.get(filename);

        if (master.version > clientVersion) {
            out.println("OUTDATED|" + master.version);
        } else {
            out.println("VALID|" + Peer.TTR);
        }
    }
}