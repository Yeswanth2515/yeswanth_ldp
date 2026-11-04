package yeswanth.assignment;
import java.nio.file.*;
import java.util.*;

public class CharacterCount {

    public static void main(String[] args) throws Exception {

        String text = Files.readString(Path.of(args[0]));

        Map<Character, Integer> map = new TreeMap<>();

        for (char c : text.toCharArray())
            map.put(c, map.getOrDefault(c, 0) + 1);

        Files.writeString(
            Path.of("yeswanth", "assignment", "result.txt"),
            map.toString()
        );
    }
}