public class FileInfo {
    String filename;
    int version;
    String originServer;
    String originHost;
    int originPort;
    String state;
    long ttrExpiry;

    FileInfo(String filename, int version, String originServer,
             String originHost, int originPort, long ttrExpiry) {
        this.filename = filename;
        this.version = version;
        this.originServer = originServer;
        this.originHost = originHost;
        this.originPort = originPort;
        this.ttrExpiry = ttrExpiry;
        this.state = "valid";
    }
}