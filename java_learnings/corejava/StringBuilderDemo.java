package corejava;

public class StringBuilderDemo {

    public static void main(String[] args) {

        StringBuilder sb = new StringBuilder("Java");

        sb.append(" Programming");
        System.out.println(sb.toString());
        sb.insert(5, "Core ");
        System.out.println(sb.toString());
        sb.replace(0, 4, "Advanced");
        System.out.println(sb.toString());
        sb.delete(9, 14);
        System.out.println(sb.toString());
        sb.reverse();
        System.out.println(sb);
        sb.reverse();
        System.out.println(sb.toString());

    }

}