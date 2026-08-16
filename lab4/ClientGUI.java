import java.rmi.*;
import javax.swing.*;
import java.awt.*;

public class ClientGUI {
    public static void main(String[] args) throws Exception {
        RemoteInterface obj =
            (RemoteInterface) Naming.lookup("rmi://localhost/concat");

        JFrame frame = new JFrame("String Concatenation");
        JTextField t1 = new JTextField(15);
        JTextField t2 = new JTextField(15);
        JButton button = new JButton("Concatenate");
        JLabel result = new JLabel("Result: ");

        button.addActionListener(e -> {
            try {
                String ans = obj.concatenate(t1.getText(), t2.getText());
                result.setText("Result: " + ans);
            } catch (Exception ex) {
                result.setText("Error");
            }
        });

        frame.setLayout(new FlowLayout());
        frame.add(new JLabel("String 1:"));
        frame.add(t1);
        frame.add(new JLabel("String 2:"));
        frame.add(t2);
        frame.add(button);
        frame.add(result);

        frame.setSize(400, 150);
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setVisible(true);
    }
}