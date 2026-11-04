import java.io.BufferedInputStream;
import java.io.FileInputStream;
import java.io.IOException;

public class BufferedInputStreamDemo {

    public static void main(String[] args) throws IOException {

        FileInputStream fileInput =
                new FileInputStream("sample.txt");

        BufferedInputStream input =
                new BufferedInputStream(fileInput);

        int data;

        while ((data = input.read()) != -1) {
            System.out.print((char) data);
        }

        input.close();
    }
}