package corejava;

import java.nio.file.*;
import java.io.IOException;

public class FileHandlingDemo {

    public static void main(String[] args) throws IOException {

        Path file = Paths.get("sample.txt");

        // Create file
        if (!Files.exists(file))
            Files.createFile(file);

        // Write
        Files.writeString(file, "Hello Java");

        // Read
        System.out.println("Content: "
                + Files.readString(file));

        // File information
        System.out.println("Exists: "
                + Files.exists(file));

        System.out.println("Is File: "
                + Files.isRegularFile(file));

        System.out.println("Is Directory: "
                + Files.isDirectory(file));

        System.out.println("File Name: "
                + file.getFileName());

        System.out.println("Absolute Path: "
                + file.toAbsolutePath());

        System.out.println("Parent: "
                + file.getParent());

        System.out.println("Size: "
                + Files.size(file) + " bytes");

        // Append
        Files.writeString(
                file,
                "\nWelcome!",
                StandardOpenOption.APPEND
        );

        // Delete
        // Files.delete(file);
    }
}
