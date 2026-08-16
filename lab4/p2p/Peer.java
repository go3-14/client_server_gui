import java.io.*;
import java.net.*;
import java.util.*;

public class Peer {

    static String peerId;
    static String host = "localhost";
    static int port;

    static boolean pushEnabled = true;
    static boolean pullEnabled = true;
    static int TTR = 30;

    static Map<String, FileInfo> ownedFiles = new HashMap<>();
    static Map<String, FileInfo> downloadedFiles = new HashMap<>();

    static Map<String, Integer> peers = new HashMap<>();

    public static void main(String[] args) throws Exception {

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter Peer ID: ");
        peerId = sc.nextLine();

        System.out.print("Enter Port: ");
        port = sc.nextInt();
        sc.nextLine();

        loadConfig();

        File ownedDir = new File(peerId + "/owned");
        File downloadedDir = new File(peerId + "/downloaded");

        ownedDir.mkdirs();
        downloadedDir.mkdirs();

        new Thread(new PeerServer(port)).start();

        System.out.println("Peer " + peerId + " started.");
        System.out.println("Push enabled: " + pushEnabled);
        System.out.println("Pull enabled: " + pullEnabled);
        System.out.println("TTR: " + TTR + " seconds");

        while (true) {

            System.out.println("\n1. Create File");
            System.out.println("2. Modify File");
            System.out.println("3. Download File");
            System.out.println("4. Show Files");
            System.out.println("5. Check TTR");
            System.out.println("6. Add Peer");
            System.out.println("7. Exit");

            System.out.print("Enter choice: ");
            int choice = sc.nextInt();
            sc.nextLine();

            switch (choice) {

                case 1:
                    createFile(sc);
                    break;

                case 2:
                    modifyFile(sc);
                    break;

                case 3:
                    downloadFile(sc);
                    break;

                case 4:
                    showFiles();
                    break;

                case 5:
                    checkTTR();
                    break;

                case 6:
                    addPeer(sc);
                    break;

                case 7:
                    System.exit(0);
            }
        }
    }

    static void loadConfig() {

        try {
            Properties properties = new Properties();

            FileInputStream input =
                new FileInputStream("config.properties");

            properties.load(input);

            pushEnabled =
                Boolean.parseBoolean(
                    properties.getProperty("push.enabled", "true")
                );

            pullEnabled =
                Boolean.parseBoolean(
                    properties.getProperty("pull.enabled", "true")
                );

            TTR =
                Integer.parseInt(
                    properties.getProperty("ttr.seconds", "30")
                );

            input.close();

        } catch (Exception e) {
            System.out.println("Using default configuration.");
        }
    }

    static void createFile(Scanner sc) {

        System.out.print("Enter filename: ");
        String filename = sc.nextLine();

        if (ownedFiles.containsKey(filename)) {
            System.out.println("File already exists.");
            return;
        }

        FileInfo file = new FileInfo(
            filename,
            1,
            peerId,
            host,
            port,
            System.currentTimeMillis() + TTR * 1000L
        );

        ownedFiles.put(filename, file);

        try {
            File fileObject =
                new File(peerId + "/owned/" + filename);

            FileWriter writer = new FileWriter(fileObject);
            writer.write("Sample content of " + filename);
            writer.close();

        } catch (Exception e) {
            System.out.println("Could not create physical file.");
        }

        System.out.println(
            "File created with version 1."
        );
    }

    static void modifyFile(Scanner sc) {

        System.out.print("Enter filename: ");
        String filename = sc.nextLine();

        if (!ownedFiles.containsKey(filename)) {
            System.out.println("You do not own this file.");
            return;
        }

        FileInfo file = ownedFiles.get(filename);

        file.version++;

        try {
            FileWriter writer =
                new FileWriter(
                    peerId + "/owned/" + filename,
                    true
                );

            writer.write("\nModified version " + file.version);
            writer.close();

        } catch (Exception e) {
            System.out.println("Could not modify physical file.");
        }

        System.out.println(
            "File modified. New version: " + file.version
        );

        if (pushEnabled) {
            broadcastInvalidation(filename, file.version);
        }
    }

    static void downloadFile(Scanner sc) {

        if (peers.isEmpty()) {
            System.out.println(
                "No peers configured. Add a peer first."
            );
            return;
        }

        System.out.print("Enter filename: ");
        String filename = sc.nextLine();

        for (Map.Entry<String, Integer> peer : peers.entrySet()) {

            String id = peer.getKey();
            int peerPort = peer.getValue();

            try {

                Socket socket =
                    new Socket(host, peerPort);

                BufferedReader in =
                    new BufferedReader(
                        new InputStreamReader(
                            socket.getInputStream()
                        )
                    );

                PrintWriter out =
                    new PrintWriter(
                        socket.getOutputStream(),
                        true
                    );

                out.println("GET|" + filename);

                String response = in.readLine();

                socket.close();

                if (response != null &&
                    response.startsWith("FILE")) {

                    String[] parts = response.split("\\|");

                    int version =
                        Integer.parseInt(parts[2]);

                    String origin =
                        parts[3];

                    String originHost =
                        parts[4];

                    int originPort =
                        Integer.parseInt(parts[5]);

                    int ttr =
                        Integer.parseInt(parts[6]);

                    FileInfo file = new FileInfo(
                        filename,
                        version,
                        origin,
                        originHost,
                        originPort,
                        System.currentTimeMillis()
                            + ttr * 1000L
                    );

                    downloadedFiles.put(filename, file);

                    copyFile(
                        id,
                        filename
                    );

                    System.out.println(
                        "File downloaded."
                    );

                    System.out.println(
                        "Version: " + version
                    );

                    System.out.println(
                        "Origin Server: " + origin
                    );

                    System.out.println(
                        "State: valid"
                    );

                    return;
                }

            } catch (Exception e) {
                System.out.println(
                    "Could not connect to peer " + id
                );
            }
        }

        System.out.println("File not found.");
    }

    static void copyFile(String peerId, String filename) {

        try {

            File source =
                new File(
                    peerId + "/owned/" + filename
                );

            File destination =
                new File(
                    Peer.peerId + "/downloaded/" + filename
                );

            if (!source.exists()) {
                return;
            }

            FileInputStream input =
                new FileInputStream(source);

            FileOutputStream output =
                new FileOutputStream(destination);

            byte[] buffer = new byte[1024];

            int bytes;

            while ((bytes = input.read(buffer)) != -1) {
                output.write(buffer, 0, bytes);
            }

            input.close();
            output.close();

        } catch (Exception e) {
            System.out.println(
                "Could not copy file."
            );
        }
    }

    static void broadcastInvalidation(
        String filename,
        int version
    ) {

        System.out.println(
            "Broadcasting INVALIDATION..."
        );

        for (Map.Entry<String, Integer> peer : peers.entrySet()) {

            try {

                Socket socket =
                    new Socket(host, peer.getValue());

                PrintWriter out =
                    new PrintWriter(
                        socket.getOutputStream(),
                        true
                    );

                String message =
                    "INVALIDATION|" +
                    UUID.randomUUID() + "|" +
                    filename + "|" +
                    version;

                out.println(message);

                socket.close();

                System.out.println(
                    "Invalidation sent to " +
                    peer.getKey()
                );

            } catch (Exception e) {
                System.out.println(
                    "Could not contact " +
                    peer.getKey()
                );
            }
        }
    }

    static void checkTTR() {

        if (!pullEnabled) {
            System.out.println(
                "Pull mechanism is disabled."
            );
            return;
        }

        for (FileInfo file :
             downloadedFiles.values()) {

            if (System.currentTimeMillis()
                < file.ttrExpiry) {

                long remaining =
                    (file.ttrExpiry -
                     System.currentTimeMillis()) / 1000;

                System.out.println(
                    file.filename +
                    ": TTR not expired (" +
                    remaining +
                    " seconds)"
                );

                continue;
            }

            file.state = "TTR expired";

            System.out.println(
                file.filename +
                ": TTR expired. Polling origin..."
            );

            try {

                Socket socket =
                    new Socket(
                        file.originHost,
                        file.originPort
                    );

                BufferedReader in =
                    new BufferedReader(
                        new InputStreamReader(
                            socket.getInputStream()
                        )
                    );

                PrintWriter out =
                    new PrintWriter(
                        socket.getOutputStream(),
                        true
                    );

                out.println(
                    "POLL|" +
                    file.filename +
                    "|" +
                    file.version
                );

                String response =
                    in.readLine();

                socket.close();

                if (response.startsWith("OUTDATED")) {

                    file.state = "invalid";

                    System.out.println(
                        file.filename +
                        " is out of date."
                    );

                } else if (response.startsWith("VALID")) {

                    String[] parts =
                        response.split("\\|");

                    int newTTR =
                        Integer.parseInt(parts[1]);

                    file.ttrExpiry =
                        System.currentTimeMillis()
                        + newTTR * 1000L;

                    file.state = "valid";

                    System.out.println(
                        file.filename +
                        " is still valid."
                    );
                }

            } catch (Exception e) {

                System.out.println(
                    "Could not contact origin server."
                );
            }
        }
    }

    static void showFiles() {

        System.out.println("\n--- Owned Files ---");

        if (ownedFiles.isEmpty()) {
            System.out.println("None");
        }

        for (FileInfo file :
             ownedFiles.values()) {

            System.out.println(
                file.filename +
                " | Version: " +
                file.version +
                " | Owner: " +
                file.originServer
            );
        }

        System.out.println("\n--- Downloaded Files ---");

        if (downloadedFiles.isEmpty()) {
            System.out.println("None");
        }

        for (FileInfo file :
             downloadedFiles.values()) {

            System.out.println(
                file.filename +
                " | Version: " +
                file.version +
                " | Origin: " +
                file.originServer +
                " | State: " +
                file.state
            );
        }
    }

    static void addPeer(Scanner sc) {

        System.out.print("Enter Peer ID: ");
        String id = sc.nextLine();

        System.out.print("Enter Peer Port: ");
        int peerPort = sc.nextInt();
        sc.nextLine();

        peers.put(id, peerPort);

        System.out.println(
            "Peer " + id +
            " added on port " +
            peerPort
        );
    }
}